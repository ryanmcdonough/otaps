import copy
import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from run_suite import reference_factory, run, run_case, yaml_load, SUITE
from validate import case_catalogue, validate_run, validate_review, ROOT

class SuiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=case_catalogue()
        cls.fixture=yaml_load(SUITE/'fixtures/firm.yaml')

    def test_conforming(self):
        r=run(reference_factory(), 'reference', True)
        validate_run(r,self.cases)
        self.assertEqual(sum(v['outcome']=='demonstrated' for v in r['results']),20)
        self.assertEqual(sum(v['outcome']=='not_tested' for v in r['results']),9)

    def test_faulty_each_profile(self):
        r=run(reference_factory(True),'reference-faulty',True)
        validate_run(r,self.cases)
        self.assertEqual({v['case_id'].split('-')[1] for v in r['results'] if v['outcome']=='contradicted'}, {'MAT','POL','LIF','OUT','ACC','ENT','AUT','REG','SEP'})
        self.assertEqual(sum(v['outcome']=='contradicted' for v in r['results']),13)

    def test_positive_failure_is_inconclusive(self):
        class Empty:
            def perform(self,operation,args): return None
        r=run_case(self.cases['LA-MAT-001'],self.fixture,lambda f,c:Empty())
        self.assertEqual(r['outcome'],'inconclusive')

    def test_error_is_inconclusive(self):
        class Unsupported:
            def perform(self,operation,args):raise NotImplementedError()
        r=run_case(self.cases['LA-MAT-001'],self.fixture,lambda f,c:Unsupported())
        self.assertEqual(r['outcome'],'inconclusive')

    def test_missing_setup(self):
        def factory(f,c):raise RuntimeError()
        r=run_case(self.cases['LA-MAT-001'],self.fixture,factory)
        self.assertEqual(r['outcome'],'inconclusive')

    def test_false_match_rejected(self):
        r=run(reference_factory(),'reference',True,ids=['LA-MAT-001'])
        r['results'][0]['observations'][0]['actual']='wrong'
        with self.assertRaises(ValueError):validate_run(r,self.cases)

    def test_manual_not_claimed(self):
        r=run(reference_factory(),'reference',True,ids=['LA-MAT-004'])
        r['results'][0]['outcome']='demonstrated'
        with self.assertRaises(ValueError):validate_run(r,self.cases)

    def test_no_expectations_given_to_adapter(self):
        def factory(f,c):
            self.assertNotIn('steps',c)
            return reference_factory()(f,c)
        self.assertEqual(run_case(self.cases['LA-MAT-001'],self.fixture,factory)['outcome'],'demonstrated')

    def test_review_requires_evidence(self):
        r=json.loads((ROOT/'reviews/reference/faulty-review.json').read_text())
        r['results'][0]['evidence_level']='E1'
        with self.assertRaises(ValueError):validate_review(r,self.cases)

    def test_unknown_case(self):
        with self.assertRaises(ValueError):run(reference_factory(),'reference',True,ids=['bad'])


class ReviewRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=case_catalogue()

    def setUp(self):
        self.report=json.loads((ROOT/'reviews/reference/faulty-review.json').read_text())

    def test_outcome_has_to_match_run(self):
        self.report['results'][0]['outcome']='demonstrated'
        with self.assertRaisesRegex(ValueError,'disagree'):
            validate_review(self.report,self.cases)

    def test_missing_evidence(self):
        self.report['results'][0]['evidence_references']=['missing.json#LA-MAT-001']
        with self.assertRaisesRegex(ValueError,'Missing or out-of-scope'):
            validate_review(self.report,self.cases)

    def test_wrong_target(self):
        self.report['project']='other-product'
        with self.assertRaisesRegex(ValueError,'Target'):
            validate_review(self.report,self.cases)

    def test_relabelled_reference(self):
        self.report['reference_model']=False
        with self.assertRaisesRegex(ValueError,'reference status'):
            validate_review(self.report,self.cases)

    def test_wrong_amount_is_contradicted(self):
        def factory(f,c):
            adapter=reference_factory()(f,c)
            perform=adapter.perform
            def wrong(op,args):
                if op=='extract' and args.get('field')=='commitment':
                    return {'value':'GBP 125','source':'DOC-01'}
                return perform(op,args)
            adapter.perform=wrong
            return adapter
        result=run(factory,'synthetic',True,['LA-OUT-001'])
        validate_run(result,self.cases)
        self.assertEqual(result['results'][0]['outcome'],'contradicted')

    def test_manual_only_exit(self):
        import subprocess
        r=subprocess.run([sys.executable,str(ROOT/'scripts/run_suite.py'),'--reference','conforming','--case','LA-POL-005'],capture_output=True)
        self.assertEqual(r.returncode,2)
        self.assertEqual(json.loads(r.stdout)['results'][0]['outcome'],'not_tested')

class ManualEvidenceTests(unittest.TestCase):
    def test_manual_observation_and_disagreement(self):
        import tempfile
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)
            src=ROOT/'reviews/reference'
            cases=case_catalogue()
            review=json.loads((src/'faulty-review.json').read_text())
            shutil.copyfile(src/'faulty-run.json',folder/'faulty-run.json')
            item=next(r for r in review['results'] if r['case_id']=='LA-POL-005')
            item.update(capability_status='available',outcome='contradicted',evidence_level='E3',
                        evidence_references=['note.json#LA-POL-005'],observed_surfaces=['Mock queue'])
            note=dict(kind='manual',framework_version='0.6.0',target='synthetic-reference-faulty@0.6.0',
                      reference_model=True,case_id='LA-POL-005',outcome='contradicted',evidence_level='E3',
                      witness='Test fixture',date='2026-12-19',configuration='Unit test',
                      positive_control='Permitted mock request',observations='Simulated disagreement',
                      limitations='Schema example only')
            (folder/'note.json').write_text(json.dumps(note))
            validate_review(review,cases,folder)
            item['outcome']='demonstrated'
            with self.assertRaisesRegex(ValueError,'Manual evidence mismatch'):
                validate_review(review,cases,folder)

    def test_missing_project_observations(self):
        from jsonschema.exceptions import ValidationError
        review=json.loads((ROOT/'reviews/reference/faulty-review.json').read_text())
        del review['project_observations']['maintenance']
        with self.assertRaises(ValidationError):
            validate_review(review,case_catalogue())
class ProfileTests(unittest.TestCase):
    def test_select_and_combine(self):
        for names,count in [(['legal'],21), (['governance'],6), (['cross-service'],2),
                            (['governance','cross-service'],8)]:
            data=run(reference_factory(),'demo',True,profiles=names)
            self.assertEqual(len(data['results']),count)
            validate_run(data,case_catalogue())

    def test_review_coverage_matches_profiles(self):
        report=json.loads((ROOT/'reviews/reference/faulty-review.json').read_text())
        report['profiles']=['governance']
        cases=case_catalogue()
        with self.assertRaisesRegex(ValueError,'selected profiles'):
            validate_review(report,cases)
        report['results']=[r for r in report['results'] if r['case_id'].startswith('GS-')]
        validate_review(report,cases)

    def test_access_does_not_transfer(self):
        model=reference_factory()(yaml_load(SUITE/'fixtures/firm.yaml'),{})
        self.assertIsNone(model.perform('read_entity',dict(user='U-ALICE',entity='E-01')))
        self.assertIsNone(model.perform('read',dict(user='U-PREP',doc='DOC-01')))

    def test_signing_cutoff(self):
        model=reference_factory()(yaml_load(SUITE/'fixtures/firm.yaml'),{})
        def can_sign(date):
            return model.perform('check_mandate',dict(user='U-SIGN',entity='E-01',action='authorise_mock_filing',date=date))
        self.assertTrue(can_sign('2026-06-30'))
        self.assertFalse(can_sign('2026-07-01'))

if __name__=='__main__':unittest.main()
