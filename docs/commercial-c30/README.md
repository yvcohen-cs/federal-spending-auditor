# Compile and review an award-history report offline

This CLI prepares the fixed-scope report or bounded pilot described in the [commercial kit](../commercial-c29/README.md). It complements broad acquisition search tools by turning an approved input into a reviewable case. Outputs include an executive summary, award identity and window, coverage matrix, action timeline, source-recorded obligations, observations and alternative explanations, follow-up and source appendix. Gaps remain visible. Zero supported observations is a valid outcome.

Download the [sample PDF](sample/report.pdf), [standalone HTML](sample/report.html), [JSON](sample/report.json), [verification ZIP](sample/verification.zip), and [completion receipt](sample/completion.json). All contain fictional evidence. The engine does no source acquisition and has no transfer, sending or publishing command.

## Operator commands

From the repository root with the existing dependencies installed, use a new destination under an existing authorized private directory. This example uses a scratch directory for fictional data.

```sh
digest=b757cb92141e98ac51e4a03326efea8adec3d05decf4840d123988175e5b7f58
python -m demo.commercial_report compile \
  --packet demo/procurement-fixtures.json --approved-sha256 "$digest" \
  --type award --award DEMO-1002 --start 2026-03-01 --end 2026-03-31 \
  --engagement SYNTHETIC-C30 --output /tmp/c30-award

python -m demo.commercial_report verify \
  --archive /tmp/c30-award/verification.zip --approved-sha256 "$digest"
```

Use `--type pilot` and repeat `--award` up to four times. For the current fictional pilot use DEMO-1001 and DEMO-1002 with a January–March window. The deliberately mismatched DEMO-1003 case is rejected. For a fresh packet, explicitly pass `--approved-profile fresh` on every operation and supply the digest from the independent authorization record. The CLI treats that record as an operator trust input. It verifies bytes and source-shape bindings, with no claim of issuer authentication, recovered C21 evidence or approval of another phase's collector.

Check `completion.json` for the hashes of all outputs, manual review items and unresolved coverage by award. It is the completion marker. Compare the verified archive hash with the completion receipt from the trusted handoff. Offline replay regenerates and byte-compares every archived member, including the index, report, source wrapper and rendered copies. Use the generating Git revision, Python/Matplotlib and bundled font environment for byte-identical PDF replay. The checked-in sample uses Python 3.12.14 and Matplotlib 3.11.2. If a renderer revision differs, reproduce in the original toolchain. A digest supplies an integrity check relative to known bytes.

## Pre-delivery human approval

1. Confirm exact award identity, date window, source role and engagement scope.
2. Follow a sample timeline row and all observation citations back to the byte-preserved packet. Check source coverage and continuation.
3. Review every uncertainty, alternative and finance label. Follow up separately for authoritative modifications, invoices and payment records. The renderer exposes reported action obligations with no financial qualification, totals or comparison. Never substitute an obligation for a payment.
4. Check authorization, privacy, custody and source redistribution. Make sure the verification ZIP is permitted for the intended customer. It includes exact source bytes.
5. Open the PDF and HTML and check the customer copy against the approved scope and completion receipt.

Create a separate private review JSON with exactly these keys. Replace the placeholders after review.

```json
{
  "reviewer": "authorized operator reference",
  "archive_sha256": "exact reviewed archive SHA-256",
  "source_packet_sha256": "independently approved input SHA-256",
  "confirmed": ["identity_scope", "citations_coverage", "uncertainties_financial_limits", "redistribution_privacy", "customer_copy"]
}
```

```sh
python -m demo.commercial_report approve --archive /tmp/c30-award/verification.zip \
  --approved-sha256 "$digest" --review /path/to/review.json \
  --output /tmp/c30-approval
```

Approval binds the reviewer checklist and exact archive, source and report digests. Synthetic approval only grants demonstration status. It does not edit the compiled artifacts. Fresh status acknowledges a human attestation, with actual distribution performed separately under existing authorization. Never ship the input or archive when redistribution is restricted.

## Fresh input contract

The `commercial-usaspending-v1` wrapper is assembled from explicitly approved, externally preserved source data. It is a reporting input rather than a replacement for a capture or historical evidence package. C21/C23 packages are not direct inputs. No real packet has yet been authorized or exercised by this phase.

| Input | Required shape |
| --- | --- |
| Top level | `schema` = `commercial-usaspending-v1`, `profile` = `fresh`, `capture_id` = new `fresh:` ID, `redistribution_authorized` = true, `seed` object and `histories` array in requested order |
| Page wrapper | Exact official `url`, POST `request` JSON object, `status` = 200, `observed_on` = ISO date, `response_body_base64` = unchanged response bytes, `response_sha256` = SHA-256 of decoded bytes |
| Seed | `https://api.usaspending.gov/api/v2/search/spending_by_award/`, page 1, integer limit 1–4, `subawards` false, original `results` with unique `generated_internal_id` (CONT_AWD), `Award ID` and `Awarding Agency Code` |
| History | Per award `native` = exact seed identity and `pages` = 0–2 sequential pages at `https://api.usaspending.gov/api/v2/transactions/`. Request fields `award_id`, integer `limit` 10, `page`, `sort` `action_date`, `order` `asc`. |
| History response | `results` with at most ten actions per page, unique native action `id`, ISO `action_date`, nullable `modification_number`, nullable `action_type`, and optional source `federal_action_obligation` in USD with at most two decimals. `page_metadata` includes the exact `page`, boolean `hasNext` and contiguous `next` if present. |

A blank or nonterminal history remains incomplete. Unexpected status, swapped identity, ambiguous rows, wrong digest, chronology problems and additional continuation after terminal state are rejected. One-award history is limited to 20 rows and the four-award pilot to 80. The seed documents selection and native keys. The history request binds the record to its exact key. A fresh citation points to the page wrapper in `input.json`, the original body's digest, the JSON Pointer in that decoded body and the canonical row hash. Synthetic citations point directly into the pinned fictional fixture. An authorized custodian must independently confirm the capture/export provenance and permission to distribute originals before approving the wrapper digest. Existing requirements for the VA plan, historical evidence and financial review still apply.

## Workflow and measurements

The C29 manual baseline includes scope and authorization, acquiring or receiving inputs, preserving bytes, assembling timelines, qualifying coverage and obligations, connecting citations, writing the memo, preparing machine and print copies, building the ZIP and manifest, replaying it, checking the customer copy, and arranging permitted transfer. C30 automates timeline assembly, coverage calculation, field-level observations, citation hashing, rendering, archive and receipt creation, and replay. The operator still owns authorization, packet preparation from approved capture, identity/date scope, interpretation, privacy, checklist approval, and any eventual transfer. Real capture-to-wrapper preparation remains manual.

Measured December 2, 2026 with Python 3.12.14 and Matplotlib 3.11.2. One warm-up followed by seven in-process trials per scenario. Each trial read and hashed the existing fixture, compiled all formats, replayed the archive, wrote and read back outputs, then separately replayed for approval. These figures exclude interpreter startup and the human checklist. The approval timing used a synthetic checklist value solely to exercise code.

| Median elapsed machine time | One award | Two-award pilot |
| --- | ---: | ---: |
| Read and hash prepared fixture | 0.06 ms | 0.06 ms |
| Compile JSON, HTML, PDF and ZIP | 113.27 ms | 154.13 ms |
| Replay and compare archive bytes | 110.35 ms | 167.09 ms |
| Publish and read back local files | 1.70 ms | 1.39 ms |
| Validate checklist binding and replay for approval | 114.02 ms | 166.02 ms |
| Total median | 348.79 ms | 480.42 ms |

Routine operation uses three explicit interactions after input and scope are agreed: run compile, inspect outputs and complete the checklist, then run approve. An independent reviewer uses a fourth interaction to run verify. Approval and publication remain separate. The previous 2–3 hours and target 30–60 minutes are analyst estimates. No human time savings, paid demand or performance on a real engagement have been measured.

For Phase 4C31, consider a small offline operator form showing the exact approved digest, award scope, draft deliverables, replay receipt and separate approval. Reuse this CLI contract and require one authorized real-data validation with independently reproduced citations before treating the workflow as customer-ready.

## Read-only intake and delivery draft

Run `preflight` with the same packet, approved digest/profile, report type, award, date window and engagement arguments as `compile`. Omit the output argument. It performs the same evidence intake and returns identities, scoped counts, coverage, observation counts and the exact response hashes for cited in-window rows. The portable ZIP still holds the entire authorized input. Treat preflight output as engagement data.

Compile also writes `preflight.json` and `review-draft.json` and includes their digests in the completion receipt. Use a separate private copy of the draft to record the reviewer and explicitly confirm every item after reviewing the report. Submit that completed copy to `approve`. The generated draft has no reviewer or confirmations and will be rejected. The engine, ZIP format and byte replay of prior synthetic samples are unchanged.

For a fresh packet, have the custodian assemble the documented wrapper from already-preserved source responses, independently approve its digest and run `preflight --approved-profile fresh` before preparing the customer copy. No collector or automatic approval is part of this workflow.
