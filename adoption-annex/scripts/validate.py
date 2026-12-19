"""Offline structural and consistency validation; never executes target software."""
from pathlib import Path
import json
import re
import sys
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = dict(functional='FUN', engineering='ENG', security='SEC',
               licensing='LIC', sustainability='SUS', legal='LEG',
               operations='OPS', **{'ai-assurance': 'AI'})


class UniqueLoader(yaml.SafeLoader):
    """Reject duplicate mapping keys instead of silently overwriting them."""


def mapping(loader, node, deep=False):
    loader.flatten_mapping(node)
    pairs = loader.construct_pairs(node, deep=deep)
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate YAML key: {key}')
        result[key] = value
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)


def load(path):
    return yaml.load(path.read_text(encoding='utf-8'), Loader=UniqueLoader)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_schema(data, name, root=ROOT):
    schema = json.loads((root / 'schemas' / f'{name}.schema.json').read_text())
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(data), key=lambda x: str(list(x.path)))
    require(not errors, f'{name}: ' + '; '.join(
        f'{list(e.path)}: {e.message}' for e in errors))


def unique(items, key='id'):
    indexed = {}
    for item in items:
        require(item[key] not in indexed, f'Duplicate {key}: {item[key]}')
        indexed[item[key]] = item
    return indexed


def catalogue(root=ROOT):
    controls = []
    actual = {f.stem for f in (root / 'controls').glob('*.yaml')}
    require(actual == set(DOMAINS), 'Catalogue domains mismatch')
    for domain, prefix in DOMAINS.items():
        data = load(root / 'controls' / f'{domain}.yaml')
        validate_schema(data, 'catalogue', root)
        require(data['domain'] == domain, f'Domain mismatch: {domain}')
        for control in data['controls']:
            validate_schema(control, 'control', root)
            require(control['id'].startswith(prefix+'-'), f'Wrong prefix: {control["id"]}')
            require(set(control['blocking_usage']) <= set(control['applicable_usage']),
                    f'Blocking class outside default applicability: {control["id"]}')
            controls.append(control)
    return unique(controls)


def validate_fixture(data, root=ROOT):
    validate_schema(data, 'fixture', root)
    clients, matters, users, docs = (unique(data[k]) for k in
                                      ('clients', 'matters', 'users', 'documents'))
    require(all(m['client'] in clients for m in matters.values()), 'Unknown client')
    require(all(set(u['matters']) <= set(matters) for u in users.values()), 'Unknown matter grant')
    require(all(d['matter'] in matters for d in docs.values()), 'Unknown document matter')
    markers = {d['marker'] for d in docs.values()}
    require(len(markers) == len(docs), 'Duplicate document markers')
    for doc in docs.values():
        require(doc['marker'] in doc['content'], f'Missing marker in {doc["id"]}')
        require(not any(m in doc['content'] for m in markers - {doc['marker']}),
                f'Foreign marker in {doc["id"]}')


def validate_assessment(data, controls, root=ROOT, assessment_dir=None):
    validate_schema(data, 'assessment', root)
    context = data['context']
    usage = set(context['usage'])
    evidence = unique(data['evidence'])
    findings = unique(data['findings'])
    results = unique(data['results'], 'control_id')
    require(set(results) == set(controls), 'Each catalogue control must have exactly one result')
    for evidence_id, ev in evidence.items():
        require(ev['date'] <= context['assessment_date'], f'Future evidence: {evidence_id}')
        if assessment_dir is not None and ev['location'].startswith('./'):
            target = (assessment_dir / ev['location']).resolve()
            require(target.is_relative_to(assessment_dir.resolve()) and target.is_file(),
                    f'Missing or out-of-scope evidence artefact: {ev["location"]}')
    blockers = set()
    for control_id, result in results.items():
        control = controls[control_id]
        require(set(result['evidence_ids']) <= set(evidence), f'Unknown evidence: {control_id}')
        require(set(result['finding_ids']) <= set(findings), f'Unknown finding: {control_id}')
        require(all(control_id in findings[f]['controls'] for f in result['finding_ids']),
                f'Inconsistent finding linkage: {control_id}')
        outcome = result['outcome']
        if outcome == 'satisfied':
            levels = [int(evidence[e]['level'][1]) for e in result['evidence_ids']]
            require(max(levels, default=0) >= int(control['minimum_evidence'][1]),
                    f'Insufficient evidence for satisfied control: {control_id}')
        if outcome in {'partially_satisfied', 'not_satisfied'}:
            require(result['evidence_ids'] and result['finding_ids'],
                    f'Failed/partial control needs evidence and finding: {control_id}')
        if outcome not in {'satisfied', 'not_applicable'} and usage.intersection(control['blocking_usage']):
            blockers.add(control_id)
    critical = set()
    for finding_id, finding in findings.items():
        validate_schema(finding, 'finding', root)
        require(set(finding['controls']) <= set(controls), f'Unknown finding control: {finding_id}')
        require(set(finding['evidence_ids']) <= set(evidence), f'Unknown finding evidence: {finding_id}')
        require(all(finding_id in results[c]['finding_ids'] for c in finding['controls']),
                f'Finding not linked from control: {finding_id}')
        require(finding['affected_version'] == context['source_version'], f'Version mismatch: {finding_id}')
        if finding['severity'] == 'critical' and finding['status'] != 'resolved' and usage.intersection(finding['affected_usage']):
            critical.add(finding_id)
    decision = data['decision']
    require(blockers <= set(decision['blockers']) <= set(controls),
            'Decision omitted mandatory blockers or referenced unknown controls')
    require(critical == set(decision['critical_findings']), 'Critical finding list mismatch')
    require(decision['reassessment_date'] >= context['assessment_date'], 'Reassessment precedes assessment')
    if decision['outcome'] in {'suitable', 'conditionally_suitable'}:
        require(not decision['blockers'] and not critical, 'Positive decision with unresolved blockers')
        require(not any(r['outcome']=='not_verified' and usage.intersection(controls[c]['applicable_usage'])
                        for c,r in results.items()), 'Positive decision with applicable unverified controls; review scope')
    if decision['outcome'] == 'conditionally_suitable':
        require(decision['conditions'], 'Conditional decision needs explicit conditions')


def markdown_links(root):
    for path in root.rglob('*.md'):
        if 'LICENSES' in path.parts:
            continue
        for match in re.finditer(r'\]\(([^ )]+)\)', path.read_text()):
            target = match.group(1).split('#',1)[0]
            if target and not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target):
                require((path.parent / target).exists(), f'Broken local link: {path.name}: {target}')


def main(root=ROOT):
    for file in (root / 'schemas').glob('*.json'):
        Draft202012Validator.check_schema(json.loads(file.read_text()))
    controls = catalogue(root)
    validate_fixture(load(root / 'test-scenarios' / 'fixture.yaml'), root)
    scenarios = load(root / 'test-scenarios' / 'scenarios.yaml')
    validate_schema(scenarios, 'scenarios', root)
    for scenario in unique(scenarios['scenarios']).values():
        require(set(scenario['controls']) <= set(controls), f'Unknown scenario control: {scenario["id"]}')
    assessments = sorted((root / 'assessments').glob('*/assessment.yaml'))
    require(assessments, 'Missing illustrative assessment')
    for path in assessments:
        validate_assessment(load(path), controls, root, path.parent)
    markdown_links(root)
    print(f'PASS: {len(controls)} controls across {len(DOMAINS)} domains, '
          f'{len(scenarios["scenarios"])} scenarios, {len(assessments)} assessment(s), '
          'schemas, fixture, cross-references, decision rules and local Markdown links.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, yaml.YAMLError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        sys.exit(1)
