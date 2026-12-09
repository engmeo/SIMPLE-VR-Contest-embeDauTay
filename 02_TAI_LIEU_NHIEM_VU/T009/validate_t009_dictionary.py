#!/usr/bin/env python3
"""Validate the T009 World State Data Dictionary using Python's standard library.

This checks dictionary structure and internal consistency only. It does not
validate scientific correctness, license rights, source availability, or runtime
World State payloads.
"""
from __future__ import annotations

import argparse
import csv
import math
import re
import sys
from pathlib import Path

REQUIRED = {
    "variable_id", "variable_name", "world_id", "semantic_role", "definition",
    "data_type", "unit", "quantity_kind", "temporal_support", "update_frequency",
    "spatial_support", "reference_requirements", "evidence_class",
    "uncertainty_status", "missing_policy", "validation_rule", "status",
    "owner_role", "reviewer_role",
}
WORLDS = {"AQUA", "GAIA", "TERRA", "NOVA", "ATMOS", "INFERNO", "OMEGA", "ENERGIA"}
TYPES = {"number", "integer", "string", "boolean", "array", "object"}
STATUSES = {"PROPOSED", "IN_REVIEW", "APPROVED", "DEPRECATED"}
UNCERTAINTY = {"REPORTED", "NOT_REPORTED", "NOT_ASSESSED", "NOT_APPLICABLE"}
ROLES = {"INPUT", "STATE", "OUTPUT"}
EVIDENCE = {"OBSERVED", "MODEL_OUTPUT", "DERIVED", "ASSUMPTION", "ILLUSTRATIVE"}
ID_RE = re.compile(r"^[A-Z][A-Z0-9]*\\.[A-Z0-9_]+\\.[A-Z0-9_]+$")
NAME_RE = re.compile(r"^[a-z][a-z0-9_]*$")


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = set(reader.fieldnames or [])
            missing_headers = REQUIRED - headers
            if missing_headers:
                return [f"Missing required columns: {', '.join(sorted(missing_headers))}"]
            seen_ids: set[str] = set()
            seen_names: set[str] = set()
            rows = list(reader)
    except (OSError, csv.Error) as exc:
        return [f"Cannot read CSV: {exc}"]

    if not rows:
        errors.append("Dictionary contains no variable records.")

    for line, row in enumerate(rows, start=2):
        def value(key: str) -> str:
            return (row.get(key) or "").strip()

        vid, name = value("variable_id"), value("variable_name")
        if not ID_RE.fullmatch(vid):
            errors.append(f"Line {line}: invalid variable_id: {vid!r}")
        if not NAME_RE.fullmatch(name):
            errors.append(f"Line {line}: invalid variable_name: {name!r}")
        if vid in seen_ids:
            errors.append(f"Line {line}: duplicate variable_id: {vid}")
        if name in seen_names:
            errors.append(f"Line {line}: duplicate variable_name: {name}")
        seen_ids.add(vid)
        seen_names.add(name)

        if value("world_id") not in WORLDS:
            errors.append(f"Line {line}: unsupported world_id: {value('world_id')!r}")
        role_tokens = value("semantic_role").split("|")
        roles = set(role_tokens)
        if not roles or not roles <= ROLES or len(role_tokens) != len(roles):
            errors.append(f"Line {line}: semantic_role must contain unique INPUT, STATE and/or OUTPUT tokens.")
        if value("data_type") not in TYPES:
            errors.append(f"Line {line}: unsupported data_type: {value('data_type')!r}")
        if value("status") not in STATUSES:
            errors.append(f"Line {line}: unsupported status: {value('status')!r}")
        if value("uncertainty_status") not in UNCERTAINTY:
            errors.append(f"Line {line}: unsupported uncertainty_status.")
        evidence_tokens = set(value("evidence_class").split("|"))
        if not evidence_tokens or not evidence_tokens <= EVIDENCE:
            errors.append(f"Line {line}: evidence_class contains unsupported token(s).")
        for key in REQUIRED - {"variable_id", "variable_name", "world_id", "semantic_role", "data_type", "status", "uncertainty_status"}:
            if not value(key):
                errors.append(f"Line {line}: {key} must not be empty.")

        bounds: dict[str, float] = {}
        for key in ("allowed_min", "allowed_max"):
            raw = value(key)
            if raw:
                try:
                    number = float(raw)
                    if not math.isfinite(number):
                        errors.append(f"Line {line}: {key} must be finite; NaN/Infinity are not allowed.")
                    else:
                        bounds[key] = number
                        if value("data_type") == "integer" and not number.is_integer():
                            errors.append(f"Line {line}: {key} must be integral for integer data_type.")
                except ValueError:
                    errors.append(f"Line {line}: {key} must be numeric or blank.")

        if "allowed_min" in bounds and "allowed_max" in bounds and bounds["allowed_min"] > bounds["allowed_max"]:
            errors.append(f"Line {line}: allowed_min exceeds allowed_max.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", nargs="?", default=str(Path(__file__).with_name("T009_World_State_Data_Dictionary.csv")))
    args = parser.parse_args()
    errors = validate(Path(args.csv_path))
    if errors:
        print("\\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print("PASS: T009 dictionary structure and internal consistency checks.")
    print("LIMIT: This is not scientific, legal, domain, or runtime acceptance.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
