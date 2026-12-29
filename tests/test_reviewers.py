import copy
import json
import unittest
from pathlib import Path
from test_validation import validation

ROOT = Path(__file__).resolve().parent.parent


class EvidenceScopedReviewerTests(unittest.TestCase):
    def setUp(self):
        self.synthetic = json.loads((ROOT / 'examples/fictional-sort-inputs.json').read_text())[1]
        self.code = json.loads((ROOT / 'examples/card-sort-code-review.json').read_text())[1]

    def test_synthetic_description_cannot_establish_observed_support(self):
        r = copy.deepcopy(self.synthetic)
        r['reviewChecks'][0]['status'] = 'observed-working'
        with self.assertRaisesRegex(ValueError, 'observation evidence'):
            validation.validate_record(r)

    def test_documentation_cannot_establish_a_product_defect(self):
        r = copy.deepcopy(self.synthetic)
        r['evidence'][0] = {'id': 'BRIEF', 'type': 'public-documentation', 'summary': 'Method guidance only', 'source': 'https://example.org/guidance'}
        r['reviewChecks'][0]['status'] = 'observed-issue'
        with self.assertRaisesRegex(ValueError, 'observation evidence'):
            validation.validate_record(r)

    def test_screenshot_cannot_verify_reduced_motion_preference(self):
        r = copy.deepcopy(self.code)
        for evidence in r['evidence']:
            evidence['mode'] = 'screenshot'
        with self.assertRaisesRegex(ValueError, 'supported mode'):
            validation.validate_record(r)

    def test_declared_code_observation_is_accepted_without_claiming_a_live_test(self):
        # Contract validation only; it cannot establish the truth of arbitrary observation text.
        validation.validate_record(self.code)
        self.assertIn('code-scoped', self.code['reviewChecks'][0]['rationale'].lower())

    def test_unknown_or_wrong_skill_check_ids_are_rejected(self):
        for ident in ['INC-03', 'MIC-99']:
            with self.subTest(ident=ident):
                r = copy.deepcopy(self.synthetic)
                r['reviewChecks'][0]['id'] = ident
                with self.assertRaisesRegex(ValueError, 'wrong-skill'):
                    validation.validate_record(r)

    def test_check_cannot_use_a_missing_evidence_reference(self):
        r = copy.deepcopy(self.synthetic)
        r['reviewChecks'][0]['evidence'] = ['MADE-UP-TEST']
        with self.assertRaisesRegex(ValueError, 'missing evidence'):
            validation.validate_record(r)

    def test_duplicate_checks_cannot_inflate_coverage(self):
        r = copy.deepcopy(self.synthetic)
        r['reviewChecks'].append(copy.deepcopy(r['reviewChecks'][0]))
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            validation.validate_record(r)

    def test_untested_or_inapplicable_needs_an_explanation(self):
        for status in ['not-tested', 'not-applicable']:
            with self.subTest(status=status):
                r = copy.deepcopy(self.synthetic)
                r['reviewChecks'][0]['status'] = status
                r['reviewChecks'][0]['rationale'] = ''
                with self.assertRaisesRegex(ValueError, 'rationale'):
                    validation.validate_record(r)

    def test_unqualified_pass_is_not_a_review_check_status(self):
        r = copy.deepcopy(self.synthetic)
        r['reviewChecks'][0]['status'] = 'passed'
        with self.assertRaisesRegex(ValueError, 'general pass'):
            validation.validate_record(r)

    def test_standalone_check_registries_match_and_cite_known_source_types(self):
        sources = json.loads((ROOT / 'principles/sources.json').read_text())
        checks = json.loads((ROOT / 'principles/checks.json').read_text())
        source_ids = {s['id'] for s in sources}
        self.assertEqual(len(source_ids), len(sources))
        self.assertEqual(len({c['id'] for c in checks}), len(checks))
        kinds = {'methodology', 'educational-guidance', 'platform-guidance', 'normative-standard', 'informative-explanation', 'heuristic-guidance', 'evaluation-method'}
        for source in sources:
            self.assertIn(source['kind'], kinds)
            self.assertTrue(source['url'].startswith('https://'))
            self.assertTrue(source['access'])
        for skill in validation.REVIEW_SKILLS:
            copy_checks = json.loads((ROOT / 'skills' / skill / 'references/checks.json').read_text())
            self.assertEqual(copy_checks, [c for c in checks if c['skill'] == skill])
            local_source_ids = {s['id'] for s in json.loads((ROOT / 'skills' / skill / 'references/sources.json').read_text())}
            for check in copy_checks:
                self.assertTrue(set(check['sources']) <= source_ids & local_source_ids)


if __name__ == '__main__':
    unittest.main()
