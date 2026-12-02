"""Build and independently verify the offline synthetic procurement demonstration."""
import argparse
import base64
from datetime import date
import hashlib
from pathlib import Path

from src.evidence_io import canonical, digest, strict_json
from src.review_packet_html import text

ROOT = Path(__file__).resolve().parent
FIXTURE = ROOT / 'procurement-fixtures.json'
HTML = ROOT / 'procurement.html'
REQUIRED = ('source', 'award', 'agency', 'modification', 'action_date', 'published_date', 'action_type')
VERIFY = 'python -m demo.procurement --verify'
RULE = 'synthetic-procurement-quality-v1'


def report(raw):
    bundle = strict_json(raw)
    if (bundle.get('profile') != 'synthetic' or type(bundle.get('schema_version')) is not int
            or bundle['schema_version'] != 1 or [c['id'] for c in bundle['cases']] != ['A', 'B', 'C']):
        raise ValueError('The dashboard demo requires a version 1 synthetic fixture.')
    results = []
    used_ids = set()
    for case in bundle['cases']:
        observations = []
        references = []
        by_modification = {}
        def observe(kind, message, ids):
            observations.append({'kind': kind, 'message': message, 'records': ids})
        for index, row in enumerate(case['source_records']):
            record_id = row['id']
            if record_id in used_ids:
                raise ValueError('Duplicate source record ID.')
            used_ids.add(record_id)
            references.append({'id': record_id, 'locator': f"/cases/{len(results)}/source_records/{index}",
                               'sha256': digest(row), 'record': row})
            missing = [field for field in REQUIRED if not row.get(field)]
            if missing:
                observe('missing', 'Missing ' + ', '.join(missing), [record_id])
            if (row.get('award'), row.get('agency')) != (case['award'], case['agency']):
                observe('unmatched', 'Exact award and agency identity did not match.', [record_id])
                continue
            if row.get('action_date') and row.get('published_date'):
                lag = (date.fromisoformat(row['published_date']) - date.fromisoformat(row['action_date'])).days
                if lag < 0:
                    observe('inconsistent', 'Publication precedes the recorded action date.', [record_id])
                elif lag > 7:
                    observe('delay', f'Publication observed {lag} calendar days after action. '
                            'The seven-day demo threshold is a review cue.', [record_id])
            if row.get('modification'):
                by_modification.setdefault(row['modification'], []).append(row)
        for label, group in sorted(by_modification.items()):
            for field in ('action_date', 'action_type'):
                defined = [row for row in group if row.get(field)]
                if len({row[field] for row in defined}) > 1:
                    observe('inconsistent', f'{label} has conflicting {field} values.',
                            [row['id'] for row in defined])
        if not observations:
            observe('consistent', 'Saved records have matching identity and required fields.',
                    [ref['id'] for ref in references])
        kinds = {item['kind'] for item in observations}
        status = ('Financial comparison blocked' if 'unmatched' in kinds else
                  'Needs review' if kinds != {'consistent'} else 'Ready for review')
        results.append({'id': case['id'], 'title': case['title'], 'award': case['award'],
                        'agency': case['agency'], 'status': status,
                        'follow_up': {'A': 'Review the source record and modification.',
                                      'B': 'Check revision history and publication dates.',
                                      'C': 'Obtain a source record with the exact matching award ID.'}[case['id']],
                        'evidence_completeness': 'Complete demo fields' if kinds == {'consistent'} else 'Gaps remain',
                        'financial_comparison_authorized': False, 'materiality': None,
                        'observations': observations, 'source_records': references})
    return {'schema_version': 1, 'profile': 'synthetic', 'rule': RULE, 'fixture_sha256':
            hashlib.sha256(raw).hexdigest(), 'cases': results}


def _case_html(case, full):
    eid = text(case['id'])
    report_bytes = (canonical({**full, 'cases': [case]}) + '\n').encode()
    download = base64.b64encode(report_bytes).decode()
    status = text(case['status'])
    timeline = []
    sources = []
    for ref in sorted(case['source_records'], key=lambda r: (r['record'].get('action_date') or '', r['id'])):
        row = ref['record']
        anchor = 'record-' + text(ref['id'])
        timeline.append(f'<tr><td>{text(row.get("action_date"))}</td><td>{text(row.get("published_date"))}</td>'
                        f'<td>{text(row.get("modification"))}</td><td>{text(row.get("action_type"))}</td>'
                        f'<td><a href="#{anchor}">{text(ref["id"])}</a></td></tr>')
        sources.append(f'<details id="{anchor}"><summary>{text(ref["id"])} · {text(row.get("source"))}</summary>'
                       f'<p><code>{text(ref["locator"])}</code> · SHA-256 <code>{text(ref["sha256"])}</code></p>'
                       f'<pre>{text(canonical(row))}</pre></details>')
    observations = []
    for observation in case['observations']:
        links = ', '.join(f'<a href="#record-{text(record)}">{text(record)}</a>'
                          for record in observation['records'])
        observations.append(f'<li>{text(observation["message"])} <span class="refs">{links}</span></li>')
    return (f'<article data-card data-status="{status}" id="case-{eid}"><header class="case-head">'
            f'<div><span class="eyebrow">Scenario {eid} · {text(case["agency"])}</span>'
            f'<h2>{text(case["title"])}</h2><span class="mono">{text(case["award"])}</span></div>'
            f'<span class="pill pill-{eid.lower()}">{status}</span></header>'
            f'<div class="quality"><span>{text(case["evidence_completeness"])}</span>'
            '<span>Financial comparison disabled</span></div>'
            f'<h3>Observations</h3><ul>{"".join(observations)}</ul>'
            f'<p class="follow"><strong>Follow-up</strong> {text(case["follow_up"])}</p>'
            '<h3>Modification timeline</h3><div class="scroll"><table><thead><tr>'
            '<th>Action date</th><th>Published</th><th>Modification</th><th>Type</th><th>Source</th>'
            f'</tr></thead><tbody>{"".join(timeline)}</tbody></table></div>'
            f'<h3>Source records</h3>{"".join(sources)}'
            f'<a class="download" download="scenario-{eid}-evidence.json" '
            f'href="data:application/json;base64,{download}">Download evidence report</a></article>')


def render(value):
    css = (ROOT / 'procurement.css').read_text()
    script = (ROOT / 'procurement.js').read_text()
    def hash_source(contents):
        return base64.b64encode(hashlib.sha256(contents.encode()).digest()).decode()
    csp = (f"default-src 'none'; style-src 'sha256-{hash_source(css)}'; "
           f"script-src 'sha256-{hash_source(script)}'; base-uri 'none'; form-action 'none'")
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta http-equiv="Content-Security-Policy" content="{text(csp)}">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>Procurement review workspace</title><style>{css}</style></head><body>'
            '<a class="skip" href="#records">Skip to records</a><header class="top"><div class="wrap">'
            '<span class="eyebrow">Federal Spending Auditor</span><h1>Procurement review workspace</h1>'
            '<p>Trace contract changes, review data gaps, and save evidence for a second reviewer.</p>'
            '<span class="synthetic">Synthetic demo · Illustrative records only</span></div></header>'
            '<main class="wrap" id="records"><section class="tools" aria-label="Record filters">'
            '<label>Search records<input type="search" id="query" placeholder="Award, agency, modification, or record ID"></label>'
            '<label>Review status<select id="status"><option value="">All statuses</option>'
            '<option>Ready for review</option><option>Needs review</option>'
            '<option>Financial comparison blocked</option></select></label>'
            f'<output id="count" aria-live="polite">{len(value["cases"])} records</output></section>'
            + ''.join(_case_html(case, value) for case in value['cases'])
            + '<aside><h2>Reproduce this demonstration</h2><p>From a checkout of the repository:</p>'
            f'<pre><code>{VERIFY}\npython -m demo.procurement --verify-report scenario-C-evidence.json</code></pre><p>Fixture SHA-256 <code>{text(value["fixture_sha256"])}</code></p>'
            f'</aside></main><script>{script}</script></body></html>\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true', help='Compare the saved dashboard with a new offline build.')
    parser.add_argument('--verify-report', type=Path, help='Verify a downloaded scenario evidence report.')
    args = parser.parse_args()
    if args.verify and args.verify_report:
        parser.error('Choose one verification mode.')
    value = report(FIXTURE.read_bytes())
    expected = render(value).encode()
    if args.verify_report:
        report_bytes = args.verify_report.read_bytes()
        if not any(report_bytes == (canonical({**value, 'cases': [case]}) + '\n').encode()
                   for case in value['cases']):
            parser.exit(1, 'Evidence report does not match any synthetic scenario.\n')
        print(canonical({'profile': 'synthetic', 'report_sha256': hashlib.sha256(report_bytes).hexdigest()}))
    elif args.verify:
        if HTML.read_bytes() != expected:
            parser.exit(1, 'Saved dashboard does not match the synthetic fixture and renderer.\n')
        print(canonical({'profile': value['profile'], 'fixture_sha256': value['fixture_sha256'],
                         'report_sha256': digest(value), 'dashboard_sha256': hashlib.sha256(expected).hexdigest()}))
    else:
        HTML.write_bytes(expected)


if __name__ == '__main__':
    main()
