"""Synthetic-only recovery intake and evidence-claim regression tests."""
from copy import deepcopy
import hashlib

import pytest

from src import dependency_resolution as c21
from src.evidence_io import canonical, digest


def test_missing_authorized_recipe_is_blocked(tmp_path, capsys):
    assert c21.main(['--recovery-readiness', str(tmp_path)]) == 2
    assert capsys.readouterr().out == '{"error_code":"missing_file","state":"BLOCKED"}\n'


@pytest.mark.parametrize('change', ['missing', 'altered', 'swapped'])
def test_archive_slots_are_content_pinned(tmp_path, change):
    contents = [b'synthetic archive eleven', b'synthetic archive twenty-three']
    paths = [tmp_path / filename for filename in c21.RECOVERY_ARCHIVES]
    for path, content in zip(paths, contents):
        path.write_bytes(content)
    expected = [hashlib.sha256(content).hexdigest() for content in contents]
    assert c21._recovery_archive_hashes(paths, expected) == expected
    if change == 'missing':
        paths[0].unlink()
    elif change == 'altered':
        paths[0].write_bytes(b'changed synthetic bytes')
    else:
        paths[0].write_bytes(contents[1])
        paths[1].write_bytes(contents[0])
    with pytest.raises(ValueError, match='missing_file|baseline_archive_hash_mismatch'):
        c21._recovery_archive_hashes(paths, expected)


@pytest.mark.parametrize('path', ['../outside', '/outside', 'unapproved-link'])
def test_recovery_rejects_paths_outside_staging_root(tmp_path, path):
    (tmp_path / 'unapproved-link').symlink_to(tmp_path.parent, target_is_directory=True)
    cases = [{'collections': [path], 'scope': {}} for _ in range(24)]
    (tmp_path / 'cases.json').write_text(canonical(cases))
    with pytest.raises(ValueError, match='unsafe_path|unsafe_or_unreadable_root'):
        c21._recovery_cases(tmp_path)


@pytest.mark.parametrize('fault', ['identity', 'plan', 'case', 'query'])
def test_target_identity_and_hashes_are_checked(tmp_path, monkeypatch, fault):
    scope = {'piid': 'SYNTHETIC', 'parent_piid': 'PARENT'}
    plan = {'original_case_sha256': 'synthetic case hash', 'original_requirement_id': 'synthetic ID'}
    query = hashlib.sha256(b'synthetic query response').hexdigest()
    target = {'scope': scope, **plan, 'plan_sha256': digest(plan), 'original_query_body_sha256': query}
    case = {'scope': deepcopy(scope), 'collections': [str(tmp_path)],
            'c21_parent_capture': 'synthetic-child', 'c21_parent_history': 'synthetic-parent'}
    monkeypatch.setattr(c21, 'plan', lambda case, *, live: plan)
    monkeypatch.setattr(c21, 'snapshot', lambda path: {})
    monkeypatch.setattr('src.award_validation.collection_pagination',
                        lambda _: [{'source': 'usaspending', 'evidence': [{'body_sha256': query}]}])
    c21._recovery_target(case, target)
    if fault == 'identity':
        case['scope']['parent_piid'] = 'WRONG'
    elif fault == 'plan':
        target['plan_sha256'] = 'changed'
    elif fault == 'case':
        target['original_case_sha256'] = 'changed'
    else:
        target['original_query_body_sha256'] = 'changed'
    with pytest.raises(ValueError, match='target_scope_or_roles|target_plan_mismatch|original_query_mismatch'):
        c21._recovery_target(case, target)


@pytest.mark.parametrize('fault', ['nonterminal', 'parent', 'synthetic', 'financial', 'fresh'])
def test_invalid_replay_cannot_claim_recovered_original(fault):
    # Stub only the report boundary, using authored state to test the intake gate.
    target = {'original_requirement_id': 'synthetic requirement'}
    assessment = {
        'source': {'current_source_parent_link': 'verified_source_local_summary_link',
                   'transaction_contract': {'histories': [{'source_contract_satisfied': True}], 'failures': []}},
        'parent': {'failures': []},
        'resolved_original_impacts': [target],
    }
    value = {
        'profile': 'live',
        'qualification_scope': 'original_24_case_cohort',
        'supplied_original_case_bindings': [{}] * 24,
        'baseline_package_verifications': [{'archive_sha256': 'synthetic digest'}],
        'newly_resolved_real_source_requirements': ['synthetic requirement'],
        'cases': [{'assessment': assessment}],
        'financial_comparison_authorized': False,
        'financial_eligibility_changed': False,
        'production_readiness_changed': False,
        'historical_parent_applicability_intervals_established': 0,
        'authoritative_real_source_correction_edges': 0,
    }
    if fault == 'nonterminal':
        assessment['source']['transaction_contract']['histories'][0]['source_contract_satisfied'] = False
    elif fault == 'parent':
        assessment['parent']['failures'].append({'reason': 'synthetic parent mapping failure'})
    elif fault == 'synthetic':
        value['profile'] = 'synthetic'
    elif fault == 'financial':
        value['financial_comparison_authorized'] = True
    else:
        assessment['capture_identity'] = 'new synthetic capture'
    with pytest.raises(ValueError, match={
        'nonterminal': 'terminal_child', 'parent': 'valid_parent',
        'synthetic': 'cohort_or_baseline', 'financial': 'unsupported_evidence_claim',
        'fresh': 'original_report_hash_mismatch',
    }[fault]):
        c21._recovery_result(value, [target], ['synthetic digest'])
