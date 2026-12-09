from __future__ import annotations

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TASK_DIR = ROOT / "02_TAI_LIEU_NHIEM_VU" / "T007"
VALIDATOR = TASK_DIR / "scripts" / "validate_t007_registers.py"

# Keep the test independent of third-party packages.
sys.path.insert(0, str(VALIDATOR.parent))
import validate_t007_registers as schema  # noqa: E402


class T007ValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.work = Path(self.temp.name)
        self.data = self.work / "data.csv"
        self.assumptions = self.work / "assumptions.csv"
        self.write_rows(self.data, schema.DATA_HEADERS, [])
        self.write_rows(self.assumptions, schema.ASSUMPTION_HEADERS, [])

    def tearDown(self) -> None:
        self.temp.cleanup()

    @staticmethod
    def write_rows(path: Path, headers: list[str], rows: list[dict[str, str]]) -> None:
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)

    def run_validator(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(VALIDATOR), "--data", str(self.data),
             "--assumptions", str(self.assumptions)],
            check=False, capture_output=True, text=True,
        )

    def observed_record(self, **overrides: str) -> dict[str, str]:
        row = {field: "" for field in schema.DATA_HEADERS}
        row.update({
            "data_id": "DATA-AQUA-0001",
            "title": "Test water observation",
            "description": "Synthetic fixture for validator tests only",
            "evidence_class": "OBSERVED",
            "variable_name": "water_level",
            "publisher_or_author": "Synthetic fixture",
            "source_url_or_doi": "https://example.invalid/source",
            "collection_method": "Synthetic fixture method",
            "license": "PENDING_REVIEW",
            "processing_steps": "NONE",
            "missing_data_policy": "NOT_REPORTED",
            "uncertainty_status": "NOT_REPORTED",
            "uncertainty_description": "Not reported in synthetic fixture",
            "file_version": "fixture-1",
            "used_by": "TEST_ONLY",
            "owner": "test",
            "record_status": "DRAFT",
            "quality_assessment_status": "NOT_ASSESSED",
            "representativeness_assessment": "NOT_ASSESSED — synthetic test only",
            "uncertainty_components": "NOT_REPORTED",
            "uncertainty_method": "Not reported in synthetic fixture",
            "legal_review_status": "PENDING_REVIEW",
        })
        row.update(overrides)
        return row

    def test_empty_templates_are_valid_with_warnings(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("chưa có bản ghi", result.stdout)

    def test_draft_observed_record_is_valid(self) -> None:
        self.write_rows(self.data, schema.DATA_HEADERS, [self.observed_record()])
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_duplicate_data_id_fails(self) -> None:
        row = self.observed_record()
        self.write_rows(self.data, schema.DATA_HEADERS, [row, row.copy()])
        result = self.run_validator()
        self.assertEqual(result.returncode, 1)
        self.assertIn("ID trùng", result.stdout)

    def test_approved_record_cannot_have_pending_legal_review(self) -> None:
        row = self.observed_record(
            record_status="APPROVED",
            quality_assessment_status="ASSESSED",
            quality_assessment_method="Synthetic test only",
            representativeness_assessment="Reviewed for synthetic fixture only",
            uncertainty_status="NOT_REPORTED",
            uncertainty_components="NOT_REPORTED",
            uncertainty_method="Source does not report it",
            legal_review_status="PENDING_REVIEW",
            reviewer="Synthetic reviewer",
            review_evidence_url="https://example.invalid/review",
        )
        self.write_rows(self.data, schema.DATA_HEADERS, [row])
        result = self.run_validator()
        self.assertEqual(result.returncode, 1)
        self.assertIn("legal review", result.stdout)

    def test_approved_record_requires_review_and_license_evidence(self) -> None:
        row = self.observed_record(
            record_status="APPROVED",
            quality_assessment_status="ASSESSED",
            quality_assessment_method="Synthetic test only",
            representativeness_assessment="Reviewed for synthetic fixture only",
            uncertainty_status="NOT_REPORTED",
            uncertainty_components="NOT_REPORTED",
            uncertainty_method="Source does not report it",
            legal_review_status="REVIEWED_COMPATIBLE",
            license_evidence_url="https://example.invalid/license",
            reviewer="Synthetic reviewer",
            review_evidence_url="https://example.invalid/review",
        )
        self.write_rows(self.data, schema.DATA_HEADERS, [row])
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
