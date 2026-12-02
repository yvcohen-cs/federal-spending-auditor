# Procurement records that a reviewer can trace

For procurement research, capture support and audit teams that need a small, reviewable packet from public contract records. Each observation points to the exact record and explains what would change the interpretation.

| Offer | What you receive |
| --- | --- |
| **$250 award history report** | One agreed public prime award, up to 20 authorized transaction rows and one date window. One-page summary, a source-linked modification timeline and observation table, plus a portable source inventory, hashes, source packet where redistribution is permitted, and offline verification instructions. One factual correction pass. Target 1–3 business days after usable inputs. |
| **$500 bounded data-quality pilot** | One approved public cohort, up to four exact awards and 80 authorized history rows. Includes the report deliverables, a cohort coverage matrix, source-linked observations, exclusions and alternative explanations, ZIP and digest, machine-readable observations, replay instructions and a 30-minute handoff. One factual correction pass. Target 3–7 business days after approval and usable inputs. |

**Acceptance.** The written scope states identities, source roles, limits, date window, expected fields and permitted use. Every observation cites a source row and its digest. The reader can verify the source inventory and reproduce the supported observations offline from the supplied packet. Missing records, truncated history and ambiguity are flagged. A report with zero supported observations can meet acceptance when coverage and limits are documented. Stop and record the reason if inputs or permissions cannot support delivery.

**Try the sample.** Open [the dashboard](../demo/procurement.html) locally and filter to **Needs review**. For DEMO-1002, open both cited records for P00002. Compare the reporting lag, missing action type and inconsistent action dates against their source fields. Download the case evidence or use the [same synthetic report](examples/procurement-sample-c28.json). From the repository root:

```sh
python -m demo.procurement --verify
python -m demo.procurement --verify-report docs/examples/procurement-sample-c28.json
```

The sample uses fictional awards and fields to demonstrate traceability. Public reports may omit signed modifications, invoices, disbursements or internal reporting timestamps. The service supplies research and review support. It gives no assurance, legal opinion, fraud score, loss estimate, financial eligibility or recollection of missing historical evidence. Public-source requests and handling depend on approved scope.

## Prospect review and draft messages

Public service pages establish workflow fit. Buyer interest, budgets and permission to contact remain unverified.

| Organization | Workflow and disposition |
| --- | --- |
| Castro & Company | Audit and attestation services. First interview candidate for traceable workpaper preparation in an advisory context, subject to method and independence requirements. [Services](https://castroco.com/audit-services/) |
| Red Team Consulting | Capture and bid support. Second candidate for a scoped award-history report. [Services](https://redteamconsulting.com/services/) |
| OST Global Solutions | Capture management. Alternate buyer for a manual history and modification packet. [Services](https://www.ostglobalsolutions.com/business-development-bd-consulting/capture-management-consulting/) |
| Public Spend Forum | Procurement market intelligence and supplier-discovery workflow. Possible distribution or comparison discussion after one paid report. [GovAIRS](https://www.publicspendforum.net/landing-govairs/) |
| POGO | Published contracting oversight analyses. Design feedback prospect where one case requires repeat citations. No purchasing inference. [Example](https://www.pogo.org/analyses/contracting-scandals-at-dhs-underscore-need-for-reforms) |
| Good Jobs First | Public subsidy and incentive records with source methodology. Optional design feedback on reproducibility across different datasets. [Methodology](https://subsidytracker.goodjobsfirst.org/pages/user-guide-methodology) |
| GovCon Chamber | Member education and networking. Possible introductions after validation. [About](https://www.govconchamber.com/about) |
| Govology | Procurement market prospecting training. Potential teaching example after service validation. [Training](https://govology.com/product/prospecting-for-government-market-opportunities/) |
| NASPO | Procurement market research training. Public sector training workflow and possible design feedback, with prospective purchasing barriers. [Course](https://www.naspo.org/procurement-u/course-catalog/102-introduction-to-market-research/) |
| Management Concepts | Acquisition and contracting training. Defer until an actual need for a traceability training module is established. [Training](https://www.managementconcepts.com/training/training-topics/acquisition-contracting/) |

**Draft to an audit advisory lead**

> Subject — Public award records with reproducible citations
>
> I’m testing a fixed-scope service that turns one public award’s modification history into a short review memo with source locators and an offline verification packet. Would you have 15 minutes to discuss how your team prepares or reviews this kind of documentation today? I can show a fictional example. A single-award report would cost $250 after we agree on inputs and acceptance criteria.

**Draft to a capture lead**

> Subject — A traceable award history for capture research
>
> When your team looks up an incumbent award, how do you assemble its modification history and explain gaps to a reviewer? I’m testing a $250 single-award report and a $500 pilot covering up to four awards. Would you review a short fictional sample and tell me which parts would save a step in your current process?

Start with one approved message to a role through a public business channel. Record the recipient, approved wording and scope, and any explicit response. Send only with separate authorization. Commercial planning assumptions and decision gates are in the [decision packet](procurement-revenue-c28.md).
