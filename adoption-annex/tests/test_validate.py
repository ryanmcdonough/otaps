"""Regression tests for structural and decision safeguards."""
import copy
import unittest
from scripts.validate import ROOT, catalogue, load, validate_schema, validate_assessment, validate_fixture, main


class ValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.controls = catalogue()
        cls.example = load(ROOT / 'assessments/example/assessment.yaml')

    def test_repository(self):
        main()

    def test_unknown_property(self):
        data = copy.deepcopy(next(iter(self.controls.values())))
        data['unexpected'] = True
        with self.assertRaises(ValueError):
            validate_schema(data, 'control')

    def test_duplicate_result(self):
        data = copy.deepcopy(self.example)
        data['results'].append(data['results'][0])
        with self.assertRaisesRegex(ValueError, 'Duplicate control_id'):
            validate_assessment(data, self.controls)

    def test_missing_result(self):
        data = copy.deepcopy(self.example)
        data['results'].pop()
        with self.assertRaisesRegex(ValueError, 'exactly one'):
            validate_assessment(data, self.controls)

    def test_unverified_cannot_pass(self):
        data = copy.deepcopy(self.example)
        item = next(r for r in data['results'] if r['outcome']=='not_verified')
        item['outcome'] = 'satisfied'
        with self.assertRaisesRegex(ValueError, 'Insufficient evidence'):
            validate_assessment(data, self.controls)

    def test_missing_blocker(self):
        data = copy.deepcopy(self.example)
        data['decision']['blockers'].pop()
        with self.assertRaisesRegex(ValueError, 'omitted mandatory'):
            validate_assessment(data, self.controls)

    def test_missing_critical(self):
        data = copy.deepcopy(self.example)
        data['decision']['critical_findings'] = []
        with self.assertRaisesRegex(ValueError, 'Critical finding list'):
            validate_assessment(data, self.controls)

    def test_positive_decision_with_blockers(self):
        data = copy.deepcopy(self.example)
        data['decision']['outcome'] = 'suitable'
        with self.assertRaisesRegex(ValueError, 'Positive decision with unresolved blockers'):
            validate_assessment(data, self.controls)

    def test_unknown_evidence(self):
        data = copy.deepcopy(self.example)
        data['results'][0]['evidence_ids'] = ['EVID-999']
        with self.assertRaisesRegex(ValueError, 'Unknown evidence'):
            validate_assessment(data, self.controls)

    def test_fixture_reference(self):
        data = load(ROOT / 'test-scenarios/fixture.yaml')
        data['documents'][0]['matter'] = 'M-unknown'
        with self.assertRaisesRegex(ValueError, 'Unknown document matter'):
            validate_fixture(data)

    def test_invalid_date(self):
        data = copy.deepcopy(self.example)
        data['context']['assessment_date'] = '2026-02-31'
        with self.assertRaises(ValueError):
            validate_schema(data, 'assessment')


if __name__ == '__main__':
    unittest.main()
