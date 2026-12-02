# Procurement review workspace

## Get started

Download [procurement.html](../demo/procurement.html) from the repository and
open the saved file in a browser that permits local HTML. It needs no server,
network, login, extension, or external asset. The three scenarios are
synthetic and the workspace restricts its builder to that profile.

| Scenario | Browser task | Expected result |
| --- | --- | --- |
| A · DEMO-1001 | Search the award and open source record `a-mod` | A consistent modification with required demo fields, exact fixture locator and row hash |
| B · DEMO-1002 | Filter to **Needs review**, inspect `P00002` and open both cited rows | Publication lag, a missing action type, and conflicting action dates are visible for investigation |
| C · DEMO-1003 | Filter to **Financial comparison blocked** | A superficially similar ID stays unmatched. Materiality remains unknown. |

Download a case report and verify it with the original fixture. From the repo root
with the existing dependencies installed:

```sh
python -m demo.procurement --verify
python -m demo.procurement --verify-report /path/to/scenario-B-evidence.json
```

Regenerate the same HTML with `python -m demo.procurement`. Each source locator
is a JSON Pointer into `demo/procurement-fixtures.json`. Per-row hashes use the
repository canonical JSON serializer. The fixture hash covers exact file bytes.
Review and follow-up statuses describe automated demo triage. This release is
single-user and read-only. It has no saved review events, real-data ingestion
UI, monitored production feed, or financial calculation. Existing evidence and
financial qualification entry points remain available separately. The closed
CLIN 0213/0217 lead remains closed without new primary evidence. [PR #38 follow-up](https://github.com/yvcohen-cs/federal-spending-auditor/pull/38)

Phase 4C23 remains unpublished and intact. The dashboard reuses canonical
hashing and escaped reporting and can later link to separately approved
capture receipts. Its demo does not depend on C23, C21 originals, or real data.

## Measured synthetic workflow

`demo/benchmark.cjs` compares a scripted browser walk-through of scenario B
with a scripted raw-fixture review and independent assembly of byte-identical
scenario B JSON. Both run the offline verifier during reproduction.
Headless Chromium 154.0.8037.57, one warm-up and six measured runs on the
same Cloud workspace. Timing is the upper middle of the six observations,
in milliseconds. Page setup and final download verification are outside the
timed tasks. Browser operations include Playwright overhead. The raw baseline
uses machine lookup and assembly, with no human typing or reasoning time.

| Task | Dashboard | Scripted raw review |
| --- | ---: | ---: |
| Locate source record | 105.4 | 0.1 |
| Trace modification | 4.9 | 0.0 (rounded) |
| Reproduce observation and run verify | 48.5 | 47.3 |
| Assemble and save same report | 40.2 | 36.1 |
| Defined procedural steps | 6 | 9 |

Raw machine timings were faster in this run. The browser workflow exposed
the same evidence in fewer defined steps. This is no estimate of analyst
time saved. The browser check also exercised an empty search, status
filtering, citation expansion, and verified file download. All three scripted
scenario outcomes matched expectations. A clean scenario stayed clear, a
publication cue stayed a review item, and the unmatched record could not
produce a financial comparison. Three designed fixtures cannot yield an
operational false-positive rate. A pilot should have a second reviewer time
both workflows on the same fixed tasks and record false positives and unclear
results against an agreed labeled set.

To reproduce with an already installed Playwright package and Chromium:

```sh
PYTHON=python CHROMIUM=/usr/bin/chromium node demo/benchmark.cjs
```

The harness loads local HTML bytes into an offline browser context. The
demo itself has no Playwright or Chromium dependency.

## Real-data pilot approval packet · proposed, unexecuted

**Purpose and scope.** Check field completeness, identity and observable
publication differences in a small VA contract cohort. GAO-25-107469 motivates
documented sampling and quality checks. Use applicable date-specific FAR
4.604 and 4.606, relevant agency deviations and source definitions. The
three-business-day requirement, where applicable, concerns contract action
report completion, with exceptions. A public publication or retrieval
timestamp cannot stand in for that completion date. Missing required
source fields are review cues unless the rule and field mapping are verified.
The synthetic seven-calendar-day cue has no role in a compliance finding.
[GAO-25-107469](https://www.gao.gov/products/gao-25-107469) · [FAR Part 4](https://www.acquisition.gov/far/part-4)

**Proposed requests.** Public USAspending only. Preregister the exact canonical
request bytes, source contract versions and capture/replay revision before
dispatch.

1. One POST to `https://api.usaspending.gov/api/v2/search/spending_by_award/`.
   Filter to awarding tier `toptier`, agency name `Department of Veterans Affairs`,
   contract codes A/B/C/D, action date range 2026-01-01 through 2026-01-31,
   page 1, limit 4, sort by Award ID ascending. Request Award ID and awarding
   agency fields and retain the source-returned generated IDs. Record the exact
   terminology in the pinned API version and preserve order. This is a
   first-page convenience sample. If any identifier is absent or ambiguous,
   skip that award and record why. No substitution or name-based matching.
2. Up to two POST pages per returned exact generated award ID to
   `https://api.usaspending.gov/api/v2/transactions/`, with limit 10 per page,
   `action_date` ascending, starting at page 1. Continue only on a valid
   pointer. Store and disclose nonterminal collection when the cap is reached.
   No parent award searches, authenticated requests or unrelated endpoints.

Ceilings are nine attempts total, up to four award results and up to 80
history rows. Use ten seconds per request, at least one second spacing,
one MiB decoded response cap, and zero retries or redirects. Reserve each
attempt before dispatch. Stop on malformed scope, invalid pointers,
restricted access or excess volume. [Award-search contract](https://github.com/fedspendingtransparency/usaspending-api/blob/master/usaspending_api/api_contracts/contracts/v2/search/spending_by_award.md) · [Transaction contract](https://github.com/fedspendingtransparency/usaspending-api/blob/master/usaspending_api/api_contracts/contracts/v2/transactions.md)

**Evidence and validation.** Record raw response entity bytes, exact request,
UTC retrieval, response status, pagination state, source-issued award/action/
agency/modification identifiers, field state and SHA-256. Compare only exact
native matches. Distinguish absent, null, and inconsistent fields. Preserve
initial action and later modification separately. Timestamp quality can be
evaluated only when the actual timestamp meaning and coverage are documented.
Create a portable evidence ZIP with inventory, outer checksum and independent
offline verification receipt. Obtain read-back before teardown using an
existing owner-approved private destination. No recipient or storage path is
approved yet. C23 provides design and prototype components for a later
separately reviewed runner. Its two live scopes do not authorize this pilot.

**Report and gate.** Include scope, sample cutoff, custody, coverage by award,
native pointers, missing and conflicting fields, alternatives and disposition,
receipts and replay commands. Unqualified financial comparisons remain
blocked. Route any material inconsistency through existing identity, historical,
reconciliation and qualified financial review. Before any acquisition,
separately approve the exact request manifest and digest, revision, named
custodian and durable destination. No request was executed for this MVP.

## Commercial validation

**Product.** A local procurement review workspace that packages a small set of
observations with exact source locators, checksums and an offline verification
command. The hypothesis is that a second reviewer can reproduce a finding
without relying on the original analyst's spreadsheet or browser session.

| Existing option | Verified positioning |
| --- | --- |
| USAspending and SAM.gov | Public award search and downloads or contract action lookup. SAM offers signed-in access to public contract award records. [USAspending search](https://www.usaspending.gov/search) · [SAM contract data](https://sam.gov/contract-data) |
| Deltek GovWin IQ | Commercial opportunity intelligence for capture and pursuit. [Deltek](https://www.deltek.com/products/govwin/) |
| GovTribe | Commercial opportunity and market research workflows with related award and vehicle context. [GovTribe guide](https://govtribe.com/docs/govtribe-user-guide/opportunities/federal-contract-opportunities/) |

A possible fit is the point at which an acquisition data steward,
public-interest researcher, or inspector general/audit analyst needs to send a
small, repeatable evidence packet to a reviewer. This is a workflow hypothesis,
with no comparative product testing, confirmed demand, or price research.

**Pilot offer.** One narrow cohort, one offline packet, a reviewer walk-through,
and a closure list of unresolved joins and fields. Measure review time and
reproducibility. Illustrative pricing hypothesis for later discussion only:
free synthetic evaluation, then a fixed $500–$1,000 scoped pilot after
independent approval and validation of willingness to pay. No service is
being offered or sold here, and the $10,000 aspiration remains unvalidated.
Before any paid arrangement, involve a responsible adult and review the
applicable permissions, privacy and contracting rules.

**Demo script.** Open the file and point out the synthetic status. Search A and
trace the modification to its row. Filter for B and open its conflicting
sources. Filter for C and show the blocked comparison. Download B's JSON and
run the offline verification command.

**Discovery questions for a later approved evaluation**

1. What was the last procurement observation someone else needed to reproduce?
2. Where did that review lose time, and what records or permissions were missing?
3. What provenance would you need before accepting an observation?
4. Which findings would your team track, and which should the tool suppress?
5. What result would justify adopting or paying for a narrow pilot, and who would approve it?

No customer contact, live source collection, commercial agreement or monetary
expenditure was undertaken.
