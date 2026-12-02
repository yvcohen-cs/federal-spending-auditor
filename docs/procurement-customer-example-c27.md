# Procurement data-quality review
**Synthetic example · Three fictional awards**

## Executive summary

Three example awards were reviewed for traceable modification records, missing
fields, conflicting dates and exact source identity. One had consistent demo
fields and was ready for review. One needed review. One could not be matched
across sources, so its financial comparison was blocked. No real procurement
activity, loss or compliance breach was evaluated.

## Portfolio and review priorities

| Award · agency | Modification history and observation | Evidence and next action |
| --- | --- | --- |
| DEMO-1001 · DEMO-01 | Initial award on January 5, 2026, followed by an administrative modification on February 5. The two records carry consistent award and agency identity and the expected demo fields. | Ready for review. Inspect `a-base` and `a-mod` to verify the chronology against the saved records. The fixture cannot confirm signed terms. |
| DEMO-1002 · DEMO-02 | Two observations of P00002 list March 2 and March 3 as the action date. Both show a 14-calendar-day lag to publication. The mirror record omits action type. | Needs review. Compare `b-original` and `b-mirror`, then check timestamp definitions and revision history before deciding whether the feeds disagree. The demo lag is a review cue. |
| DEMO-1003 · DEMO-03 | The saved award record lists DEMO-1003. The comparison record carries DEMO-1093 even though both have a modification labeled P00001. | Financial comparison blocked. `c-other` is shown for comparison context and belongs to a different award. Obtain an exact identity match before any further comparison. |

## Supporting records and verification

Download and open the
[offline HTML workspace](https://github.com/yvcohen-cs/federal-spending-auditor/blob/8e00a93161965c2bd912caf911509317f586346a/demo/procurement.html).
Each observation links to a record with the original fixture row, JSON Pointer
and SHA-256. Choose **Download evidence report** on a scenario to save its
structured observations and supporting records. The fixture is available
[as JSON](https://github.com/yvcohen-cs/federal-spending-auditor/blob/8e00a93161965c2bd912caf911509317f586346a/demo/procurement-fixtures.json).

From the repository checkout at dashboard revision
`8e00a93161965c2bd912caf911509317f586346a`, verify without internet access:

```sh
python -m demo.procurement --verify
python -m demo.procurement --verify-report /path/to/scenario-B-evidence.json
```

The exact fixture SHA-256 is
`b757cb92141e98ac51e4a03326efea8adec3d05decf4840d123988175e5b7f58`.
All financial comparisons stay disabled and materiality remains unknown.
