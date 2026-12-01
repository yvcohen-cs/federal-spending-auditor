"""Offline dashboard observations carry their exact synthetic primary citations."""
import base64
import re

import pytest

from demo.procurement import FIXTURE, HTML, report, render, main
from src.evidence_io import canonical, digest, strict_json


def test_dashboard_matches_fixture_and_every_observation_has_a_source():
    value = report(FIXTURE.read_bytes())
    first, second, third = value['cases']
    assert first['status'] == 'Ready for review'
    assert {item['kind'] for item in second['observations']} == {'missing', 'inconsistent', 'delay'}
    assert third['status'] == 'Financial comparison blocked'
    for case in value['cases']:
        refs = {item['id']: item for item in case['source_records']}
        for observation in case['observations']:
            assert observation['records']
            assert set(observation['records']) <= refs.keys()
        assert all(digest(ref['record']) == ref['sha256'] for ref in refs.values())
        assert case['financial_comparison_authorized'] is False
        assert case['materiality'] is None
    page = render(value)
    assert page.encode() == HTML.read_bytes()
    downloads = re.findall(r'data:application/json;base64,([^"]+)', page)
    for encoded, case in zip(downloads, value['cases'], strict=True):
        assert strict_json(base64.b64decode(encoded)) == {**value, 'cases': [case]}


def test_rejects_real_input_and_escapes_markup_in_synthetic_records():
    inputs = strict_json(FIXTURE.read_bytes())
    inputs['profile'] = 'live'
    with pytest.raises(ValueError, match='synthetic'):
        report(canonical(inputs).encode())
    inputs['profile'] = 'synthetic'
    row = inputs['cases'][0]['source_records'][0]
    row['source'] = '<img src=x onerror=alert(1)>'
    del row['action_type']
    value = report(canonical(inputs).encode())
    assert 'Missing action_type' in str(value['cases'][0]['observations'])
    assert '<img' not in render(value)


def test_downloaded_report_verification_rejects_altered_bytes(tmp_path, monkeypatch, capsys):
    value = report(FIXTURE.read_bytes())
    downloaded = tmp_path / 'scenario-C-evidence.json'
    downloaded.write_text(canonical({**value, 'cases': [value['cases'][2]]}) + '\n')
    monkeypatch.setattr('sys.argv', ['procurement', '--verify-report', str(downloaded)])
    main()
    assert '"profile":"synthetic"' in capsys.readouterr().out
    downloaded.write_text(downloaded.read_text().replace('Gaps remain', 'Verified'))
    with pytest.raises(SystemExit, match='1'):
        main()
