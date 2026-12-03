# A reviewable history for a public contract award

Give a colleague an award timeline they can check without retracing your search. Each observation includes the record identifier, the field compared, a source locator, and what is still unknown. The workflow suits audit workpaper preparation, capture research, and procurement intelligence teams that need a bounded review.

| Fixed scope | Delivery |
| --- | --- |
| **$250 award-history report** | One exact public prime award, one date window, up to 20 authorized rows. Receive a summary, modification timeline, source-linked observations, inventory and offline verification instructions. |
| **$500 procurement-data pilot** | Up to four exact awards and 80 authorized rows within one registered cohort. Receive the report deliverables, a coverage matrix, machine-readable observations, a portable evidence packet where permitted and a 30-minute handoff. |

Each quote includes one factual correction pass. Typical planning windows are 1–3 and 3–7 business days after usable inputs and authorization. Coverage gaps, duplicate records, and conflicting dates remain visible. A partial packet can support narrow observations, with limitations stated on the first page. Award data alone cannot establish an invoice, payment, improper payment, contracting authority, or fraud.

[Printable synthetic sample](sample.html) · [Evidence JSON](../examples/procurement-sample-c28.json) · [Offline dashboard](../../demo/procurement.html)

## Three-minute demo

1. **0:00–0:35** Open the downloaded dashboard in a browser. Say that all three records are fictional scenarios. Search DEMO-1002 or select **Needs review**.
2. **0:35–1:25** Find P00002. Open the two exact source records and show both action dates and the missing action type. Explain that the 14-day fixture observation lag and the seven-day demo cue are distinct from a legal reporting deadline.
3. **1:25–2:10** Point to each JSON Pointer and SHA-256. Download the evidence report and show the printable memo next to the original fields. The two rows support a dated disagreement and leave the controlling date open.
4. **2:10–3:00** Run `python -m demo.procurement --verify-report docs/examples/procurement-sample-c28.json` from the repository root, or use the downloaded file as the argument. Show the synthetic profile and receipt. Close with a question about one existing buyer workflow and the evidence they accept.

Continue with the [delivery procedure and templates](delivery.md), [founder training](training.md), [market comparison](market.md), [research proposals](reward-research.md), and [VA operator preflight](va-preflight.md).
