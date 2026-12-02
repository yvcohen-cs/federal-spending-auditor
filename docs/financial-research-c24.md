# Phase 4C24 financial research and reporting eligibility

Reviewed December 1, 2026. This is a research assessment. No award API, contract
record, invoice or payment-ledger acquisition was authorized or performed. No
submission or government contact occurred.

## Baseline and result

Remote main was `43c141922bb7c80387fcdfc9db74494879eee8dc`, the merge of
PR #37. Main’s Python 3.11 and 3.12 full suite and offline smoke jobs passed.
No open PR was listed at intake. C23’s local commit
`f3bd64c4ff3cfce88114f07825e39fa234e757f5` was outside main and retained
separately. Its recorded run passed 3,198 tests and demonstrated synthetic
transfer and replay. The recorded main baseline passed 3,186 tests. C23 has
no independently replayed real-source capture. The local legacy staging
contained only query metadata and supplied no primary financial records.
Original C21 artifacts remain unavailable and its two reported resolutions
remain prior-session source-local observations. [Main CI](https://github.com/yvcohen-cs/federal-spending-auditor/actions/runs/46490992776)

**Zero independently verified project findings, zero financially qualified
findings, and zero new findings eligible for referral on the current evidence.**
One public audit follow-up is listed below. Its published observations belong
to the OIG. The project did not independently reproduce its invoice analysis.

## Federal reporting and monetary awards

| Mechanism | Authority, operation and route | Originality and eligibility | Recovery and share |
| --- | --- | --- | --- |
| False Claims Act (FCA) qui tam | Enacted civil statute. A qualifying relator brings a suit on behalf of the United States in federal district court. The complaint is initially sealed for at least 60 days and the government receives the complaint and material evidence. An ordinary agency tip does not initiate that action. | An accounting mismatch does not establish the elements of a statutory false claim. First-to-file and other statutory bars apply. Substantially the same transactions or allegations disclosed in specified federal proceedings, federal reports or audits, or news media ordinarily trigger dismissal unless the government opposes dismissal or the statutory exception applies. Original-source provisions cover specified prior voluntary disclosure or independent knowledge that materially adds to the disclosure and was voluntarily provided to the government before filing. A novel public-data analysis is a fact-specific question for counsel. | No minimum recovery threshold appears in § 3730(d). An eligible relator generally receives a statutory share out of proceeds from the action or settlement, 15–25% when the government proceeds or 25–30% when it declines and the relator obtains a recovery. A qualifying disclosure-based case can have a discretionary award of at most 10%. Participation in the violation may reduce or bar payment. [31 U.S.C. §§ 3729–3730](https://uscode.house.gov/us/usc/t31/subtitleIII-chapter37.html) |
| DOJ Antitrust Division Whistleblower Rewards Program | Operating program under a DOJ–USPS agreement invoking existing Postal Service authority. DOJ reported an actual payment. The Antitrust Division’s dedicated rewards intake accepts voluntary public reports. The underlying conduct must qualify as a criminal antitrust or related offense and affect the Postal Service, its revenue or property. | Independent analysis of public or private data can qualify as original information. The information must be new to the program partners and satisfy the agreement’s public-disclosure rule, voluntariness and personal eligibility conditions. A repeated obligation or price outlier supplies no proof of collusion. | Discretionary. At least $1 million in qualifying criminal fines or equivalent recovery under the agreement. If granted, the presumptive range is 15–30% of amounts collected, with a 30% aggregate maximum. [DOJ intake](https://www.justice.gov/atr/whistleblower-rewards) · [Program agreement](https://www.justice.gov/atr/media/1407261/dl?inline=) · [First reported payment](https://www.justice.gov/opa/pr/antitrust-division-and-us-postal-service-award-first-ever-1m-payment-whistleblower-reporting) |
| DOJ Corporate Whistleblower Awards Pilot Program | Operating Criminal Division policy pilot under existing forfeiture authority. The current guidance includes qualifying corporate deception or fraud in federally funded contracting outside the specified health care exclusions. The official program page provides its written intake process. | Voluntary, original, truthful information and applicable personal exclusions govern eligibility. Public inputs can support independent analysis if it reveals genuinely new information and meets the guidance’s novelty and material-addition criteria. Repeating an official audit alone generally fails the originality test. The guidance also addresses privilege, culpability, unlawful acquisition and overlapping awards. | Entirely discretionary. Requires a successful forfeiture with net proceeds **over** $1 million. Up to 30% of the first $100 million, up to 5% from $100 million through $500 million, and no share above $500 million. Payment draws on final forfeiture proceeds and is subject to payment priority. [Current DOJ guidance](https://www.justice.gov/criminal/media/1454776/dl) · [Program and intake](https://www.justice.gov/criminal/criminal-division-corporate-whistleblower-awards-pilot-program) |
| GAO FraudNet and appropriate agency OIG | Operational public oversight intake. FraudNet evaluates tips and can refer them to the appropriate oversight entity. Check jurisdiction and use the agency’s official intake only when separately authorized and supported by the evidence. | A neutral, documented control or accounting issue may warrant oversight review even without a legal conclusion. The hotline publishes no award entitlement. | No published reward or recovery-based payment under the reviewed FraudNet intake. [GAO FraudNet](https://www.gao.gov/about/what-gao-does/fraud) · [FY2025 activity](https://www.gao.gov/products/gao-26-108938) |

The reviewed FCA provisions and two DOJ program documents state no general
numeric minimum age. That does not establish that a minor can independently
file, certify disclosures, or receive payment. Federal Rule 17(c) provides
representation procedures for minors and requires court protection of an
unrepresented minor. Federal courts generally require counsel for FCA relators
since the suit represents the United States. Guardian involvement and legal
counsel should be assessed with a trusted parent or guardian and a qualified
lawyer before any legal action or disclosure of personal information. DOJ's
Antitrust intake permits reporting directly or through counsel, including
initial anonymous contact through counsel under the agreement. Program
eligibility and court capacity are separate questions. [Federal Civil Rule 17](https://www.uscourts.gov/forms-rules/current-rules-practice-procedure/federal-rules-civil-procedure) · [Federal court discussion of qui tam counsel](https://www.govinfo.gov/content/pkg/USCOURTS-dcd-1_26-cv-00539/pdf/USCOURTS-dcd-1_26-cv-00539-0.pdf) · [DOJ agreement](https://www.justice.gov/atr/media/1407261/dl?inline=)

No contemplated named program was supplied. These are existing authorities and
operating intake channels, with distinct legal thresholds. No proposed bill,
press-announcement-only reward, personal eligibility determination, or generic
cash reward for finding a spending anomaly was used in this assessment.

## Deterministic research triage

The screening pipeline emits robust cohort outliers, missingness, and repeated
retrieval signals. They are research inputs. Legacy reconciliation can also
pair provisional award totals or diverge on date basis. The conservative
financial path requires exact native-action binding, compatible measure and
scope, consistent sign and precision, verified correction handling, disclosed
coverage, and reviewer-reproducible primary evidence. [Repository financial semantics](financial-semantics.md)

This is a versioned static ranking of research categories from the authorized
repository inputs and public reference documents cited here. Use integer
values 0–2 for access (A), reproducibility (R), authoritative corroboration (C),
and ability to test benign explanations (B). A value of 0 indicates an
unavailable prerequisite, 1 indicates partial opportunity and 2 indicates a
strong reference or evidence path. Sort descending by `A + R + C + B`, then
ascending by the upper bound of the effort estimate, then by category ID.
If two actual cases later have comparable, independently qualified amounts,
use documented materiality after evidence quality and before effort. Materiality
is unknown for every row here and contributes nothing. Effort is a desk-review
planning estimate, excludes records-access delays and assumes any required
primary inputs become available. The scores do not assess people or misconduct.

| Rank and category | A/R/C/B | Effort | Evidence path and ordinary explanations |
| --- | --- | --- | --- |
| 1 · Audit follow-up (E) | 2/1/2/2 = 7 | 2–4 h | Open a bounded question from an official report with exact document locators. Verify current recommendation status and applicable signed changes. A published recommendation may already have been implemented, or testing may cover only a selected sample. Audit texts are public. Underlying worksheets and invoices may be restricted. |
| 2 · Material cross-source discrepancy (D) | 2/1/1/2 = 6 | 4–8 h | Match exact award/action, parent when applicable, revision, scope, measure, dates and refresh across the authorized primary feeds. Determine whether feeds share upstream data. Expected explanations include publication lags, different as-of dates and duplicate retrieval. Public feeds can screen gaps. Primary ledger replication may require authorized records. |
| 3 · Award or modification accounting (B) | 1/1/1/2 = 5 | 6–12 h | Obtain original instrument, all relevant signed modifications, action-level amounts and an aligned ledger. Check cumulative versus incremental amounts, option exercise, funding transfers, negative actions and correction lineage. Public transaction records can supply a partial action inventory. Signed schedules and ledger detail may be unavailable. |
| 4 · Contract limit inconsistency (C) | 1/1/1/1 = 4 | 8–16 h | Locate executed ceiling and dated amendments, exact parent and eligible orders, currency, scope and applicable contract terms. Test ceiling increases, separate order ceilings, options and periods before comparing. Public award snapshots can flag a question. Signed schedules and complete covered orders may be unavailable. [FAR 16.504](https://www.acquisition.gov/far/16.504) |
| 5 · Duplicate obligations or payments (A) | 1/0/1/1 = 3 | 12–24 h | First distinguish repeated retrieval from distinct accounting postings. An obligation test requires action IDs and ledger entries. A payment test requires invoice/service-period, voucher and disbursement IDs, acceptance and reversals, credits or refunds. Split payments, recurring invoices, corrections, and copied source rows are ordinary explanations. Public obligations cannot independently resolve payment duplication. [GAO payment controls](https://www.gao.gov/products/aimd-95-68r) |

## Selected follow-up lead and admission gate

**No award-level candidate met the minimum threshold.** Admission requires
exact source-native award/action identity, primary records with locators and
provenance, a rule applicable to the measure and time period, documented
alternative explanations, and enough evidence for a second reviewer to replay
the observation. A financial finding also requires the existing financial
qualification gate and compatible measures. An unverified dollar figure cannot
move an item through either gate.

The one research lead is GAO OIG **OIG-26-3, Finding 1**, option-year-two
contract line item numbers **0213 and 0217**, figure 2 and associated text.
These are exact report and line-item references. The matching BPA PIID, order
PIIDs and modification number were not verified. The OIG reported that payment
used adjusted collective-bargaining rates before incorporation in the agreement
and associated orders. It also reported that the May 2023 retroactive
modification omitted the two specified lines, while the agency said it aligned
the rates. The paper-level question is whether a later signed order or
modification covered those lines and which effective dates it used. Collective
bargaining rate adjustments, sufficient allocated funding, administrative
timing, and a later correction are relevant explanations. The report documents
that GAO generally follows the FAR as a policy matter. Review the agency policy
and incorporated terms in effect for the specific order and action. No OIG
figure was adopted as an independently verified variance or recoverable loss.
This is an oversight follow-up and a potential benchmark for validating the
software’s evidence model. It has no established reward relevance.
[OIG-26-3, Finding 1 and figures 1–2](https://www.gao.gov/assets/900/890392.pdf)

### Proposed approval packet for later public verification

Approve a single desktop review of publicly released records for OIG-26-3,
Finding 1 and CLINs 0213/0217. Pin the report citation, a custodian, an authorized
private destination and the exact public URLs before dispatch. Limit the run to
six sequential read-only requests on official GAO, Oversight.gov or USAspending
domains, with no redirects or retries, a ten-second timeout, at least one second
spacing and a one MiB decoded body cap per request. Target the published
recommendation status or public implementation documentation first. Use an
award detail and up to two transaction pages only if an exact native identifier
is supplied by an official primary record before the request; a name match
cannot substitute. Stop on ambiguity, access restriction, exhausted budget or
response truncation. Record exact request, UTC time, response status, body
bytes and SHA-256. Verify from a clean offline checkout. If signed agreements,
invoices or disbursements remain unavailable, retain that blocker and leave
materiality unknown. No FOIA request, agency contact, authentication, live
request or paid storage is included in this task.

## Financial qualification checklist

| Measure | Primary evidence needed | Claim boundary |
| --- | --- | --- |
| Ceiling | Executed award or parent vehicle, signed revisions, ceiling amount or quantity, scope and effective dates | Maximum authorized capacity under applicable terms. It does not establish booked liability or cash disbursed. |
| Obligation | Documentary support for legal liability plus matching signed action and obligation ledger line, amount, currency, funding scope and posting date | Commitment to pay within the applicable scope. See 31 U.S.C. § 1501. |
| Deobligation | Authorized action and negative ledger adjustment tied to the original obligation and accounting period | Reduction of a recorded obligation. A refund requires separate cash evidence. |
| Outlay | Authorized disbursement or reporting ledger, account and award linkage where supported, period, coverage, adjustments and refunds | Cash spending at the reporting grain. An aggregate cannot verify an individual invoice. |
| Actual payment | Invoice or other authorized payment support, receipt and acceptance, voucher, disbursement and settlement identifiers, and any reversals or credits | Distinct settled payment tied to that specific charge. |
| Accounting correction | Original and correcting entries, authorized instrument or adjustment, linked native IDs, effective and posting dates, reason and supersession authority | Confirmed correction under a documented rule rather than assumed from sign, dates or repeated observations. |
| Recoverable loss | Qualified primary amounts plus applicable legal entitlement, verified excess disbursement or damages basis, credit/refund/recovery reconciliation and authoritative determination | A recoverable amount requires its own proof. Statistical scores, maximum award values and unqualified source gaps carry no loss estimate. |

Sources: [USAspending Analyst’s Guide](https://www.usaspending.gov/federal-spending-guide) · [31 U.S.C. § 1501](https://uscode.house.gov/us/usc/119-124/t31/s1501/) · [GAO payment controls](https://www.gao.gov/products/aimd-95-68r) · [Repository financial semantics](financial-semantics.md).

## Viability

The review produced one traceable audit follow-up and no independently verified
project finding, qualified monetary finding, or new referral-ready finding.
Live acquisition cost incurred was zero. Future total costs are unknown.
Budget 2–4 hours for the first desk review after approval and stop if the
primary award identity or supporting records cannot be established. The
barriers are original evidence and legal program scope, exact financial
records, custody, and eligibility review. There is no evidenced revenue
forecast or credible current path to the $10,000 aspiration. Narrow research
to the single audit follow-up. If the records remain inaccessible, pivot to
reproducible spending-data quality and audit workflow support, where value can
be measured by traceability and time saved. Keep any reward assessment separate
from research ordering and from the financial eligibility gates.

Use the [neutral evidence-report template](government-evidence-report-template.md)
only after a reviewer can distinguish verified observations from open questions.
