#!/usr/bin/env python3
"""Check review-record structure and evidence references, not recommendation quality."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
CATALOG = {item['id']: item for item in json.loads((ROOT / 'catalog.json').read_text())}
REVIEW_SKILLS = {'review-inclusive-ux', 'review-microinteractions'}
CHECKS = {item['id']: item for item in json.loads((ROOT / 'principles/checks.json').read_text())}
EVIDENCE_TYPES = {'public-documentation', 'provided-research', 'provided-requirement', 'direct-observation', 'synthetic-scenario'}


def text(value):
    return isinstance(value, str) and bool(value.strip())


def validate_record(record):
    if not isinstance(record, dict):
        raise ValueError('A review record must be an object.')
    required = {'schemaVersion', 'skill', 'scenario', 'status', 'evidence', 'basis', 'artifact', 'openQuestions', 'limitations'}
    if record.get('skill') in REVIEW_SKILLS:
        required.add('reviewChecks')
    if set(record) != required:
        raise ValueError('Review record has missing or unsupported fields.')
    if type(record['schemaVersion']) is not int or record['schemaVersion'] != 1:
        raise ValueError('Use schemaVersion 1.')
    if not isinstance(record['skill'], str) or record['skill'] not in CATALOG or not text(record['scenario']):
        raise ValueError('Unknown skill or missing scenario.')
    if record['status'] not in ('proposed', 'blocked', 'ready-for-review'):
        raise ValueError('Status cannot imply validated, approved or shipped work.')
    if not isinstance(record['evidence'], list):
        raise ValueError('Evidence must be an array.')
    ids = set()
    for item in record['evidence']:
        if not isinstance(item, dict) or not text(item.get('id')) or item['id'] in ids or item.get('type') not in EVIDENCE_TYPES or not text(item.get('summary')):
            raise ValueError('Evidence needs unique IDs, supported types and summaries.')
        ids.add(item['id'])
        if item['type'] == 'public-documentation':
            source = urlparse(item.get('source', ''))
            if source.scheme != 'https' or not source.netloc or source.username or source.password:
                raise ValueError('Public documentation needs an HTTPS source without credentials.')
    if not isinstance(record['basis'], list) or any(not isinstance(item, str) or item not in ids for item in record['basis']):
        raise ValueError('Proposal basis contains an unknown evidence reference.')
    if not isinstance(record['limitations'], list) or not record['limitations'] or not all(text(item) for item in record['limitations']):
        raise ValueError('State the limits of the review.')
    if not record['basis'] and not any('no supporting evidence' in item.lower() for item in record['limitations']):
        raise ValueError('An unsupported proposal must explicitly state no supporting evidence was supplied.')
    expected = set(CATALOG[record['skill']]['fields'])
    artifact = record['artifact']
    if not isinstance(artifact, dict) or set(artifact) != expected:
        raise ValueError('Artifact fields must match this skill.')
    if not all(text(value) or (isinstance(value, list) and value and all(text(item) for item in value)) for value in artifact.values()):
        raise ValueError('Artifact sections must contain non-empty text, not invented numeric scores.')
    questions = record['openQuestions']
    if not isinstance(questions, list):
        raise ValueError('Open questions must be an array.')
    for question in questions:
        if not isinstance(question, dict) or not text(question.get('question')) or type(question.get('blocking')) is not bool or not text(question.get('owner')):
            raise ValueError('Each open question needs text, a boolean blocking flag and an owner or unassigned.')
    if any(question['blocking'] for question in questions) and record['status'] != 'blocked':
        raise ValueError('A blocking question must not be hidden by a readiness claim.')
    if record['skill'] in REVIEW_SKILLS:
        checks = record['reviewChecks']
        if not isinstance(checks, list) or not checks:
            raise ValueError('Choose at least one scoped review check.')
        evidence_by_id = {item['id']: item for item in record['evidence']}
        seen = set()
        for check in checks:
            if not isinstance(check, dict) or set(check) != {'id', 'status', 'evidence', 'rationale', 'verify'}:
                raise ValueError('Review checks need id, status, evidence, rationale and verify.')
            ident = check['id']
            if not isinstance(ident, str) or ident not in CHECKS or CHECKS[ident]['skill'] != record['skill'] or ident in seen:
                raise ValueError('Unknown, duplicate or wrong-skill review check.')
            seen.add(ident)
            if check['status'] not in ('observed-issue', 'observed-working', 'risk-to-test', 'not-tested', 'not-applicable'):
                raise ValueError('Use an evidence-scoped check status, not a general pass.')
            if not isinstance(check['evidence'], list) or any(not isinstance(ident, str) or ident not in evidence_by_id for ident in check['evidence']):
                raise ValueError('A review check refers to missing evidence.')
            if not text(check['rationale']) or not text(check['verify']):
                raise ValueError('Explain the check rationale and verification limit.')
            if check['status'].startswith('observed-'):
                observations = [evidence_by_id[ident] for ident in check['evidence'] if evidence_by_id[ident]['type'] in ('direct-observation', 'provided-research')]
                if not any(item.get('mode') in CHECKS[check['id']]['observedModes'] for item in observations):
                    raise ValueError('This observed claim needs relevant observation evidence and a supported mode; documentation or a screenshot cannot establish every behaviour.')
    return record


def check_repo():
    scenarios = json.loads((ROOT / 'validation/scenarios.json').read_text())
    count = 0
    for scenario in scenarios:
        path = ROOT / 'examples' / (scenario['id'] + '.json')
        records = json.loads(path.read_text())
        expected_skills = set(scenario.get('skills', CATALOG))
        if not expected_skills <= set(CATALOG) or len(records) != len(expected_skills) or {r['skill'] for r in records} != expected_skills:
            raise ValueError(f'{path.name} needs one record for each of its scoped skills.')
        for record in records:
            validate_record(record)
            if record['scenario'] != scenario['id']:
                raise ValueError('Example scope does not match its scenario.')
            count += 1
    # Validate local documentation links without following any network URLs.
    for path in ROOT.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if re.match(r'^[a-zA-Z]+:', link) or link.startswith('#'):
                continue
            target = (path.parent / link.split('#')[0].split('?')[0]).resolve()
            if not target.exists():
                raise ValueError(f'Broken local link in {path.relative_to(ROOT)}: {link}')
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path)
    args = parser.parse_args()
    try:
        if args.file:
            data = json.loads(args.file.read_text())
            records = data if isinstance(data, list) else [data]
            for record in records:
                validate_record(record)
            count = len(records)
        else:
            count = check_repo()
        print(f'{count} records passed structural checks. This does not validate product quality or skill effectiveness.')
    except (OSError, ValueError, TypeError) as error:
        parser.exit(1, f'Check failed: {error}\n')


if __name__ == '__main__':
    main()
