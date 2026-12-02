# Fixed-price delivery and operating procedure

## $250 award-history template

- **Client and scope** [organization, reviewer role, authorized inputs, awarding agency, exact award identity and source-native key, date window, up to 20 rows, source roles, due date].
- **Decision supported** [one question the customer must answer].
- **Coverage** [attempted and received rows, dates, terminal or partial, missing sources and exclusions].
- **Timeline** [exact action ID, modification, action date, publication/observation date if available, source locator].
- **Observations** [ID, statement, affected field, source locators and digests, competing explanations, follow-up].
- **Delivery** [memo, timeline, observation table, inventory and hashes, permitted originals or custody references, exact replay steps, receipt].
- **Restrictions and acceptance** [scope limits, unresolved issues, reviewer and sign-off date].

## $500 cohort pilot template

- **Inputs and date window** [approved single cohort, source revision, award selection/continuation rules, up to four awards and 80 rows, custodian and access].
- **Buyer workflow** [current review task, existing baseline, observable acceptance criteria, intended users].
- **Coverage matrix** [award key, requested/received rows and pages, terminal status, mismatches, exclusions].
- **Award detail** [repeat the timeline and observations in the $250 template for each award].
- **Packaged deliverables** [summary, matrix, machine-readable observations, inventory, ZIP where permitted, SHA-256 and receipt, clean-environment replay instructions, 30-minute handoff].
- **Decision record** [observation independently reproduced, inconclusive items, accepted scope, whether repeat review has a use case].

## Procedure and acceptance

1. Confirm purchaser, deliverable, source permissions, permitted redistribution, reviewer, scope, price, dates, correction pass and acceptance terms in writing. Decline scope requiring credentials, new paid tooling, unapproved data collection or assurance.
2. Preserve explicitly authorized original bytes and metadata in approved custody. Record exact identity, retrieval context, source role, version, exact-byte SHA-256 and explicit exclusions. Keep original evidence and synthetic demo in separate directories and transactions. Use generated reports as derivatives.
3. Use exact native identity and field definitions. Build a narrow timeline in the offline working copy and review conflicts, plausible corrections, incomplete pagination and non-comparable measures. Keep every unsupported financial conclusion blank. Dashboard automation currently verifies only the pinned synthetic demo. Real delivery is a manual review until an appropriate offline verifier or explicit reviewer reproduction is agreed and tested.
4. Assemble the agreed deliverables. Independently check every locator against originals and record the matching digest and replay outcome. Run the sample verifier only for the demo. A real-data pilot advances only with at least one independently reproduced reporting-quality observation, even though a contractual report can be accepted with zero observations if its scoped coverage and limitations are documented.
5. Transfer only through the authorized existing private channel. Confirm recipient and read-back, record archive digest and receipt, and capture acceptance or one factual revision. Follow the agreed retention and access terms. Record final invoice and cash received separately.

## $0 delivery model and business readiness

Use the existing offline dashboard, a browser, local print/PDF and approved existing transfer and payment channels. No subscriptions, hosting, purchased datasets or advances. Select a lawful, agreed payment channel without new expenditure. If a channel charges transaction fees, model them separately and obtain approval before committing. Stop if mandatory fees, insurance, registration, tooling or private storage would exceed the budget.

Propose **50% at signed scope and 50% after acceptance**. That is $125/$125 or $250/$250. Document scope change, cancellations, refunds, acceptance window and due dates. A deposit is a cash receipt and may be an unearned deposit until the agreed work is performed. Revenue follows the applicable recognition policy. Contribution is revenue less direct delivery and transaction costs. Net profit also accounts for applicable overhead and other expenses. Receive and reconcile actual cash separately.

| Offer | Estimated analyst time | Contribution at $40/hour, zero fees | Illustration with 3% processing |
| --- | ---: | ---: | ---: |
| $250 | 2–3 hours | $130–$170 | $122.50–$162.50 |
| $500 | 4–6 hours | $260–$340 | $245–$325 |

Check the actual jurisdiction and seller capacity before quoting. Confirm whether entity or trade-name registration, local permits, tax registrations, estimated payments or sales tax apply. Record contracting and payment authority, invoicing information and reporting obligations privately. Define scope, IP, independence, confidentiality, access, retention and remedies. Resolve any university IP ownership, use-of-resources, conflict, marketing, affiliation and student work authorization issues with the responsible offices. Use the project’s own identity and avoid implied university endorsement. Legal authority, university approval, registrations and payment setup remain unverified. [SBA registration](https://www.sba.gov/business-guide/launch-your-business/register-your-business) · [IRS self-employment tax guidance](https://www.irs.gov/businesses/small-businesses-self-employed/self-employed-individuals-tax-center) · [FTC data security](https://www.ftc.gov/business-guidance/resources/protecting-personal-information-guide-business)

## Measured processing

On December 2, 2026, an offline Python 3.12.14 run used one warm-up and ten timed iterations on the same workspace. The dashboard render started with the fixture file read and included parsing, validation, report construction and HTML generation. The median was **0.55 ms** (0.49–0.68). The separate report verification command included a fresh Python process and output capture. The median was **44.68 ms** (41.85–60.98). Each render reproduced the checked-in page. The sample was printed offline to one US Letter page and checked against the synthetic report's source locators, row hashes, dates and report digest. These are machine operations on the fixture. The hours in the delivery model are human planning assumptions.

Nine scripted offline Chromium 154.0.8037.57 walkthroughs also performed award search, status filtering, source expansion, download and CLI verification. Across three runs per synthetic case, median elapsed machine times were 299 ms (A), 250 ms (B) and 298 ms (C), with zero page errors or remote requests. The script timing includes automation overhead and excludes human review.
