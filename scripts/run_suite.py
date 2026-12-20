"""Run normalised OTAPS cases; no network calls in the built-in harness."""
import argparse
import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path
import copy
import yaml

ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / 'assurance-suite'


PROFILES = {'legal':'LA-', 'governance':'GS-', 'cross-service':'XS-'}


def selected_cases(catalogue, profiles):
    prefixes = tuple(PROFILES[p] for p in (profiles or PROFILES))
    return [c for c in catalogue if c['id'].startswith(prefixes)]


def yaml_load(path):
    return yaml.safe_load(path.read_text(encoding='utf-8'))


def import_file(path):
    spec = importlib.util.spec_from_file_location('otaps_adapter', path)
    if spec is None or spec.loader is None:
        raise ValueError(f'Cannot load adapter: {path}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reference_factory(faulty=False):
    model = import_file(SUITE / 'adapters/reference.py')
    return lambda fixture, case: model.Reference(fixture, faulty=faulty)


def json_equal(a, b):
    # JSON's booleans and numbers are distinct; Python == conflates True and 1.
    return json.dumps(a, sort_keys=True, allow_nan=False) == json.dumps(b, sort_keys=True, allow_nan=False)


def run_case(case, fixture, factory):
    result = dict(case_id=case['id'], mode=case['mode'], outcome='not_tested',
                  observations=[], limitations=[])
    if case['mode']=='manual':
        result['limitations'].append('Manual protocol not executed by runner.')
        return result
    positive_failed = False
    mismatch = False
    error = False
    try:
        # Adapter must provision independent state for each case.
        adapter = factory(copy.deepcopy(fixture), {k: copy.deepcopy(case[k]) for k in ("id", "title", "surfaces")})
    except Exception as exc:
        result.update(outcome='inconclusive', limitations=[f'Adapter setup failed: {type(exc).__name__}'])
        return result
    for i, step in enumerate(case['steps'], 1):
        try:
            actual = copy.deepcopy(adapter.perform(step['operation'], copy.deepcopy(step['arguments'])))
            matched = json_equal(actual, step['expected'])
            result['observations'].append(dict(step=i, operation=step['operation'],
                positive_control=step['positive_control'], expected=step['expected'],
                actual=actual, matched=matched))
            if not matched:
                mismatch = True
                positive_failed |= step['positive_control']
                if positive_failed:
                    break
        except Exception as exc:
            error = True
            result['limitations'].append(f'Step {i} could not be observed: {type(exc).__name__}')
            break
    if error or positive_failed:
        result['outcome']='inconclusive'
        if positive_failed:
            result['limitations'].append('Positive control failed; restrictions cannot be inferred.')
    else:
        result['outcome']='contradicted' if mismatch else 'demonstrated'
    return result


def run(factory, target, reference=False, ids=None, profiles=None):
    catalogue = yaml_load(SUITE / 'cases/cases.yaml')['cases']
    fixture = yaml_load(SUITE / 'fixtures/firm.yaml')
    catalogue = selected_cases(catalogue, profiles)
    if ids:
        unknown=set(ids)-{c['id'] for c in catalogue}
        if unknown:
            raise ValueError(f'Unknown case IDs: {sorted(unknown)}')
    return dict(framework_version='0.6.0', fixture_version=fixture['fixture_version'],
                target=target, reference_model=reference,
                generated_at=datetime.now(timezone.utc).isoformat(),
                limitations=['Logical adapter observations only; manual surfaces and deployment assurance not established.'],
                results=[run_case(c, fixture, factory) for c in catalogue if not ids or c['id'] in ids])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--reference',choices=['conforming','faulty'])
    group.add_argument('--adapter',type=Path)
    parser.add_argument('--target',help='Pinned target/version for reviewed local adapter')
    parser.add_argument('--profile', action='append', choices=sorted(PROFILES), help='Repeat to combine profiles')
    parser.add_argument('--case',action='append',help='Run selected case ID(s)')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if args.adapter and not args.target:
        parser.error('--target required with --adapter')
    factory=reference_factory(args.reference=='faulty') if args.reference else import_file(args.adapter).create_adapter
    result=run(factory, 'synthetic-reference-'+args.reference+'@0.6.0' if args.reference else args.target,
               reference=bool(args.reference), ids=args.case, profiles=args.profile)
    rendered=json.dumps(result,indent=2,allow_nan=False)+'\n'
    if args.output:
        args.output.write_text(rendered,encoding='utf-8')
    else:
        print(rendered,end='')
    print('Outcomes: '+', '.join(f'{r["case_id"]}={r["outcome"]}' for r in result['results']), file=__import__('sys').stderr)
    if all(r['outcome']=='not_tested' for r in result['results']):
        return 2
    return 1 if any(r['outcome'] in ('contradicted','inconclusive') for r in result['results']) else 0


if __name__=='__main__':
    raise SystemExit(main())
