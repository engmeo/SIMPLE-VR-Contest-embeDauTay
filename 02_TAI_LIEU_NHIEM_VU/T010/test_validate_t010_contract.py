import unittest
from validate_t010_contract import validate, validate_link_rows

class T010ContractTests(unittest.TestCase):
    def test_design_files_and_dictionary_references_are_consistent(self):
        self.assertEqual(validate(), [])

    def setUp(self):
        self.dictionary = [
            {"variable_id":"TERRA.SEDIMENT.OUTLET_LOAD","world_id":"TERRA","quantity_kind":"mass","unit":"t"},
            {"variable_id":"AQUA.POLLUTION.SEDIMENT_LOAD","world_id":"AQUA","quantity_kind":"mass_rate","unit":"kg/day"},
        ]

    def row(self, **changes):
        row = {"link_id":"TERRA_AQUA_SEDIMENT","producer_world":"TERRA","consumer_world":"AQUA",
               "producer_variable_id":"TERRA.SEDIMENT.OUTLET_LOAD","consumer_variable_id":"",
               "status":"PROPOSED","blocking_issue":"No mission approval or compatible AQUA receiver."}
        row.update(changes)
        return row

    def test_proposed_link_can_remain_blocked_without_consumer(self):
        self.assertEqual(validate_link_rows([self.row()], self.dictionary), [])

    def test_approved_link_requires_existing_consumer(self):
        errors = validate_link_rows([self.row(status="APPROVED", blocking_issue="")], self.dictionary)
        self.assertTrue(any("requires an existing T009 consumer" in e for e in errors))

    def test_consumer_world_must_match_dictionary(self):
        errors = validate_link_rows([self.row(consumer_variable_id="TERRA.SEDIMENT.OUTLET_LOAD")], self.dictionary)
        self.assertTrue(any("consumer variable world does not match" in e for e in errors))

    def test_active_link_rejects_quantity_kind_and_unit_mismatch(self):
        row = self.row(consumer_variable_id="AQUA.POLLUTION.SEDIMENT_LOAD", status="APPROVED", blocking_issue="")
        errors = validate_link_rows([row], self.dictionary)
        self.assertTrue(any("quantity_kind mismatch" in e for e in errors))
        self.assertTrue(any("unit mismatch" in e for e in errors))

if __name__ == "__main__":
    unittest.main()
