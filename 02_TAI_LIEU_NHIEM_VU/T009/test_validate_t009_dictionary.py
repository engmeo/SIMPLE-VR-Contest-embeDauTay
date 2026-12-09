import csv
import tempfile
import unittest
from pathlib import Path

from validate_t009_dictionary import validate

HEADERS = [
    "variable_id","variable_name","world_id","semantic_role","definition",
    "data_type","unit","quantity_kind","allowed_min","allowed_max",
    "temporal_support","update_frequency","spatial_support","reference_requirements",
    "evidence_class","source_data_ids","uncertainty_status","missing_policy",
    "validation_rule","status","owner_role","reviewer_role","notes",
]

def record(**overrides):
    row = {key: "defined" for key in HEADERS}
    row.update({
        "variable_id": "AQUA.WATER.DISCHARGE",
        "variable_name": "aqua_discharge",
        "world_id": "AQUA",
        "semantic_role": "INPUT|STATE|OUTPUT",
        "data_type": "number",
        "status": "PROPOSED",
        "uncertainty_status": "NOT_ASSESSED",
        "allowed_min": "",
        "allowed_max": "",
        "source_data_ids": "",
    })
    row.update(overrides)
    return row

class T009DictionaryValidationTests(unittest.TestCase):
    def write_csv(self, rows):
        tmp = tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", suffix=".csv", delete=False)
        with tmp:
            writer = csv.DictWriter(tmp, fieldnames=HEADERS)
            writer.writeheader()
            writer.writerows(rows)
        self.addCleanup(Path(tmp.name).unlink, missing_ok=True)
        return Path(tmp.name)

    def test_valid_record_passes(self):
        self.assertEqual(validate(self.write_csv([record()])), [])

    def test_duplicate_ids_are_rejected(self):
        errors = validate(self.write_csv([record(), record(variable_name="aqua_discharge_2")]))
        self.assertTrue(any("duplicate variable_id" in item for item in errors))

    def test_invalid_role_is_rejected(self):
        errors = validate(self.write_csv([record(semantic_role="SOURCE")]))
        self.assertTrue(any("semantic_role" in item for item in errors))

    def test_min_greater_than_max_is_rejected(self):
        errors = validate(self.write_csv([record(allowed_min="10", allowed_max="2")]))
        self.assertTrue(any("allowed_min exceeds" in item for item in errors))

    def test_missing_definition_is_rejected(self):
        errors = validate(self.write_csv([record(definition="")]))
        self.assertTrue(any("definition must not be empty" in item for item in errors))

if __name__ == "__main__":
    unittest.main()
