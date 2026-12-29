import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('review_validation', ROOT / 'scripts/validate.py')
validation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validation)


class ReviewContractTests(unittest.TestCase):
    def setUp(self):
        self.records = json.loads((ROOT / 'examples/claude-connector-action.json').read_text())
        self.record = copy.deepcopy(self.records[0])

    def test_blocking_dependencies_cannot_be_presented_as_ready(self):
        record = copy.deepcopy(self.records[-1])
        record['status'] = 'ready-for-review'
        with self.assertRaisesRegex(ValueError, 'blocking question'):
            validation.validate_record(record)

    def test_reference_to_nonexistent_evidence_is_rejected(self):
        self.record['basis'] = ['UNSUPPLIED-RESEARCH']
        with self.assertRaisesRegex(ValueError, 'unknown evidence'):
            validation.validate_record(self.record)

    def test_duplicate_evidence_identifiers_cannot_hide_conflicting_records(self):
        self.record['evidence'].append(copy.deepcopy(self.record['evidence'][0]))
        with self.assertRaisesRegex(ValueError, 'unique IDs'):
            validation.validate_record(self.record)

    def test_no_evidence_is_allowed_only_when_explicitly_disclosed(self):
        self.record['evidence'] = []
        self.record['basis'] = []
        with self.assertRaisesRegex(ValueError, 'no supporting evidence'):
            validation.validate_record(self.record)
        self.record['limitations'].append('No supporting evidence was supplied; these are hypotheses only.')
        validation.validate_record(self.record)

    def test_report_cannot_claim_shipped_or_validated_status(self):
        for status in ('shipped', 'validated', 'approved', '90%'):
            with self.subTest(status=status):
                self.record['status'] = status
                with self.assertRaisesRegex(ValueError, 'Status'):
                    validation.validate_record(self.record)

    def test_missing_limitations_are_not_accepted(self):
        self.record['limitations'] = []
        with self.assertRaisesRegex(ValueError, 'limits'):
            validation.validate_record(self.record)

    def test_invented_score_fields_are_not_part_of_the_record_contract(self):
        self.record['uxScore'] = 95
        with self.assertRaisesRegex(ValueError, 'unsupported fields'):
            validation.validate_record(self.record)

    def test_boolean_is_not_a_schema_version(self):
        self.record['schemaVersion'] = True
        with self.assertRaisesRegex(ValueError, 'schemaVersion'):
            validation.validate_record(self.record)

    def test_delivery_content_cannot_masquerade_as_another_skill(self):
        self.record['skill'] = 'prepare-design-delivery'
        with self.assertRaisesRegex(ValueError, 'Artifact fields'):
            validation.validate_record(self.record)

    def test_public_source_cannot_embed_credentials_or_use_non_https_scheme(self):
        for source in ('https://user:secret@example.org/doc', 'file:///private/research.md', 'http://example.org/doc'):
            with self.subTest(source=source):
                record = copy.deepcopy(self.record)
                record['evidence'][1]['source'] = source
                with self.assertRaisesRegex(ValueError, 'HTTPS source'):
                    validation.validate_record(record)

    def test_unknown_owner_is_preserved_without_a_fake_assignment(self):
        self.record['openQuestions'][0]['owner'] = 'unassigned'
        validation.validate_record(self.record)
        self.record['openQuestions'][0]['owner'] = ''
        with self.assertRaisesRegex(ValueError, 'unassigned'):
            validation.validate_record(self.record)

    def test_all_worked_examples_and_document_links_are_consistent(self):
        self.assertEqual(validation.check_repo(), 30)


if __name__ == '__main__':
    unittest.main()
