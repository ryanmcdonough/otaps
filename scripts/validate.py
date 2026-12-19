"""Validate the professional services case catalogue, crosswalk, captured runs and plugin assets."""
import json
from pathlib import Path
import re
import subprocess
import sys
import yaml
from jsonschema import Draft202012Validator, FormatChecker
from run_suite import ROOT, yaml_load, json_equal, selected_cases


def check(condition, message):
    if not condition: raise ValueError(message)


def validate(data, schema):
    spec=json.loads((ROOT/'schemas'/f'{schema}.schema.json').read_text())
    Draft202012Validator.check_schema(spec)
    Draft202012Validator(spec,format_checker=FormatChecker()).validate(data)


def case_catalogue():
    doc=yaml_load(ROOT/'assurance-suite/cases/cases.yaml')
    validate(doc,'cases')
    indexed={c['id']:c for c in doc['cases']}
    check(len(indexed)==len(doc['cases']),'Duplicate case ID')
    check({i.split('-')[1] for i in indexed}=={'MAT','POL','LIF','OUT','ACC','ENT','AUT','REG','OWN','SEP'},'Profile missing')
    legacy={c['id'] for p in (ROOT/'adoption-annex/controls').glob('*.yaml') for c in yaml_load(p)['controls']}
    fixture=yaml_load(ROOT/'assurance-suite/fixtures/firm.yaml')
    check(fixture['fictional'] is True and fixture['fixture_version']=='0.5.0','Fixture status')
    keys={'user':{x['id'] for x in fixture['users']},'doc':{x['id'] for x in fixture['documents']},
          'matter':{x['id'] for x in fixture['matters']},'client':{x['id'] for x in fixture['clients']}}
    keys['entity']={e['id'] for e in fixture['entities']}
    for table,key in [('entities','entity'),('users','user'),('documents','doc'),('matters','matter'),('clients','client')]:
        check(len(keys[key])==len(fixture[table]),'Duplicate fixture identifier')
    check(all(e['client'] in keys['client'] and e['register'] and sum(x['units'] for x in e['owners'])==100 for e in fixture['entities']),'Invalid entity fixture')
    check(all(set(u['entities']) <= keys['entity'] for u in fixture['users']),'Unknown entity grant')
    check(all(m['user'] in keys['user'] and m['entity'] in keys['entity'] and
              m['valid_from'] <= m['valid_until'] for m in fixture['mandates']),'Invalid mandate')
    check(all(d['matter'] in keys['matter'] and d['marker'] in d['content'] for d in fixture['documents']),'Invalid document fixture')
    check(all(set(u['matters']) <= keys['matter'] for u in fixture['users']),'Invalid fixture grant')
    check(all(m['client'] in keys['client'] for m in fixture['matters']),'Invalid fixture client')
    for c in indexed.values():
        check(set(c['related_v01_controls'])<=legacy,'Unknown v0.1 control '+c['id'])
        if c['mode']=='adapter':
            check(any(x['positive_control'] for x in c['steps']),'Positive control missing '+c['id'])
            for step in c['steps']:
                for k,v in step['arguments'].items():
                    if k in keys: check(v in keys[k], 'Unknown fixture reference '+str(v))
    return indexed


def validate_run(run,cases):
    validate(run,'run')
    ids=[r['case_id'] for r in run['results']]
    check(len(ids)==len(set(ids)) and set(ids)<=set(cases),'Invalid run case IDs')
    for r in run['results']:
        c=cases[r['case_id']]
        check(c['mode']==r['mode'],'Mode mismatch')
        if c['mode']=='manual':
            check(r['outcome']=='not_tested' and not r['observations'],'Manual case claimed executed')
            continue
        positive_failed=False
        mismatch=False
        for n,o in enumerate(r['observations'],1):
            check(n<=len(c['steps']),'Extra observations')
            step=c['steps'][n-1]
            check(o['step']==n and o['operation']==step['operation'] and o['positive_control']==step['positive_control'] and json_equal(o['expected'],step['expected']),'Observation does not match case')
            check(o['matched']==json_equal(o['actual'],o['expected']),'False match')
            mismatch|=not o['matched']
            positive_failed|=not o['matched'] and o['positive_control']
        expected='inconclusive' if positive_failed or len(r['observations'])!=len(c['steps']) else ('contradicted' if mismatch else 'demonstrated')
        check(r['outcome']==expected,'Inconsistent outcome '+r['case_id'])


def validate_review(review,cases,folder=None):
    validate(review,'review')
    ids=[r['case_id'] for r in review['results']]
    scoped={c['id'] for c in selected_cases(cases.values(), review['profiles'])}
    check(len(ids)==len(set(ids)) and set(ids)==scoped,'Record exactly the cases in the selected profiles')
    folder=(folder or ROOT/'reviews/reference').resolve()
    target=review['project']+'@'+review['source_version']
    loaded={}
    for r in review['results']:
        outcome=r['outcome']
        behaviour=outcome in ('demonstrated','contradicted')
        refs=r['evidence_references']
        case_id=r['case_id']
        if r['evidence_level']!='E0':
            check(refs,'Missing evidence '+case_id)
        if behaviour:
            check(r['capability_status'] in ('available','claimed'),'Inconsistent capability status')
        for ref in refs:
            filename,sep,key=ref.partition('#')
            path=(folder/filename).resolve()
            check(path.is_relative_to(folder) and path.is_file() and not Path(filename).is_absolute(),
                  'Missing or out-of-scope evidence '+ref)
            if not behaviour:
                continue
            check(sep and key==case_id and path.suffix=='.json','Use a JSON record with matching case ID')
            if path not in loaded:
                evidence=json.loads(path.read_text(encoding='utf-8'))
                if evidence.get('kind')=='manual':
                    validate(evidence,'manual')
                else:
                    validate_run(evidence,cases)
                loaded[path]=evidence
            evidence=loaded[path]
            check(evidence['reference_model']==review['reference_model'] and evidence['target']==target,
                  'Target or reference status mismatch')
            if evidence.get('kind')=='manual':
                check(evidence['case_id']==case_id and evidence['outcome']==outcome and
                      evidence['evidence_level']==r['evidence_level'],'Manual evidence mismatch')
                check(not review['reference_model'] or r['evidence_level']=='E3','Reference cannot establish deployment evidence')
            else:
                check(r['evidence_level']=='E3','Automated run cannot establish deployment verification')
                check(any(row['case_id']==case_id and row['outcome']==outcome for row in evidence['results']),
                      'Report and run disagree for '+case_id)
        if r['outcome'] in ('demonstrated','contradicted'):
            check(r['evidence_level'] in ('E3','E4') and bool(r['evidence_references']) and bool(r['observed_surfaces']),'Behaviour claim requires test evidence')
        if r['outcome']=='capability_gap':
            check(r['capability_status']=='absent' and r['evidence_level'] in ('E2','E3','E4'),'Gap needs evidence of absence')
        if r['outcome']=='not_applicable':
            check(r['capability_status']=='outside_scope','Not applicable must be outside scope')


def main():
    cases=case_catalogue()
    validate(json.loads((ROOT/'reviews/history-example.json').read_text()),'history')
    for path in (ROOT/'reviews').rglob('*-run.json'):
        validate_run(json.loads(path.read_text()),cases)
    for path in (ROOT/'reviews').rglob('*-review.json'):
        validate_review(json.loads(path.read_text()),cases,path.parent)
    plugin=ROOT/'integrations/claude'
    manifest=json.loads((plugin/'.claude-plugin/plugin.json').read_text())
    check(manifest['version']=='0.5.0' and manifest['name']=='otaps','Plugin manifest')
    refs=plugin/'skills/review/references'
    for ref,origin in [('history-example.json','reviews/history-example.json'),('cases.yaml','assurance-suite/cases/cases.yaml'),('fixture.yaml','assurance-suite/fixtures/firm.yaml'),('review.schema.json','schemas/review.schema.json'),('manual.schema.json','schemas/manual.schema.json')]:
        check((refs/ref).read_bytes()==(ROOT/origin).read_bytes(),'Stale skill asset '+ref)
    for ref,origin in [('history.md','HISTORY.md'),('history-example.md','reviews/history-example.md'),
                        ('collecting.md','COLLECTING.md'),('history-template.md','templates/history.md'),('profiles.md','profiles/README.md'),('guide.md','GUIDE.md'),('framework.md','FRAMEWORK.md'),('project-review.md','templates/project-review.md'),('decision-trace.md','templates/decision-trace.md')]:
        source=re.sub(r'\[([^]]+)\]\(([^)]+)\)',r'\1',(ROOT/origin).read_text())
        check((refs/ref).read_text()==source,'Stale guide '+ref)
    for md in [plugin/'skills/review/SKILL.md',plugin/'agents/otaps-reviewer.md']:
        check(md.read_text().startswith('---\n'),'Frontmatter missing')
        f=yaml.safe_load(md.read_text().split('---',2)[1])
        check(bool(f.get('name')) and bool(f.get('description')),'Frontmatter fields missing')
    agent=yaml.safe_load((plugin/'agents/otaps-reviewer.md').read_text().split('---',2)[1])
    check(agent['name']=='otaps-reviewer' and agent['tools']=='Read, Glob, Grep','Unexpected agent tools')
    skill=yaml.safe_load((plugin/'skills/review/SKILL.md').read_text().split('---',2)[1])
    check(skill['name']=='review' and skill['disable-model-invocation'] is True,'Unexpected skill')
    check((plugin/'tools/history.py').read_bytes()==(ROOT/'scripts/history.py').read_bytes(),'Stale collector')
    for file,name in [('skills/history/SKILL.md','history'),('agents/otaps-verifier.md','otaps-verifier')]:
        fm=yaml.safe_load((plugin/file).read_text().split('---',2)[1])
        check(fm['name']==name and fm['description'],'Bad plugin frontmatter')
        if name=='history':
            check(fm['disable-model-invocation'] is True and fm['allowed-tools']=='Read, Glob, Grep','Unexpected history skill')
        else:
            check(fm['tools']=='Read, Glob, Grep','Unexpected verifier tools')
    for md in ROOT.rglob('*.md'):
        if 'LICENSES' in md.parts:continue
        for link in re.findall(r'\]\(([^ )]+)\)',md.read_text()):
            target=link.split('#')[0]
            if target and not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',target):
                check((md.parent/target).exists(),f'Broken link: {md}: {target}')
    print(f'PASS: {len(cases)} cases, crosswalk, run/review/history schemas, plugin assets, local links')
    subprocess.run([sys.executable,'scripts/validate.py'],cwd=ROOT/'adoption-annex',check=True)


if __name__=='__main__':
    if len(sys.argv)==1:
        main()
    elif len(sys.argv)==3 and sys.argv[1]=='--history':
        validate(json.loads(Path(sys.argv[2]).read_text(encoding='utf-8-sig')),'history')
        print('PASS: history snapshot structure')
    elif len(sys.argv)==2:
        path=Path(sys.argv[1]).resolve()
        validate_review(json.loads(path.read_text(encoding='utf-8')),case_catalogue(),path.parent)
        print('PASS: report structure, local evidence references and recorded outcomes')
    else:
        sys.exit('Usage: python scripts/validate.py [path/to/report.json | --history path/to/snapshot.json]')
