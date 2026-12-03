"""Offline report intake, deterministic replay and release boundaries."""
import base64
import zipfile

import pytest

from demo.commercial_report import (
    CHECKS, FIXTURE_SHA, HISTORY, SEED, approval, build_report, compile_outputs,
    json_bytes, main, replay, sha, zip_bytes,
)
from demo.procurement import FIXTURE
from src.evidence_io import strict_json

NATIVE = "CONT_AWD_TEST_9700"
WINDOW = {"report_type": "award", "awards": [NATIVE], "start": "2026-01-01",
          "end": "2026-01-31", "engagement": "TEST-ONLY"}
SYNTHETIC = {**WINDOW, "awards": ["DEMO-1002"], "end": "2026-05-01"}


def page(url, request, value):
    raw = json_bytes(value)
    return {"url": url, "request": request, "status": 200, "observed_on": "2026-02-01",
            "response_sha256": sha(raw), "response_body_base64": base64.b64encode(raw).decode()}


def history(number, has_next, rows):
    return page(HISTORY, {"award_id": NATIVE, "limit": 10, "page": number,
                          "sort": "action_date", "order": "asc"},
                {"results": rows, "page_metadata": {"page": number, "hasNext": has_next,
                                                    "next": number + 1 if has_next else None}})


def row(**overrides):
    return {"id": "test-action", "modification_number": "0", "action_date": "2026-01-02",
            "action_type": "A", "federal_action_obligation": 15.25, **overrides}


@pytest.fixture
def packet():
    # This unit-test double exercises the fresh schema. It is never shipped as evidence.
    seed = page(SEED, {"limit": 1, "page": 1, "subawards": False},
                {"results": [{"Award ID": "TEST", "Awarding Agency Code": "9700",
                              "generated_internal_id": NATIVE}]})
    return {"schema": "commercial-usaspending-v1", "profile": "fresh",
            "capture_id": "fresh:test-only", "redistribution_authorized": True, "seed": seed,
            "histories": [{"native": NATIVE, "pages": [history(1, False, [row()])]}]}


def build(packet, scope=WINDOW):
    raw = json_bytes(packet)
    return build_report(raw, sha(raw), scope, "fresh")


def test_only_exact_id_and_independently_pinned_profile(packet):
    raw = json_bytes(packet)
    with pytest.raises(ValueError, match="unapproved_source_profile"):
        build_report(raw, sha(raw), WINDOW)
    with pytest.raises(ValueError, match="award_not_in_packet"):
        build(packet, {**WINDOW, "awards": ["CONT_AWD_OTHER"]})
    packet["histories"][0]["pages"][0]["request"]["award_id"] = "CONT_AWD_OTHER"
    with pytest.raises(ValueError, match="request_identity_mismatch"):
        build(packet)


@pytest.mark.parametrize("pages, coverage", [
    ([], "incomplete or missing"),
    ([history(1, True, [row()])], "incomplete or missing"),
    ([history(1, False, [])], "terminal within supplied source"),
])
def test_missing_rows_and_nonterminal_history_remain_visible(packet, pages, coverage):
    packet["histories"][0]["pages"] = pages
    result = build(packet)
    assert result["awards"][0]["coverage"] == coverage
    assert result["awards"][0]["rows_received"] == bool(pages and coverage.startswith("incomplete"))
    assert result["observation_count"] == 0


def test_conflicts_cite_rows_and_amounts_are_only_source_values(packet):
    packet["histories"][0]["pages"] = [
        history(1, False, [row(), row(id="test-revision", action_date="2026-01-03", action_type=None)])]
    result = build(packet)
    case = result["awards"][0]
    missing, conflict = case["observations"]
    assert missing["kind"] == "missing_field"
    assert conflict["kind"] == "source_disagreement"
    assert conflict["citations"] == [r["citation"] for r in case["timeline"]]
    assert [r["obligation"] for r in case["timeline"]] == ["15.25", "15.25"]
    assert result["financial_comparison_authorized"] is False


def test_rejects_duplicate_transactions_and_pagination_bypass(packet):
    packet["histories"][0]["pages"] = [history(1, False, [row()]), history(2, False, [row()])]
    with pytest.raises(ValueError, match="page_after_terminal"):
        build(packet)
    packet["histories"][0]["pages"][0] = history(1, True, [row()])
    with pytest.raises(ValueError, match="ambiguous_transaction_identity"):
        build(packet)


def test_rejects_modified_bytes_unsupported_finance_and_unapproved_redistribution(packet):
    packet["histories"][0]["pages"][0]["response_sha256"] = "0" * 64
    with pytest.raises(ValueError, match="source_response_digest_mismatch"):
        build(packet)
    packet["histories"][0]["pages"] = [history(1, False, [row(federal_action_obligation="actual paid")])]
    with pytest.raises(ValueError, match="invalid_obligation"):
        build(packet)
    packet["redistribution_authorized"] = False
    with pytest.raises(ValueError, match="unsupported_or_unapproved_source_profile"):
        build(packet)


@pytest.mark.parametrize("raw", [b'{"profile":1,"profile":2}', b'[]', b'{"profile":NaN}'])
def test_malformed_input(raw):
    with pytest.raises(ValueError):
        build_report(raw, sha(raw), WINDOW)


def test_cannot_reclassify_demo_or_recover_history():
    raw = FIXTURE.read_bytes()
    with pytest.raises(ValueError, match="unapproved_source_profile"):
        build_report(raw, FIXTURE_SHA, SYNTHETIC, "fresh")
    demo = strict_json(raw)
    demo["profile"] = "original"
    changed = json_bytes(demo)
    with pytest.raises(ValueError, match="unapproved_source_profile"):
        build_report(changed, sha(changed), SYNTHETIC, "fresh")
    with pytest.raises(ValueError, match="ambiguous_award_identity"):
        build_report(raw, FIXTURE_SHA, {**SYNTHETIC, "awards": ["DEMO-1003"]})


def test_render_and_replay_deterministic_and_escapes_injection():
    raw = FIXTURE.read_bytes()
    scope = {**SYNTHETIC, "engagement": '<script>alert("unsafe")</script>'}
    result, outputs = compile_outputs(raw, FIXTURE_SHA, scope)
    assert outputs == compile_outputs(raw, FIXTURE_SHA, scope)[1]
    assert b"<script>" not in outputs["report.html"]
    assert b"&lt;script&gt;" in outputs["report.html"]
    assert outputs["report.pdf"].startswith(b"%PDF-")
    assert replay(outputs["verification.zip"], FIXTURE_SHA) == result
    consistent = {**scope, "awards": ["DEMO-1001"]}
    assert build_report(raw, FIXTURE_SHA, consistent)["observation_count"] == 0


def test_archive_and_approval_reject_tampering(tmp_path):
    _, outputs = compile_outputs(FIXTURE.read_bytes(), FIXTURE_SHA, SYNTHETIC)
    archive_path = tmp_path / "verification.zip"
    original = outputs["verification.zip"]
    archive_path.write_bytes(original)
    with zipfile.ZipFile(archive_path) as archive:
        members = {name: archive.read(name) for name in archive.namelist()}
    forged = strict_json(members["report.json"])
    forged["financial_comparison_authorized"] = True
    members["report.json"] = json_bytes(forged)
    manifest = strict_json(members["manifest.json"])
    manifest["files"]["report.json"] = sha(members["report.json"])
    members["manifest.json"] = json_bytes(manifest)
    with pytest.raises(ValueError, match="archive_replay_mismatch"):
        replay(zip_bytes(members), FIXTURE_SHA)
    with pytest.raises(ValueError, match="invalid_verification_archive"):
        replay(original[:25], FIXTURE_SHA)
    with pytest.raises(SystemExit):
        main(["approve", "--archive", str(archive_path), "--output", str(tmp_path / "release")])
    review = {"reviewer": "test", "source_packet_sha256": FIXTURE_SHA,
              "archive_sha256": sha(original), "confirmed": []}
    with pytest.raises(ValueError, match="review_checklist_incomplete"):
        approval(original, FIXTURE_SHA, review)
    review["confirmed"] = list(CHECKS)
    assert approval(original, FIXTURE_SHA, review)["delivery_status"] == "synthetic_demonstration_approved"


def test_cli_compiles_pilot_and_preserves_completion_marker(tmp_path):
    output = tmp_path / "new"
    args = ["compile", "--packet", str(FIXTURE), "--approved-sha256", FIXTURE_SHA,
            "--type", "pilot", "--award", "DEMO-1001", "--award", "DEMO-1002",
            "--start", "2026-01-01", "--end", "2026-05-01", "--engagement", "TEST",
            "--output", str(output)]
    main(args)
    result = strict_json((output / "completion.json").read_bytes())
    assert result["delivery_status"] == "manual_review_required"
    assert not (output / "approval.json").exists()
    assert len(result["unresolved"]) == 2
    assert result["outputs"]["verification.zip"] == sha((output / "verification.zip").read_bytes())
    with pytest.raises(SystemExit):
        main(args)
    assert result == strict_json((output / "completion.json").read_bytes())


@pytest.mark.parametrize("literal", ["1000000000000.00001", "0e99999999", "1.00000000000000000001"])
def test_fresh_obligation_checks_the_exact_source_literal(packet, literal):
    saved = packet["histories"][0]["pages"][0]
    raw = base64.b64decode(saved["response_body_base64"]).replace(b"15.25", literal.encode())
    saved["response_body_base64"] = base64.b64encode(raw).decode()
    saved["response_sha256"] = sha(raw)
    with pytest.raises(ValueError, match="invalid_obligation"):
        build(packet)


def test_preflight_inventory_and_unapproved_review_draft(tmp_path, capsys):
    arguments = ["--packet", str(FIXTURE), "--approved-sha256", FIXTURE_SHA,
                 "--award", "DEMO-1002", "--type", "award", "--start", "2026-03-01",
                 "--end", "2026-03-31", "--engagement", "TEST"]
    main(["preflight", *arguments])
    preflight = strict_json(capsys.readouterr().out.encode())
    assert preflight["awards"][0]["source_inventory"] == [
        {"artifact": "input.json", "artifact_sha256": FIXTURE_SHA}]
    assert preflight["delivery_status"] == "manual_review_required"
    assert not list(tmp_path.iterdir())
    output = tmp_path / "draft"
    main(["compile", *arguments, "--output", str(output)])
    draft = strict_json((output / "review-draft.json").read_bytes())
    assert strict_json((output / "preflight.json").read_bytes()) == preflight
    assert not draft["confirmed"] and not draft["reviewer"]
    raw = (output / "verification.zip").read_bytes()
    assert draft["archive_sha256"] == sha(raw)
    with pytest.raises(ValueError, match="review_checklist_incomplete"):
        approval(raw, FIXTURE_SHA, draft)


def test_preflight_errors_are_actionable_without_disclosing_input(capsys):
    with pytest.raises(SystemExit):
        main(["preflight", "--packet", str(FIXTURE), "--approved-sha256", "0" * 64,
              "--award", "SENSITIVE-REFERENCE", "--type", "award", "--start", "2026-03-01",
              "--end", "2026-03-31", "--engagement", "PRIVATE"])
    error = capsys.readouterr().err
    assert "independently approved digest" in error
    assert "SENSITIVE-REFERENCE" not in error
    assert "PRIVATE" not in error
