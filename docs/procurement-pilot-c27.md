# Phase 4C27 pilot approval and revenue validation

## Decision brief

The proposed first real pilot covers Department of Veterans Affairs contract
awards touched by a January 2026 USAspending search. It tests source-field
quality, identity and review reproducibility. It does not collect payment
records or establish loss. The first commercial experiment is a narrowly
scoped $500 pilot price hypothesis, with the [synthetic customer report](procurement-customer-example-c27.md)
as a review sample. No acquisition, outreach, agreement, or spending occurred.

## PR #39 and product evaluation

Main verified at `e45104e126df3b7a840c8100ed13878c4e87e7ee`, the merge of
PR #38. PR #39 at `8e00a93161965c2bd912caf911509317f586346a` merges cleanly
with that base. Its four Python 3.11/3.12 CI jobs passed and it was marked ready
for review. C23 remains separate at local revision
`f3bd64c4ff3cfce88114f07825e39fa234e757f5`. No merge was performed in this phase.
[PR #39](https://github.com/yvcohen-cs/federal-spending-auditor/pull/39) · [PR CI](https://github.com/yvcohen-cs/federal-spending-auditor/actions/runs/46748336105) · [Push CI](https://github.com/yvcohen-cs/federal-spending-auditor/actions/runs/46748252583)

The complete PR #39 diff was reviewed. Dynamic text and attributes are escaped,
links are local fragment anchors or a generated JSON data download, and the
CSP pins the embedded script and style. No remote HTML assets are loaded.
The exact fixture, per-row hashes, and byte-for-byte report replay preserve
synthetic provenance and reject altered reports. The dashboard always disables
financial comparison. Three focused tests passed again.

In offline Chromium 154.0.8037.57, three fresh-browser runs per scenario each
followed the same sequence: search exact award, select its status, open its
source citation, and save the report. Assertions checked the displayed
observation, the cited row and hash, and the financial boundary. A separate
CLI operation verified the resulting download. Timing started after page
load and ended after CLI verification.

| Scenario | Three timings, milliseconds | Median | Browser interactions + CLI | Errors |
| --- | --- | ---: | ---: | ---: |
| A · consistent modification | 615, 366, 359 | 366 | 4 + 1 | 0 |
| B · delayed and inconsistent publication | 382, 342, 336 | 342 | 4 + 1 | 0 |
| C · unmatched award | 311, 289, 314 | 311 | 4 + 1 | 0 |

No browser page errors, external requests, or verification failures were
observed. These are scripted machine results. Human review time, understanding
and false-positive rates remain unmeasured. No material usability defect
blocked the tested workflow, so the dashboard code was left intact. For C,
the example report calls out that the unmatched row is comparison context.

## Exact request approval packet

Review the [request manifest](procurement-pilot-c27.json). Its exact-byte
SHA-256 is `688eaf46d446f9c10f59d768b9610942005a113842b3daa2dc6040c3dd37d89d`.
The request specification is complete, including literal seed body, two
history templates and their only allowed substitution. Execution permission
remains blocked on an approved destination, custodian, and checked operator
or runner. The repository revision pins this review baseline. If a later
runner is used, its exact reviewed revision must be added to the approved
receipt before dispatch. C23's fixed targets do not authorize this different
cohort. Do not run its live collector for C27.

1. Approve the manifest digest plus a separate storage/dispatch receipt that
   names the responsible custodian, exact private destination or approved
   private attachment handoff, operator/runner revision and approval record.
   Keep the request manifest unchanged. If any request or bound changes,
   issue a new digest and obtain approval again.
2. Send the single January VA search only under that approval. Save status,
   UTC timestamp, exact body bytes, and response payload. Reject a response
   beyond the four-row bound. Record missing/duplicate identities and skip
   those rows without backfill. Apply exact awarding scope. For accepted
   rows, substitute their source-issued generated ID into the two documented
   templates and stop after two pages, a terminal pointer, invalid scope or
   exhausted budget, whichever comes first. Out-of-period returned actions
   are context only. Do not describe this bounded convenience sample as
   representative or as complete award history. [Pinned award-search contract](https://github.com/fedspendingtransparency/usaspending-api/blob/24290f79dbec0e07238cd4e890a9e3ef6044d984/usaspending_api/api_contracts/contracts/v2/search/spending_by_award.md) · [Pinned transaction contract](https://github.com/fedspendingtransparency/usaspending-api/blob/24290f79dbec0e07238cd4e890a9e3ef6044d984/usaspending_api/api_contracts/contracts/v2/transactions.md)
3. Before any dispatch, verify that the operator procedure enforces nine
   attempts, a ten-second deadline, one MiB per decoded body, at least
   one second spacing, no redirects or retries, and a durable pre-dispatch
   attempt journal. Stop on unexpected responses and preserve failure
   evidence. Report 0–4 awards and 0–80 history rows, with coverage and
   incompleteness explicit.
4. Inventory absent, null, malformed and inconsistent fields separately.
   Bind a source observation to native agency, award and action identifiers
   and exact row location. Repeated identical payloads are duplicate
   observations. Conflicting labels on the same key need revision review.
   Compare reported dates by documented meaning, scope and retrieval time.
   Treat an unmatched parent reference as unresolved. This scope includes
   no parent lookup. Analyze filing timeliness only if the actual CAR
   completion date and applicable FAR 4.604/4.606 rule or exception are
   established. Public publication and retrieval timestamps cannot prove
   CAR completion. [FAR Part 4](https://www.acquisition.gov/far/part-4) · [GAO-25-107469](https://www.gao.gov/products/gao-25-107469)
5. Before teardown, seal the journal and original response bytes, inventory
   relative paths, sizes and SHA-256 values, export bounded ZIP and outer
   checksum and record replay and transfer receipts. Store them in the
   approved private destination. Download/read back that exact copy and
   compare checksum and receipt. A fresh, network-disabled task must verify
   the original bytes, selection, request limits, observations and reports.
   Do not infer durable storage success from a workspace path or upload
   response. The pilot-specific operator/runner and private destination
   must pass a dry run before live dispatch.

A local synthetic export, transfer and independent replay passed at the exact
C23 revision, as did the failed-read-back regression. This validates the
existing mechanism with fixtures. No live store, C27 acquisition runner or
external transfer destination was validated. Prefer an existing private
project folder with permissions and read-back, or an approved private
attachment handoff with receiver verification. Temporary workspace storage
alone is insufficient. Do not commit raw captures or credentials to GitHub.

The real-data report should contain a one-page executive summary, scope and
coverage table, counts by review state, per-award modification timelines,
exact row citations with explanatory alternatives, blocked financial
comparisons, and an evidence manifest and reproducibility receipt.

## Financial and reward assessment

The cohort is suited to reporting-quality observations. The history endpoint
can expose reported obligations and modification labels. Compare amounts only
after existing gates verify the exact native action or award, comparable
measure and scope, as-of period, correction chronology and independent
corroboration. This single upstream source cannot independently corroborate a
discrepancy, and contract ceilings, obligations, amendments and actual payments have
different meanings. Historical revisions, distinct accounting transactions,
deobligations, delayed refresh and extraction scope can all explain differing
reported values. Public award records from this plan cannot establish an
actual disbursement or recoverable loss. The closed CLIN 0213/0217 case is
outside scope. There are zero new financially qualified or reward-eligible
findings. Retain prior legal, originality and review gates for any later
material finding. [USAspending Analyst’s Guide](https://www.usaspending.gov/federal-spending-guide) · [PR #38 legal and closure review](https://github.com/yvcohen-cs/federal-spending-auditor/pull/38)

## Proposed introductory pilot · $500 price hypothesis

**Problem.** A second reviewer needs to trace procurement-data discrepancies
to exact source records without reconstructing the original analyst's
spreadsheet or browser session.

**Inputs and scope.** One approved agency/period or customer-supplied cohort
of up to four awards and 80 action observations. The customer supplies an
authorized public extract or approves the bounded public plan, defines the
review question and names a reviewer and private recipient. No credentials,
private invoices, signed instruments, personal data, or production screening
are required for this scope. Missing data is recorded and retained as a
limitation.

**Deliverables and timing.** One concise review memo, timeline and issue
table, hashed evidence inventory with a portable bundle and offline receipt,
and a 30-minute review session. Target five business days after accepted
inputs, with an estimated 4–6 analyst hours including QA. Pause if input,
custody or source identity fails. One factual correction round is included.

**Acceptance.** Every observation has an exact primary locator or an explicit
missing-evidence state. The reviewer can reopen one cited record, reproduce
one rule outcome without network access, and verify the archive checksum.
The report states exclusions, unknowns and financial gates. The service
provides data-quality review, with no payment audit, fraud assessment,
legal advice or promised savings.

**Handling.** Entirely restricted to approved inputs and approved private
storage. Minimize copies and separate raw records from report excerpts.
Agree on access, retention and disposition before receipt. Disclose no
private materials publicly. Proposed price is unvalidated and contingent
on user review. Before making an offer, confirm who may contract and receive
payment and whether guardian involvement is required. No purchaser interest
or payment was established.

### Ten organizations to evaluate later

These are public organizational leads and hypotheses. No individuals,
private contact data, outreach or purchase commitments are included.
Consulting firms and audit teams are the first pricing-test segment.
Training and public-interest groups may be better design reviewers.

| Organization | Public activity and possible fit |
| --- | --- |
| Red Team Consulting | Federal capture and proposal support. A source-traceable award packet could help review incumbent and vehicle history in a capture handoff. [Services](https://redteamconsulting.com/services/) |
| OST Global Solutions | Federal capture and proposal consulting. A bounded chronology may support analyst QA before claims go into a proposal. [Capture services](https://www.ostglobalsolutions.com/business-development-bd-consulting/capture-management-consulting/) |
| GovCon Chamber of Commerce | Education for small federal contractors. The report could support a practical award-research and verification exercise. [About](https://www.govconchamber.com/about) |
| Govology | Government contracting education. A synthetic paired-record demo could teach the limits of award search results. [Market research training](https://govology.com/product/prospecting-for-government-market-opportunities/) |
| Public Spend Forum | Procurement market research and training. A replayable packet could complement a narrowly scoped dataset-quality review. [Procurement research services](https://www.publicspendforum.net/landing-govairs/) |
| Project On Government Oversight | Public procurement oversight research. Exact row references and limitation labels could support editorial verification of data-quality claims. [Federal contracting research](https://www.pogo.org/analyses/contracting-scandals-at-dhs-underscore-need-for-reforms) |
| Good Jobs First | Public subsidy and spending-source research. A portable evidence packet could help document one focused cross-source quality check. [Public data methodology](https://subsidytracker.goodjobsfirst.org/pages/user-guide-methodology) |
| National Association of State Procurement Officials | Public procurement training and market research education. The review workflow may be useful as a replicable evidence-quality exercise. [Procurement U](https://www.naspo.org/procurement-u/course-catalog/102-introduction-to-market-research/) |
| Castro & Company | Federal audit and advisory services. Review packets could support repeatable public-data intake and exceptions documentation before audit testing. [Audit services](https://castroco.com/audit-services/) |
| Management Concepts | Acquisition and contracting training. A synthetic modification trace could serve as a reviewer training example. [Acquisition training](https://www.managementconcepts.com/training/training-topics/acquisition-contracting/) |

**Draft outreach for owner review**

> We’re testing a small procurement data-quality review that delivers exact
> source references, a modification timeline, and an offline verification
> receipt. Would your team be open to reviewing a fictional example and
> telling us how it compares with your current review process?

1. When was the last time another reviewer needed to reproduce a procurement observation?
2. Which tasks took the longest and what evidence was usually missing?
3. Which exact source references or custody details would you require?
4. What would make a blocked or inconclusive result useful to your team?
5. What outcome, approval and budget would support a small paid evaluation?

### Illustrative $10,000 gross scenarios

Each row is an independent scenario, before taxes, customer acquisition or
unmodeled overhead. The $40/hour labor rate is an illustrative modeling
assumption. The fee scenario assumes 3% of gross, not an actual provider
quote. Additional infrastructure costs during this phase were zero. Future
storage, legal and operational expenses are unknown and excluded.

| Offering | Units for gross target | Hours/unit | Delivery hours | Gross | Illustrative labor cost | Illustrative fees |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $250 standalone report | 40 | 2–3 | 80–120 | $10,000 | $3,200–$4,800 | $300 |
| $500 procurement pilot | 20 | 4–6 | 80–120 | $10,000 | $3,200–$4,800 | $300 |
| $1,000 customized analysis | 10 | 8–12 | 80–120 | $10,000 | $3,200–$4,800 | $300 |
| $2,000 annual arrangement | 5 | 16–24/year | 80–120/year | $10,000 | $3,200–$4,800 | $300 |

The modeled difference after labor and assumed fees is $4,900–$6,500 before
the omitted costs. It is neither a profit forecast nor a demand estimate.
The $250 standalone report needs the least new development on an already
authorized bounded input. Use the $500 scope to test whether added reviewer
handoff and independent verification are worth paying for, before considering
custom integrations or recurring service. The annual scenario assumes four
bounded reviews per account and no live monitoring or support SLA.

## Owner decisions

1. Approve or revise the exact request digest and name the custodian, private
   destination and dispatch/replay operator. Verify preflight on fixtures
   before any live run.
2. Select one independent human reviewer for the synthetic example. Compare
   time and errors against raw review and adjudicate unclear observations.
3. Approve the scope and price hypothesis, identify the permitted adult or
   representative for any contracting, and separately decide whether to
   authorize any future discovery contact. No outreach is currently authorized
   or scheduled.
