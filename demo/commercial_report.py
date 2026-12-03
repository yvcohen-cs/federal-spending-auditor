"""Compile, replay and approve bounded offline commercial report packets."""
from __future__ import annotations

import argparse
import base64
import binascii
from datetime import date
from decimal import Decimal, InvalidOperation
import hashlib
import io
import json
from pathlib import Path
import re
import stat
import zipfile

from demo.commercial_render import render_html, render_pdf
from src.evidence_io import EvidenceRoot, canonical, strict_json
from src.review_packet_io import atomic_create, new_directory
from src.evidence_io import parts as path_parts

FIXTURE_SHA = "b757cb92141e98ac51e4a03326efea8adec3d05decf4840d123988175e5b7f58"
MAX_PACKET = 8 * 1024 * 1024
MAX_BODY = 1024 * 1024
MAX_ARCHIVE = 16 * 1024 * 1024
SEED = "https://api.usaspending.gov/api/v2/search/spending_by_award/"
HISTORY = "https://api.usaspending.gov/api/v2/transactions/"
CHECKS = ("identity_scope", "citations_coverage", "uncertainties_financial_limits",
          "redistribution_privacy", "customer_copy")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def json_bytes(value):
    return (canonical(value) + "\n").encode()


def require(condition, code):
    if not condition:
        raise ValueError(code)


def fields(value, names):
    require(type(value) is dict and set(value) == set(names.split()), "invalid_object_fields")


def label(value, cap=128):
    require(type(value) is str and 0 < len(value) <= cap and value.isascii()
            and value == value.strip() and all(32 <= ord(ch) < 127 for ch in value),
            "invalid_text_field")
    return value


def day(value):
    label(value, 10)
    require(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value), "invalid_iso_date")
    date.fromisoformat(value)
    return value


def digest_literal(value):
    require(type(value) is str and re.fullmatch(r"[0-9a-f]{64}", value), "invalid_sha256")
    return value


def read_file(path, limit):
    p = Path(path).absolute()
    with EvidenceRoot(p.parent, max_bytes=limit) as reader:
        return reader.read(p.name).data


def scope_model(value):
    fields(value, "report_type awards start end engagement")
    require(value["report_type"] in ("award", "pilot"), "invalid_report_type")
    awards = value["awards"]
    require(type(awards) is list and
            (len(awards) == 1 if value["report_type"] == "award" else 1 <= len(awards) <= 4),
            "award_count_outside_scope")
    keys = [label(k) for k in awards]
    require(len(set(keys)) == len(keys), "ambiguous_award_identity")
    require(day(value["start"]) <= day(value["end"]), "invalid_window")
    label(value["engagement"])
    return value


def source_row(row, award, agency, native, snapshot, locator, real, source_sha=None, exact_obligation=None):
    require(type(row) is dict, "invalid_source_row")
    id_key = "id"
    mod_key = "modification_number" if real else "modification"
    if not real:
        require((row.get("award"), row.get("agency")) == (award, agency),
                "ambiguous_award_identity")
    fields_needed = {id_key, mod_key, "action_date", "action_type"}
    require(fields_needed <= row.keys(), "missing_required_source_fields")
    amount = exact_obligation
    if amount is not None:
        require(type(amount) in (int, Decimal), "invalid_obligation")
        amount = Decimal(amount)
        require(amount.is_finite() and amount.copy_abs() <= 10**12
                and -2 <= amount.as_tuple().exponent <= 12, "invalid_obligation")
        amount = format(amount, "f")
    published = row.get("published_date") if not real else None
    return {"id": label(row[id_key]), "native": native, "award": award, "agency": agency,
            "modification": None if row[mod_key] is None else label(row[mod_key]),
            "date": day(row["action_date"]),
            "action_type": None if row["action_type"] is None else label(row["action_type"]),
            "published": None if published is None else day(published), "obligation": amount,
            "citation": {"artifact": snapshot, "locator": locator, "row_sha256": sha(json_bytes(row)[:-1]),
                         "artifact_sha256": source_sha or FIXTURE_SHA}}


def synthetic_packet(value, scope):
    require(type(value["cases"]) is list, "invalid_synthetic_packet")
    by_id = {case["award"]: (i, case) for i, case in enumerate(value["cases"])}
    results = []
    for native in scope["awards"]:
        require(native in by_id, "award_not_in_packet")
        i, case = by_id[native]
        rows = [source_row(row, native, case["agency"], native, "input.json",
                           f"/cases/{i}/source_records/{j}", False)
                for j, row in enumerate(case["source_records"])]
        results.append((native, native, case["agency"], rows, "fixture only"))
    return "synthetic", "pinned-demo-fixture", results


def decode_page(page, endpoint, expected_request):
    fields(page, "url request response_body_base64 response_sha256 observed_on status")
    require(page["url"] == endpoint and type(page["request"]) is dict
            and (expected_request is None or canonical(page["request"]) == canonical(expected_request)),
            "request_identity_mismatch")
    require(type(page["status"]) is int and page["status"] == 200, "unsuccessful_source_page")
    observed_on = day(page["observed_on"])
    encoded = page["response_body_base64"]
    require(type(encoded) is str and len(encoded) <= 4 * ((MAX_BODY + 2) // 3),
            "response_exceeds_bound")
    try:
        body = base64.b64decode(encoded, validate=True)
    except (ValueError, binascii.Error):
        raise ValueError("invalid_source_encoding") from None
    require(len(body) <= MAX_BODY and sha(body) == digest_literal(page["response_sha256"]),
            "source_response_digest_mismatch")
    parsed = strict_json(body)
    require(type(parsed) is dict and type(parsed.get("results")) is list, "invalid_source_response")
    obligations = []
    if endpoint == HISTORY:
        # The first parse enforces the repository's strict JSON contract. Read
        # monetary literals separately to avoid binary-float rounding.
        try:
            exact_rows = json.loads(body, parse_float=Decimal)["results"]
        except InvalidOperation:
            raise ValueError("invalid_obligation") from None
        obligations = [row.get("federal_action_obligation") if type(row) is dict else None
                       for row in exact_rows]
    return parsed, observed_on, obligations


def fresh_packet(value, scope):
    fields(value, "schema profile capture_id redistribution_authorized seed histories")
    require(value["schema"] == "commercial-usaspending-v1"
            and value["profile"] == "fresh" and value["redistribution_authorized"] is True,
            "unsupported_or_unapproved_source_profile")
    capture = label(value["capture_id"])
    require(re.fullmatch(r"fresh:[A-Za-z0-9][A-Za-z0-9._-]{0,79}", capture),
            "invalid_fresh_capture_identity")
    seed, seed_date, _ = decode_page(value["seed"], SEED, None)
    seed_request = value["seed"]["request"]
    require(type(seed_request.get("limit")) is int and 1 <= seed_request["limit"] <= 4
            and type(seed_request.get("page")) is int and seed_request["page"] == 1
            and seed_request.get("subawards") is False
            and len(seed["results"]) <= seed_request["limit"], "invalid_prime_seed")
    identities = {}
    displayed = set()
    for row in seed["results"]:
        require(type(row) is dict, "invalid_seed_identity")
        native = label(row.get("generated_internal_id"))
        require(re.fullmatch(r"CONT_AWD_[A-Za-z0-9_-]+", native) and native not in identities,
                "ambiguous_award_identity")
        display = (label(row.get("Award ID")), label(row.get("Awarding Agency Code")))
        # Distinct source-native keys alone cannot resolve competing seed identities.
        require(display not in displayed, "ambiguous_award_identity")
        identities[native] = display
        displayed.add(display)
    histories = value["histories"]
    require(type(histories) is list and len(histories) == len(scope["awards"]),
            "missing_or_extra_award_history")
    results = []
    for i, (native, history) in enumerate(zip(scope["awards"], histories, strict=True)):
        fields(history, "native pages")
        require(native in identities and native == history["native"], "award_not_in_packet")
        display, agency = identities[native]
        pages = history["pages"]
        require(type(pages) is list and len(pages) <= 2, "history_page_limit")
        rows = []
        seen = set()
        terminal = False
        observed = seed_date
        for j, page in enumerate(pages, 1):
            require(not terminal, "page_after_terminal")
            parsed, observed_on, obligations = decode_page(page, HISTORY, {
                "award_id": native, "limit": 10, "page": j, "sort": "action_date", "order": "asc"})
            require(observed <= observed_on, "invalid_capture_chronology")
            observed = observed_on
            meta = parsed.get("page_metadata")
            require(type(meta) is dict and type(meta.get("page")) is int and meta["page"] == j
                    and type(meta.get("hasNext")) is bool and len(parsed["results"]) <= 10,
                    "invalid_history_pagination")
            terminal = not meta["hasNext"]
            next_page = meta.get("next")
            require((next_page is None if terminal else type(next_page) is int and next_page == j + 1)
                    and (terminal or bool(parsed["results"])), "invalid_history_continuation")
            for k, row in enumerate(parsed["results"]):
                bound = source_row(row, display, agency, native, f"/histories/{i}/pages/{j - 1}",
                                   f"/results/{k}", True, page["response_sha256"], obligations[k])
                require(bound["id"] not in seen, "ambiguous_transaction_identity")
                rows.append(bound)
                seen.add(bound["id"])
        coverage = "terminal within supplied source" if terminal else "incomplete or missing"
        results.append((native, display, agency, rows, coverage))
    return "fresh", capture, results


def observations(rows):
    findings = []
    grouped = {}
    for row in rows:
        missing = [f for f in ("modification", "action_type", "obligation") if row[f] is None
                   and (f != "obligation" or row["native"].startswith("CONT_AWD_"))]
        if missing:
            findings.append({"kind": "missing_field", "statement": "Missing " + ", ".join(missing),
                             "citations": [row["citation"]],
                             "alternatives": "Omitted field, source coverage or update timing.",
                             "follow_up": "Obtain the controlling signed action and source field definitions."})
        if row["modification"] is not None:
            grouped.setdefault(row["modification"], []).append(row)
    for mod, group in sorted(grouped.items()):
        for field in ("date", "action_type"):
            defined = [row for row in group if row[field] is not None]
            if len({row[field] for row in defined}) > 1:
                findings.append({"kind": "source_disagreement",
                                 "statement": f"Modification {mod} has conflicting recorded {field} values.",
                                 "citations": [row["citation"] for row in defined],
                                 "alternatives": "Source revision, different actions sharing a label, or a date or code mapping difference.",
                                 "follow_up": "Compare source-native action IDs, original revisions and the signed modification."})
    return findings


def build_report(raw, approved_sha, scope, approved_profile="synthetic"):
    require(len(raw) <= MAX_PACKET, "input_packet_exceeds_bound")
    require(sha(raw) == digest_literal(approved_sha), "unapproved_or_modified_packet")
    scope = scope_model(scope)
    value = strict_json(raw)
    require(type(value) is dict, "invalid_packet")
    require(approved_profile in ("synthetic", "fresh") and value.get("profile") == approved_profile,
            "unapproved_source_profile")
    if approved_profile == "synthetic":
        require(approved_sha == FIXTURE_SHA, "unrecognized_synthetic_fixture")
        profile, capture, cases = synthetic_packet(value, scope)
    else:
        profile, capture, cases = fresh_packet(value, scope)
    awards = []
    for native, display, agency, rows, coverage in cases:
        included = sorted((r for r in rows if scope["start"] <= r["date"] <= scope["end"]),
                          key=lambda r: (r["date"], r["id"], r["citation"]["locator"]))
        findings = observations(included)
        awards.append({"native": native, "award": display, "agency": agency,
                       "coverage": coverage, "rows_received": len(rows),
                       "rows_excluded_by_date": len(rows) - len(included),
                       "timeline": included, "observations": findings})
    return {"schema": "commercial-report-v1", "profile": profile, "capture": capture,
            "source_packet_sha256": approved_sha, "scope": scope, "awards": awards,
            "observation_count": sum(len(a["observations"]) for a in awards),
            "financial_comparison_authorized": False, "production_screening_authorized": False,
            "historical_recovery_verified": False, "delivery_status": "manual_review_required"}


def zip_bytes(members):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        for name, raw in sorted(members.items()):
            info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o100600 << 16
            archive.writestr(info, raw)
    return stream.getvalue()


def compile_outputs(raw, approved_sha, scope, approved_profile="synthetic"):
    report = build_report(raw, approved_sha, scope, approved_profile)
    outputs = {"report.json": json_bytes(report), "report.html": render_html(report),
               "report.pdf": render_pdf(report)}
    members = {"input.json": raw, **outputs}
    manifest = {"schema": "commercial-verification-v1",
                "files": {name: sha(body) for name, body in members.items()}}
    archive = zip_bytes({**members, "manifest.json": json_bytes(manifest)})
    require(len(archive) <= MAX_ARCHIVE, "archive_size_limit")
    return report, {**outputs, "verification.zip": archive}


def replay(raw, approved_sha, approved_profile="synthetic"):
    require(len(raw) <= MAX_ARCHIVE, "archive_size_limit")
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            infos = archive.infolist()
            expected = {"input.json", "manifest.json", "report.html", "report.pdf", "report.json"}
            require(len(infos) == len(expected)
                    and {info.filename for info in infos} == expected, "archive_inventory_mismatch")
            for info in infos:
                path_parts(info.filename)
                require(info.orig_filename == info.filename and not info.flag_bits & 1
                        and info.compress_type == zipfile.ZIP_STORED
                        and stat.S_IFMT(info.external_attr >> 16) in (0, stat.S_IFREG)
                        and info.file_size == info.compress_size <= MAX_PACKET, "unsafe_archive_member")
            members = {name: archive.read(name) for name in expected}
        report = strict_json(members["report.json"])
        require(type(report) is dict and "scope" in report, "invalid_archived_report")
        result, reproduced = compile_outputs(members["input.json"], approved_sha, report["scope"], approved_profile)
        require(reproduced["verification.zip"] == raw, "archive_replay_mismatch")
    except (zipfile.BadZipFile, RuntimeError, NotImplementedError, EOFError):
        raise ValueError("invalid_verification_archive") from None
    return result


def receipt_for(report, outputs):
    return {"schema": "commercial-completion-v1", "profile": report["profile"],
            "delivery_status": "manual_review_required", "offline_replay": "verified",
            "source_packet_sha256": report["source_packet_sha256"],
            "outputs": {name: sha(raw) for name, raw in outputs.items()},
            "unresolved": [{"native": a["native"], "coverage": a["coverage"],
                            "observation_count": len(a["observations"]),
                            "no_in_scope_records": not a["timeline"]} for a in report["awards"]],
            "required_manual_review": list(CHECKS)}


def approval(raw, approved_sha, review, approved_profile="synthetic"):
    fields(review, "reviewer archive_sha256 source_packet_sha256 confirmed")
    require(type(review["confirmed"]) is list and sorted(review["confirmed"], key=str) == sorted(CHECKS),
            "review_checklist_incomplete")
    require(sha(raw) == digest_literal(review["archive_sha256"])
            and approved_sha == review["source_packet_sha256"], "approval_binding_mismatch")
    result = replay(raw, approved_sha, approved_profile)
    return {"schema": "commercial-delivery-approval-v1", "profile": result["profile"],
            "delivery_status": "synthetic_demonstration_approved" if result["profile"] == "synthetic"
            else "operator_approved_for_delivery", "reviewer": label(review["reviewer"]),
            "archive_sha256": sha(raw), "report_sha256": sha(json_bytes(result)),
            "source_packet_sha256": approved_sha, "confirmed": list(CHECKS),
            "offline_replay": "verified"}


def publish(directory, values):
    """Create a new private destination. A completion receipt is written last."""
    new_directory(directory)
    with EvidenceRoot(directory, max_bytes=MAX_ARCHIVE, max_total_bytes=2 * MAX_ARCHIVE) as root:
        for name, raw in values.items():
            atomic_create(root.fd, name, raw)
            require(root.read(name, recheck=True).byte_sha256 == sha(raw), "published_output_changed")


ERROR_HINTS = {
    "unapproved_or_modified_packet": "Compare the exact packet bytes with the independently approved digest.",
    "unapproved_source_profile": "Check the independently approved synthetic or fresh profile.",
    "award_not_in_packet": "Use the exact source-native award key from the approved seed.",
    "ambiguous_award_identity": "Resolve the conflicting award identity before compiling.",
    "ambiguous_transaction_identity": "Review duplicate native transaction IDs in the source pages.",
    "source_response_digest_mismatch": "Ask the custodian for the verified original response bytes.",
    "invalid_obligation": "Check the exact USD action-obligation literal in the original response.",
    "invalid_history_continuation": "Compare the supplied page and continuation with the capture receipt.",
    "review_checklist_incomplete": "Inspect the customer copy and explicitly complete every review item.",
    "unsafe_or_unreadable_root": "Check the local path and permissions. Supply regular files from an authorized directory.",
}


def preflight(report):
    return {
        "schema": "commercial-preflight-v1",
        "profile": report["profile"],
        "source_packet_sha256": report["source_packet_sha256"],
        "delivery_status": "manual_review_required",
        "financial_comparison_authorized": False,
        "required_manual_review": list(CHECKS),
        "awards": [
            {"native": award["native"], "award": award["award"], "agency": award["agency"],
             "coverage": award["coverage"], "rows_received": award["rows_received"],
             "rows_in_scope": len(award["timeline"]),
             "rows_excluded_by_date": award["rows_excluded_by_date"],
             "observation_count": len(award["observations"]),
             "source_inventory": [
                 {"artifact": artifact, "artifact_sha256": source_sha}
                 for artifact, source_sha in sorted({
                     (row["citation"]["artifact"], row["citation"]["artifact_sha256"])
                     for row in award["timeline"]
                 })
             ]}
            for award in report["awards"]
        ],
        "inventory_scope": "response bodies cited by in-window rows; the ZIP preserves the complete input",
    }


def review_draft(archive_raw, expected):
    return {"reviewer": "", "archive_sha256": sha(archive_raw),
            "source_packet_sha256": expected, "confirmed": []}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("preflight", "compile"):
        sub = commands.add_parser(command)
        sub.add_argument("--packet", type=Path, required=True)
        sub.add_argument("--award", action="append", required=True)
        for option in ("start", "end", "engagement"):
            sub.add_argument(f"--{option}", required=True)
        sub.add_argument("--type", dest="report_type", choices=("award", "pilot"), required=True)
        if command == "compile":
            sub.add_argument("--output", type=Path, required=True)
    for command in ("verify", "approve"):
        sub = commands.add_parser(command)
        sub.add_argument("--archive", type=Path, required=True)
        if command == "approve":
            sub.add_argument("--review", type=Path, required=True)
            sub.add_argument("--output", type=Path, required=True)
    for sub in commands.choices.values():
        sub.add_argument("--approved-sha256", required=True)
        sub.add_argument("--approved-profile", choices=("synthetic", "fresh"), default="synthetic")
    args = parser.parse_args(argv)
    try:
        expected = args.approved_sha256
        if args.command in ("preflight", "compile"):
            scope = {"report_type": args.report_type, "awards": args.award, "start": args.start,
                     "end": args.end, "engagement": args.engagement}
            packet = read_file(args.packet, MAX_PACKET)
            if args.command == "preflight":
                result = preflight(build_report(packet, expected, scope, args.approved_profile))
            else:
                report, outputs = compile_outputs(packet, expected, scope, args.approved_profile)
                replay(outputs["verification.zip"], expected, args.approved_profile)
                outputs["preflight.json"] = json_bytes(preflight(report))
                outputs["review-draft.json"] = json_bytes(review_draft(outputs["verification.zip"], expected))
                result = receipt_for(report, outputs)
                publish(args.output, {**outputs, "completion.json": json_bytes(result)})
        else:
            raw = read_file(args.archive, MAX_ARCHIVE)
            if args.command == "verify":
                value = replay(raw, expected, args.approved_profile)
                result = {"offline_replay": "verified", "profile": value["profile"],
                          "archive_sha256": sha(raw), "delivery_status": "manual_review_required"}
            else:
                result = approval(raw, expected, strict_json(read_file(args.review, 16 * 1024)),
                                  args.approved_profile)
                publish(args.output, {"approval.json": json_bytes(result)})
        print(canonical(result))
    except (ValueError, OSError, TypeError, OverflowError, RecursionError) as exc:
        message = str(exc) if isinstance(exc, ValueError) and re.fullmatch(r"[a-z_]+", str(exc)) else "invalid_input_or_output"
        hint = ERROR_HINTS.get(message, "Check the command syntax, approved inputs and output location.")
        parser.exit(2, f"Commercial report failed: {message}. {hint}\n")


if __name__ == "__main__":
    main()
