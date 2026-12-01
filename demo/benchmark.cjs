/* Optional machine benchmark. Requires an existing Playwright module and Chromium. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync } = require('node:child_process');
const { performance } = require('node:perf_hooks');
const { chromium } = require('playwright');

const root = path.dirname(__dirname);
const fixture = path.join(__dirname, 'procurement-fixtures.json');
const html = fs.readFileSync(path.join(__dirname, 'procurement.html'), 'utf8');
const python = process.env.PYTHON || 'python';
function run(args) {
    const result = spawnSync(python, args, { cwd: root, encoding: 'utf8' });
    assert.equal(result.status, 0, result.stderr);
    return result.stdout;
}
async function elapsed(operation) {
    const start = performance.now();
    await operation();
    return performance.now() - start;
}
function median(values) {
    return Math.round(values.sort((a, b) => a - b)[Math.floor(values.length / 2)] * 10) / 10;
}

async function main() {
    const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'procurement-benchmark-'));
    const browser = await chromium.launch({ executablePath: process.env.CHROMIUM || '/usr/bin/chromium',
        headless: true, args: ['--no-sandbox'] });
    const samples = { dashboard: [], raw: [] };
    try {
        const page = await browser.newPage({ offline: true });
        for (let iteration = 0; iteration < 7; iteration++) {
            await page.goto("about:blank");
            await page.setContent(html);
            const ui = [];
            ui.push(await elapsed(async () => {
                await page.getByLabel('Search records').fill('DEMO-1002');
                await page.locator('#case-B a[href="#record-b-mirror"]').first().click();
                assert.equal(await page.locator('#record-b-mirror').getAttribute('open'), '');
            }));
            ui.push(await elapsed(async () => {
                assert.equal(await page.locator('#case-B tbody tr').count(), 2);
                assert.match(await page.locator('#case-B tbody').innerText(), /P00002/);
            }));
            ui.push(await elapsed(async () => {
                const observation = page.locator('#case-B li').filter({ hasText: 'conflicting action_date' });
                assert.equal(await observation.locator('a').count(), 2);
                assert.match(run(['-m', 'demo.procurement', '--verify']), /report_sha256/);
            }));
            const saved = path.join(temp, 'case.json');
            ui.push(await elapsed(async () => {
                const download = page.waitForEvent('download');
                await page.locator('#case-B').getByText('Download evidence report').click();
                await (await download).saveAs(saved);
            }));
            run(['-m', 'demo.procurement', '--verify-report', saved]);

            // Raw-file baseline models an analyst's steps with a deterministic script.
            // It uses the same evidence and report schema, but no dashboard or renderer.
            const raw = [];
            let bundle, caseData, records, conflict;
            raw.push(await elapsed(() => {
                bundle = JSON.parse(fs.readFileSync(fixture, 'utf8'));
                caseData = bundle.cases.find(item => item.award === 'DEMO-1002');
                assert.ok(caseData.source_records.find(record => record.id === 'b-mirror'));
            }));
            raw.push(await elapsed(() => {
                records = caseData.source_records.filter(record => record.modification === 'P00002')
                    .sort((a, b) => a.action_date.localeCompare(b.action_date));
                assert.equal(records.length, 2);
            }));
            raw.push(await elapsed(() => {
                conflict = new Set(records.map(record => record.action_date)).size === 2;
                assert.ok(conflict);
                assert.match(run(['-m', 'demo.procurement', '--verify']), /report_sha256/);
            }));
            raw.push(await elapsed(() => {
                // Independently assemble scenario B, including exact locators and row hashes.
                run(['-c', [
                    'import hashlib, sys',
                    'from pathlib import Path',
                    'from src.evidence_io import canonical, digest, strict_json',
                    'raw = Path(sys.argv[1]).read_bytes()',
                    'original = strict_json(raw)["cases"][1]',
                    'rows = original.pop("source_records")',
                    'from datetime import date',
                    'obs = []',
                    'for row in rows:',
                    '    if not row["action_type"]:',
                    '        obs.append(dict(kind="missing",message="Missing action_type",records=[row["id"]]))',
                    '    days = (date.fromisoformat(row["published_date"])-date.fromisoformat(row["action_date"])).days',
                    '    if days > 7:',
                    '        obs.append(dict(kind="delay",message=f"Publication observed {days} calendar days after action. The seven-day demo threshold is a review cue.",records=[row["id"]]))',
                    'assert len({row["action_date"] for row in rows}) == 2',
                    'obs.append(dict(kind="inconsistent",message="P00002 has conflicting action_date values.",records=[row["id"] for row in rows]))',
                    'refs = [dict(id=row["id"],locator=f"/cases/1/source_records/{i}",sha256=digest(row),record=row) for i,row in enumerate(rows)]',
                    'case = dict(**original,status="Needs review",follow_up="Check revision history and publication dates.",evidence_completeness="Gaps remain",financial_comparison_authorized=False,materiality=None,observations=obs,source_records=refs)',
                    'value = dict(schema_version=1,profile="synthetic",rule="synthetic-procurement-quality-v1",fixture_sha256=hashlib.sha256(raw).hexdigest(),cases=[case])',
                    'Path(sys.argv[2]).write_text(canonical(value)+"\\n")'
                ].join('\n'), fixture, path.join(temp, 'raw.json')]);
                assert.deepEqual(fs.readFileSync(path.join(temp, 'raw.json')), fs.readFileSync(saved));
            }));
            if (iteration) {
                samples.dashboard.push(ui);
                samples.raw.push(raw);
            }
        }
        await page.getByLabel('Search records').fill('');
        await page.getByLabel('Review status').selectOption('Financial comparison blocked');
        assert.equal(await page.locator('#count').textContent(), '1 record');
        assert.match(await page.locator('#case-C').innerText(), /Financial comparison disabled/);
        await page.getByLabel('Search records').fill('ABSENT-999');
        assert.equal(await page.locator('#count').textContent(), '0 records');
        console.log(JSON.stringify({
            chromium: browser.version(), runs: 6,
            columns: ['locate', 'trace', 'reproduce', 'assemble'],
            milliseconds: Object.fromEntries(Object.entries(samples).map(([k, rows]) =>
                [k, rows[0].map((_, i) => median(rows.map(r => r[i])))])),
            procedural_steps: {
                dashboard: ['search award', 'open source citation', 'read timeline', 'inspect observation refs',
                    'run verification', 'save download'],
                raw: ['open fixture', 'find award', 'find row ID', 'find matching modification rows',
                    'order dates', 'compare action dates', 'run verification', 'assemble report', 'save report']
            }
        }, null, 2));
    } finally {
        await browser.close();
        fs.rmSync(temp, { recursive: true, force: true });
    }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
