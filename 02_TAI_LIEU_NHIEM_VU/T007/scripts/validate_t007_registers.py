#!/usr/bin/env python3
"""Validate the structure of T007 data and assumption register CSV files.

This checks formatting and a small set of completeness rules. It does NOT
verify that a source exists, a licence is legally compatible, measurements
are accurate, or scientific claims are valid.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Iterable

DATA_HEADERS = [
    "data_id", "title", "description", "evidence_class", "variable_id",
    "variable_name", "unit", "publisher_or_author", "data_year",
    "publication_year", "source_url_or_doi", "accessed_date", "license",
    "license_url", "geographic_coverage", "crs", "spatial_support",
    "spatial_resolution", "temporal_coverage", "temporal_resolution",
    "collection_method", "processing_steps", "parent_data_ids",
    "transformation_method", "model_id", "model_version", "run_id",
    "missing_data_policy", "uncertainty_status", "uncertainty_description",
    "file_version", "checksum_sha256", "canonical_path", "used_by", "owner",
    "record_status", "review_date", "notes",
    "quality_assessment_status", "quality_assessment_method",
    "representativeness_assessment", "uncertainty_components",
    "uncertainty_method", "license_evidence_url", "legal_review_status",
    "reviewer", "review_evidence_url",
]
ASSUMPTION_HEADERS = [
    "assumption_id", "statement", "rationale", "affected_variable_ids",
    "affected_models_or_tasks", "assumed_value_or_range", "unit", "scope",
    "impact_if_wrong", "impact_rationale", "verification_method",
    "sensitivity_test", "evidence_data_ids", "owner", "approver", "status",
    "created_date", "review_date", "replaced_by", "change_log",
]

EVIDENCE_CLASSES = {
    "OBSERVED", "MODEL_OUTPUT", "DERIVED", "ASSUMPTION", "ILLUSTRATIVE"
}
DATA_STATUSES = {
    "DRAFT", "UNVERIFIED", "IN_REVIEW", "APPROVED", "REJECTED", "SUPERSEDED"
}
ASSUMPTION_STATUSES = {"OPEN", "ACCEPTED", "REJECTED", "REPLACED"}
UNCERTAINTY_STATUSES = {"REPORTED", "NOT_REPORTED", "NOT_ASSESSED"}
QUALITY_STATUSES = {"ASSESSED", "NOT_ASSESSED", "NOT_APPLICABLE"}
LEGAL_REVIEW_STATUSES = {"PENDING_REVIEW", "REVIEWED_COMPATIBLE", "REVIEWED_INCOMPATIBLE", "NOT_APPLICABLE"}
IMPACT_LEVELS = {"LOW", "MEDIUM", "HIGH", "UNKNOWN"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class Validation:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def read_csv(path: Path, expected_headers: list[str], label: str,
             result: Validation) -> list[dict[str, str]]:
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if headers != expected_headers:
                result.error(
                    f"{label}: header không khớp. Expected {len(expected_headers)} "
                    f"cột, nhận {len(headers)} cột. Kiểm tra tên và thứ tự cột."
                )
                return []
            rows: list[dict[str, str]] = []
            for line_number, row in enumerate(reader, start=2):
                if None in row:
                    result.error(f"{label}, dòng {line_number}: có nhiều cột hơn header.")
                    continue
                values = {key: (value or "").strip() for key, value in row.items()}
                if not any(values.values()):
                    continue
                rows.append(values)
            if not rows:
                result.warn(f"{label}: chưa có bản ghi dữ liệu (đây có thể là template trống).")
            return rows
    except FileNotFoundError:
        result.error(f"{label}: không tìm thấy file: {path}")
    except UnicodeDecodeError:
        result.error(f"{label}: không đọc được UTF-8; hãy lưu CSV dạng UTF-8.")
    except OSError as exc:
        result.error(f"{label}: không đọc được file: {exc}")
    return []


def check_unique_ids(rows: Iterable[dict[str, str]], id_field: str,
                     label: str, result: Validation) -> None:
    seen: set[str] = set()
    for index, row in enumerate(rows, start=2):
        value = row.get(id_field, "")
        if not value:
            result.error(f"{label}, bản ghi {index}: thiếu {id_field}.")
        elif value in seen:
            result.error(f"{label}, bản ghi {index}: ID trùng: {value}.")
        else:
            seen.add(value)


def require_fields(row: dict[str, str], fields: list[str], label: str,
                   record_id: str, result: Validation) -> None:
    for field in fields:
        if not row.get(field, "").strip():
            result.error(f"{label} {record_id}: thiếu trường {field}.")


def validate_data(rows: list[dict[str, str]], result: Validation) -> None:
    check_unique_ids(rows, "data_id", "Data Register", result)
    base_required = [
        "title", "description", "evidence_class", "variable_name", "license",
        "processing_steps", "missing_data_policy", "uncertainty_status",
        "uncertainty_description", "file_version", "used_by", "owner",
        "record_status", "quality_assessment_status",
        "representativeness_assessment", "uncertainty_components",
        "uncertainty_method", "legal_review_status",
    ]
    for number, row in enumerate(rows, start=2):
        record_id = row.get("data_id") or f"line {number}"
        require_fields(row, base_required, "Data Register", record_id, result)
        evidence_class = row.get("evidence_class", "").upper()
        status = row.get("record_status", "").upper()
        uncertainty = row.get("uncertainty_status", "").upper()
        if evidence_class not in EVIDENCE_CLASSES:
            result.error(f"Data Register {record_id}: evidence_class không hợp lệ: {evidence_class}.")
        if status not in DATA_STATUSES:
            result.error(f"Data Register {record_id}: record_status không hợp lệ: {status}.")
        if uncertainty not in UNCERTAINTY_STATUSES:
            result.error(f"Data Register {record_id}: uncertainty_status không hợp lệ: {uncertainty}.")
        quality_status = row.get("quality_assessment_status", "").upper()
        legal_status = row.get("legal_review_status", "").upper()
        if quality_status not in QUALITY_STATUSES:
            result.error(f"Data Register {record_id}: quality_assessment_status không hợp lệ: {quality_status}.")
        if legal_status not in LEGAL_REVIEW_STATUSES:
            result.error(f"Data Register {record_id}: legal_review_status không hợp lệ: {legal_status}.")
        if quality_status in {"ASSESSED", "NOT_APPLICABLE"}:
            require_fields(row, ["quality_assessment_method"], "Data Register", record_id, result)
        if legal_status == "REVIEWED_COMPATIBLE":
            require_fields(row, ["license_evidence_url"], "Data Register", record_id, result)
        if status == "APPROVED":
            require_fields(row, ["reviewer", "review_evidence_url"], "Data Register", record_id, result)
            if quality_status == "NOT_ASSESSED":
                result.error(f"Data Register {record_id}: APPROVED không được để quality_assessment_status=NOT_ASSESSED.")
            if legal_status in {"PENDING_REVIEW", "REVIEWED_INCOMPATIBLE"}:
                result.error(f"Data Register {record_id}: APPROVED nhưng legal review chưa cho phép sử dụng: {legal_status}.")
            if not row.get("representativeness_assessment", "").strip():
                result.error(f"Data Register {record_id}: APPROVED cần representativeness_assessment.")
        if evidence_class == "OBSERVED":
            require_fields(row, ["publisher_or_author", "source_url_or_doi",
                                 "collection_method"], "Data Register", record_id, result)
        elif evidence_class == "DERIVED":
            require_fields(row, ["parent_data_ids", "transformation_method"],
                           "Data Register", record_id, result)
        elif evidence_class == "MODEL_OUTPUT":
            require_fields(row, ["model_id", "model_version", "run_id"],
                           "Data Register", record_id, result)
        if status == "APPROVED" and uncertainty == "NOT_ASSESSED":
            result.warn(
                f"Data Register {record_id}: record APPROVED nhưng uncertainty chưa được đánh giá."
            )
        if evidence_class == "ILLUSTRATIVE" and not row.get("notes"):
            result.warn(
                f"Data Register {record_id}: nên ghi rõ cảnh báo ILLUSTRATIVE trong notes/description."
            )


def validate_assumptions(rows: list[dict[str, str]], result: Validation) -> None:
    check_unique_ids(rows, "assumption_id", "Assumption Register", result)
    required = [
        "statement", "rationale", "affected_variable_ids",
        "affected_models_or_tasks", "assumed_value_or_range", "scope",
        "impact_if_wrong", "impact_rationale", "verification_method",
        "sensitivity_test", "owner", "status", "created_date",
        "review_date", "change_log",
    ]
    for number, row in enumerate(rows, start=2):
        record_id = row.get("assumption_id") or f"line {number}"
        require_fields(row, required, "Assumption Register", record_id, result)
        status = row.get("status", "").upper()
        impact = row.get("impact_if_wrong", "").upper()
        if status not in ASSUMPTION_STATUSES:
            result.error(f"Assumption Register {record_id}: status không hợp lệ: {status}.")
        if impact not in IMPACT_LEVELS:
            result.error(f"Assumption Register {record_id}: impact_if_wrong không hợp lệ: {impact}.")
        for field in ("created_date", "review_date"):
            value = row.get(field, "")
            if value not in {"TBD", "NOT_SCHEDULED"} and not DATE_RE.match(value):
                result.error(
                    f"Assumption Register {record_id}: {field} phải là YYYY-MM-DD, TBD hoặc NOT_SCHEDULED."
                )
        if status == "ACCEPTED" and not row.get("approver"):
            result.warn(
                f"Assumption Register {record_id}: ACCEPTED nhưng chưa ghi approver."
            )
        if status == "REPLACED" and not row.get("replaced_by"):
            result.error(
                f"Assumption Register {record_id}: REPLACED cần replaced_by."
            )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Kiểm tra cấu trúc hai CSV register của T007."
    )
    parser.add_argument("--data", required=True, type=Path,
                        help="Đường dẫn Data Register CSV.")
    parser.add_argument("--assumptions", required=True, type=Path,
                        help="Đường dẫn Assumption Register CSV.")
    args = parser.parse_args()

    result = Validation()
    data_rows = read_csv(args.data, DATA_HEADERS, "Data Register", result)
    assumption_rows = read_csv(
        args.assumptions, ASSUMPTION_HEADERS, "Assumption Register", result
    )
    validate_data(data_rows, result)
    validate_assumptions(assumption_rows, result)

    for warning in result.warnings:
        print(f"WARNING: {warning}")
    for error in result.errors:
        print(f"ERROR: {error}")

    if result.errors:
        print(f"FAIL: {len(result.errors)} lỗi, {len(result.warnings)} cảnh báo.")
        return 1
    print(f"PASS: cấu trúc hợp lệ; {len(data_rows)} data records, "
          f"{len(assumption_rows)} assumption records, "
          f"{len(result.warnings)} cảnh báo.")
    print("Lưu ý: đây là kiểm tra cấu trúc, không phải xác minh khoa học/pháp lý.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
