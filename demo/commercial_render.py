"""Offline customer report views with a shared content model."""
from html import escape
import io
from textwrap import wrap


def sections(report):
    scope = report["scope"]
    yield "Executive summary", [
        f"{len(report['awards'])} award(s) reviewed for {scope['start']} to {scope['end']}.",
        f"{report['observation_count']} supported observation(s) in the supplied in-scope records.",
        "The report describes the supplied records. Financial comparison, payment, loss, "
        "fraud and historical recovery conclusions are unsupported.",
        "Manual review is required. Check coverage limits before relying on this report.",
    ], (), ()
    yield "Coverage matrix", [
        "Rows outside the date window remain in the verification packet. Empty or incomplete histories "
        "leave underlying activity unknown.",
    ], ("Native award ID", "Received", "In scope", "Excluded", "Coverage"), [
        (a["native"], a["rows_received"], len(a["timeline"]), a["rows_excluded_by_date"], a["coverage"])
        for a in report["awards"]
    ]
    for award in report["awards"]:
        yield f"Award {award['award']}", [
            f"Awarding agency code: {award['agency']}. Native award ID: {award['native']}.",
            "Reported action obligations are source-recorded USD commitments. No totals, comparisons "
            "or payment inference are produced.",
            "No in-scope rows were supplied." if not award["timeline"] else "Timeline of supplied in-scope actions.",
        ], ("Action date", "Modification", "Action type", "Reported obligation", "Record ID"), [
            (row["date"], row["modification"] or "Unavailable", row["action_type"] or "Unavailable",
             row["obligation"] if row["obligation"] is not None else "Unavailable", row["id"])
            for row in award["timeline"]
        ]
        findings = award["observations"]
        items = []
        if award["coverage"] == "incomplete or missing" or not award["timeline"]:
            items.append("Follow-up for coverage: obtain authorized missing pages or confirm the window at source.")
        for index, finding in enumerate(findings, 1):
            refs = "; ".join(f"{ref['artifact']} {ref['locator']}" for ref in finding["citations"])
            items.extend([f"{index}. {finding['statement']}", f"Possible explanations: {finding['alternatives']}",
                          f"Follow-up: {finding['follow_up']}", f"Sources: {refs}"])
        if not findings:
            items.append("The supplied in-scope records support zero discrepancies under the implemented checks.")
        yield "Observations and follow-up", items, (), ()
    yield "Evidence appendix", [
        f"Profile: {report['profile']}. Capture identity: {report['capture']}.",
        f"Approved input SHA-256: {report['source_packet_sha256']}.",
        "Replay with the generating revision and environment. From its repository root run:",
        "python -m demo.commercial_report verify --archive verification.zip --approved-sha256 EXPECTED_DIGEST",
        "Add --approved-profile fresh when your independently authorized input is a fresh packet.",
        "Supply the independently authorized input digest. A matching hash checks exact bytes. "
        "Original publication, authority and redistribution permission require separate review.",
    ], ("Record", "Artifact", "Pointer", "Canonical row SHA-256"), [
        (row["id"], row["citation"]["artifact"], row["citation"]["locator"], row["citation"]["row_sha256"])
        for award in report["awards"] for row in award["timeline"]
    ]


def heading(report):
    return "Award history report" if report["scope"]["report_type"] == "award" else "Procurement data pilot"


def banner(report):
    return ("SYNTHETIC DEMONSTRATION - FICTIONAL DATA" if report["profile"] == "synthetic"
            else "FRESH SOURCE PACKET - MANUAL REVIEW REQUIRED")


def render_html(report):
    output = ["""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>Procurement evidence report</title><style>
:root{color:#142a40;background:#eef3f5;font:16px/1.5 system-ui,sans-serif}
main{max-width:66rem;margin:2rem auto;padding:clamp(1rem,4vw,3rem);background:white}
header{border-bottom:3px solid #176567;padding-bottom:1rem}
h1,h2{line-height:1.2}h1{margin:.25rem 0}h2{color:#16595d}
.profile{color:#844709;font-weight:700}section{margin:1.7rem 0}
.table{overflow:auto}table{width:100%;border-collapse:collapse;font-size:.9rem}
th,td{text-align:left;padding:.55rem;border-bottom:1px solid #cbd7df;overflow-wrap:anywhere}
th{background:#e9f3f3}p{overflow-wrap:anywhere}
@media print{:root{background:white}main{padding:0;margin:0}tr{break-inside:avoid}h2{break-after:avoid}}
</style><main><header>""",
              f'<div class="profile">{escape(banner(report))}</div><h1>{heading(report)}</h1>',
              f'<p>Engagement {escape(report["scope"]["engagement"])}</p></header>']
    for title, paragraphs, columns, rows in sections(report):
        output.append(f"<section><h2>{escape(title)}</h2>")
        output.extend(f"<p>{escape(p)}</p>" for p in paragraphs)
        if columns:
            output.append('<div class="table"><table><thead><tr>')
            output.extend(f'<th scope="col">{escape(c)}</th>' for c in columns)
            output.append("</tr></thead><tbody>")
            for row in rows:
                output.append("<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in row) + "</tr>")
            output.append("</tbody></table></div>")
        output.append("</section>")
    output.append("</main></html>\n")
    return "\n".join(output).encode()


def render_pdf(report):
    from matplotlib import rc_context, rcParamsDefault
    from matplotlib.backends.backend_pdf import PdfPages
    from matplotlib.figure import Figure

    pages = [[]]
    for title, paragraphs, columns, rows in sections(report):
        entries = [("heading", title)]
        for paragraph in paragraphs:
            entries.extend(("body", line) for line in wrap(paragraph, width=96))
        if columns:
            entries.extend(("column", line) for line in wrap(" | ".join(columns), 96))
            for row in rows:
                entries.extend(("body", line) for line in wrap(" | ".join(map(str, row)), 96))
        entries.append(("body", ""))
        # Start a section on the next page if it fits there in full. For a
        # long section, continue it without leaving a stranded heading.
        available = 41 - len(pages[-1])
        if pages[-1] and (available < 3 or available < len(entries) <= 41):
            pages.append([])
        while entries:
            available = 41 - len(pages[-1])
            pages[-1].extend(entries[:available])
            entries = entries[available:]
            if entries:
                pages.append([("heading", title + " (continued)")])
    stream = io.BytesIO()
    metadata = {"Title": heading(report), "Creator": "Procurement evidence report",
                "Producer": "Procurement evidence report", "CreationDate": None, "ModDate": None}
    with rc_context(rc=rcParamsDefault), PdfPages(stream, metadata=metadata) as pdf:
        for number, lines in enumerate(pages, 1):
            page = Figure(figsize=(8.5, 11))
            def draw(x, y, value, size, color, weight="normal"):
                page.text(x, y, value, fontsize=size, color=color, weight=weight,
                          fontfamily="DejaVu Sans Mono", parse_math=False)
            draw(.07, .955, banner(report), 9, "#854909", "bold")
            draw(.07, .912, heading(report), 20, "#142a40", "bold")
            for i, line in enumerate(wrap("Engagement " + report["scope"]["engagement"], 88)):
                draw(.07, .878 - .014 * i, line, 9, "#142a40")
            for i, (style, line) in enumerate(lines):
                draw(.07, .818 - .018 * i, line, 9.7 if style == "heading" else 8.5,
                     "#16595d" if style == "heading" else "#142a40",
                     "bold" if style != "body" else "normal")
            draw(.07, .044, f"Evidence review  |  Page {number} of {len(pages)}", 9, "#40596e")
            pdf.savefig(page)
    return stream.getvalue()
