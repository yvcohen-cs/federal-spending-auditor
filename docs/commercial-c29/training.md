# Founder training

Federal agencies acquire supplies and services through contracts and orders. A solicitation asks for offers. An award commits the government under specified terms. A parent indefinite-delivery vehicle sets an ordering framework, and its child orders need their own identities. Award, funding and ordering offices can differ. Preserve the native award identifier with agency and applicable parent context. A bare PIID or modification number can be ambiguous across instruments or agencies. A modification changes or records terms, funding, dates or administration. A data-feed row is a published representation. A signed modification and applicable contract terms are stronger evidence of authority. [FAR Subpart 4.16](https://www.acquisition.gov/far/subpart-4.16) · [FAR Part 43](https://www.acquisition.gov/far/part-43)

An obligation is a legally binding commitment of government funds. A deobligation reduces a previously recorded commitment. An outlay generally records a disbursement that liquidates an obligation. A prime award's action obligation is different from a cumulative award value, a ceiling or an invoice. The USAspending Treasury reporting feeds carry different grains, source systems, cutoffs and update cycles. Exact matches still require matched scope and measure. [USAspending spending guide](https://www.usaspending.gov/data/Federal-Spending-Guide.pdf) · [GAO award and account reporting](https://www.gao.gov/products/gao-22-104702)

SHA-256 detects a change relative to known bytes. It does not establish issuer authenticity, authorized access or completeness. Preserve original bytes, retrieval metadata, known source authority, chain of custody and exact row location. Use the [three-minute demo](README.md#three-minute-demo) and the [delivery templates](delivery.md). The current read-only dashboard loads embedded fictional cases, filters them, shows row citations and exports deterministic synthetic case JSON. It runs offline without login. Automated real ingestion, scheduled monitoring, accounts, secure hosting and real-data verification are unavailable in this demo.

## Positioning by audience

| Audience | Open with | Show and ask |
| --- | --- | --- |
| Audit firm | Review support for a bounded public-record workpaper | Show source hashes, exclusions and variant evidence. Ask what evidence their method permits and who can accept the handoff. Preserve independence. |
| Federal capture consultant | A one-off incumbent award timeline before a bid decision | Show award/modification trace and date ambiguity. Ask where the research handoff gets repeated and who owns budget. |
| Procurement intelligence organization | Replayable source references for one packet or integration evaluation | Demonstrate export schema and repeatability. Ask which source handoffs are difficult and whether they need case delivery or repeated refreshes. |

## Twenty buyer questions

1. **What problem does this solve?** It gives a reviewer a narrow award history with source references they can check.
2. **How does this fit our current platform?** Use a fixed-scope deliverable alongside your existing search, capture or audit tools.
3. **Where does your data come from?** Only agreed public records or approved supplied inputs. Each delivery inventories its sources and dates.
4. **Is this current?** Reports state observation date and cutoff. Federal feeds can be corrected or delayed.
5. **Can coverage be complete?** Only claim completion within the authorized source and boundary when pagination and source scope support it.
6. **What is an award ID?** Public PIIDs identify procurement instruments in context. We retain agency, parent context where supported and the source-native key.
7. **What does a modification tell me?** It may reflect administrative, funding or substantive action. Signed terms establish specific authority.
8. **Can you show what a vendor was paid?** Only comparable authoritative payment evidence supports that conclusion. Award obligations are commitments.
9. **Does a missing row prove something went wrong?** No. Coverage, reporting lag, suppression, corrections or source selection can explain it.
10. **Can you certify an audit finding?** We deliver research and evidence preparation. Your reviewer determines sufficiency within their engagement.
11. **What does $250 buy?** One public award and date window, up to 20 approved rows, memo, timeline, observations, inventory, replay instructions and one correction pass.
12. **What does $500 add?** One cohort of up to four awards and 80 rows, coverage matrix, portable evidence packet where permitted, machine-readable observations and a 30-minute handoff.
13. **How quickly can you deliver?** Estimate 1–3 or 3–7 business days after scope, authorization and usable inputs.
14. **What if you find nothing?** A scope-compliant report states zero supported observations, how much was reviewed and the limits.
15. **Can we reproduce it without you?** The agreed packet provides exact source references, hashes and offline replay steps. Verify the synthetic example now.
16. **Does hashing prove the records are genuine?** It checks byte equality against a known digest. Source authenticity and custody need separate evidence.
17. **Can you monitor changes monthly?** Current delivery is manual and fixed-scope. Discuss a repeat cycle only after one useful delivery.
18. **Can we share internal documents?** Only under an authorized agreement, with minimum necessary data and an approved private channel. The demo uses fictional data.
19. **What about payment and scope changes?** We propose half at agreement and half at acceptance, with written limits and terms. Extra scope needs a new written agreement.
20. **Is the tool university-endorsed or connected to a regulator?** This is an independent project. Do not imply institutional endorsement, government authority or any reward outcome.

Qualify a conversation by recording the existing task, relevant buyer role, example inputs, price or acquisition path and next step. Ask for one measurable acceptance criterion. A request for broad ongoing surveillance, a fraud allegation or a guaranteed payment outcome is outside the offer.

## Practice the offline compiler

In a checkout that includes the Phase 4C30 engine, use the exact [compile, verify and approve commands](../commercial-c30/README.md#operator-commands). The input is an explicitly authorized packet and its independently recorded digest, exact award identity, date window and engagement reference. The compiler creates PDF, HTML, JSON, a verification ZIP and a completion receipt. Verify regenerates the package offline. Approve records a separate human checklist bound to the exact archive. Neither command transfers files. Customer recipients can read the PDF and HTML without Python. Technical reviewers reproduce the ZIP with the pinned renderer.

**Practice exercise.** Present fictional DEMO-1002 to a capture lead who asks whether P00002 was erroneous. Say: “Two supplied fixture rows give different action dates, March 2 and March 3. One omits the action type. The report preserves both records and their exact locations. The signed modification and revision history would help verify the controlling date.” Show the source appendix. If asked how much was paid, explain what an obligation represents and state that these records do not establish a payment, error amount, intent or recoverable loss.

**Sales rehearsal.** If an audit lead wants a workpaper, agree on one reviewer, source coverage and independent replay criteria. If a capture consultant asks for alerts, offer one historical report first. If an intelligence provider asks to integrate the export, show the JSON and discuss a manually delivered pilot before proposing scheduled ingestion. Fresh-source delivery and commercial labor savings still need independent validation.
