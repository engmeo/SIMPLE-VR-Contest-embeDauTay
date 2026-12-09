import csv
import tempfile
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_dataset_candidates import REQUIRED_COLUMNS, validate


class DatasetCandidateCatalogTests(unittest.TestCase):
    def write_csv(self, rows):
        temp = tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", delete=False, suffix=".csv")
        self.addCleanup(Path(temp.name).unlink, missing_ok=True)
        writer = csv.DictWriter(temp, fieldnames=sorted(REQUIRED_COLUMNS))
        writer.writeheader()
        writer.writerows(rows)
        temp.close()
        return Path(temp.name)

    def valid_row(self):
        return {
            "candidate_id": "AQUA-TEST-01",
            "world": "AQUA",
            "dataset_name": "Example",
            "provider": "Example Provider",
            "domain": "Hydrology",
            "variables_or_content": "discharge",
            "spatial_coverage": "Example basin",
            "temporal_coverage": "Unknown until selected",
            "spatial_resolution": "Station",
            "temporal_resolution": "Daily",
            "evidence_class_if_admitted": "OBSERVED",
            "status": "CANDIDATE",
            "primary_url": "https://example.org/dataset",
            "license_review_status": "PENDING_REVIEW",
            "limitations": "Must be reviewed",
            "visualization_use": "Map",
            "simulation_use": "After validation",
        }

    def test_valid_candidate_passes(self):
        path = self.write_csv([self.valid_row()])
        self.assertEqual(validate(path), [])

    def test_duplicate_id_fails(self):
        row1 = self.valid_row()
        row2 = self.valid_row()
        row2["world"] = "GAIA"
        errors = validate(self.write_csv([row1, row2]))
        self.assertTrue(any("duplicate candidate_id" in error for error in errors))

    def test_invalid_world_fails(self):
        row = self.valid_row()
        row["world"] = "UNKNOWN"
        errors = validate(self.write_csv([row]))
        self.assertTrue(any("invalid world" in error for error in errors))

    def test_candidate_cannot_be_approved(self):
        row = self.valid_row()
        row["status"] = "APPROVED_FOR_SPECIFIED_USE"
        errors = validate(self.write_csv([row]))
        self.assertTrue(any("must not self-approve" in error for error in errors))

    def test_license_must_remain_pending(self):
        row = self.valid_row()
        row["license_review_status"] = "REVIEWED_COMPATIBLE"
        errors = validate(self.write_csv([row]))
        self.assertTrue(any("must remain PENDING_REVIEW" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
