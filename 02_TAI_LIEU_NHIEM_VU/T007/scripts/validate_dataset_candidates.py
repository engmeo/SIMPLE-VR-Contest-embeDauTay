#!/usr/bin/env python3
"""Validate the machine-readable T007 dataset candidate catalog.

This checks catalog structure only. It does not verify source contents, licenses,
download availability, scientific validity, or suitability for a model.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from urllib.parse import urlparse

REQUIRED_COLUMNS = {
    "candidate_id", "world", "dataset_name", "provider", "domain",
    "variables_or_content", "spatial_coverage", "temporal_coverage",
    "spatial_resolution", "temporal_resolution",
    "evidence_class_if_admitted", "status", "primary_url",
    "license_review_status", "limitations", "visualization_use", "simulation_use",
}
WORLDS = {"AQUA", "GAIA", "TERRA", "NOVA", "ATMOS", "INFERNO", "OMEGA", "ENERGIA"}
EVIDENCE_CLASSES = {"OBSERVED", "MODEL_OUTPUT", "DERIVED", "ASSUMPTION", "ILLUSTRATIVE"}
STATUSES = {"CANDIDATE", "SELECTED_PENDING_REVIEW", "DOWNLOADED_PENDING_QA",
            "APPROVED_FOR_SPECIFIED_USE", "REJECTED", "SUPERSEDED"}


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames:
                return ["CSV has no header row."]
            missing = REQUIRED_COLUMNS - set(reader.fieldnames)
            extra = set(reader.fieldnames) - REQUIRED_COLUMNS
            if missing:
                errors.append("Missing columns: " + ", ".join(sorted(missing)))
            if extra:
                errors.append("Unexpected columns: " + ", ".join(sorted(extra)))
            seen: set[str] = set()
            count = 0
            for line, row in enumerate(reader, start=2):
                count += 1
                if None in row:
                    errors.append(f"Line {line}: more values than header columns.")
                    continue
                blanks = [key for key in REQUIRED_COLUMNS if not (row.get(key) or "").strip()]
                if blanks:
                    errors.append(f"Line {line}: blank required values: {', '.join(sorted(blanks))}.")
                candidate_id = (row.get("candidate_id") or "").strip()
                if candidate_id in seen:
                    errors.append(f"Line {line}: duplicate candidate_id {candidate_id!r}.")
                seen.add(candidate_id)
                if row.get("world") not in WORLDS:
                    errors.append(f"Line {line}: invalid world {row.get('world')!r}.")
                if row.get("evidence_class_if_admitted") not in EVIDENCE_CLASSES:
                    errors.append(f"Line {line}: invalid evidence class.")
                if row.get("status") not in STATUSES:
                    errors.append(f"Line {line}: invalid status.")
                if row.get("status") == "APPROVED_FOR_SPECIFIED_USE":
                    errors.append(f"Line {line}: candidate catalog must not self-approve a dataset.")
                if row.get("license_review_status") != "PENDING_REVIEW":
                    errors.append(f"Line {line}: candidate license review must remain PENDING_REVIEW.")
                parsed = urlparse(row.get("primary_url") or "")
                if parsed.scheme != "https" or not parsed.netloc:
                    errors.append(f"Line {line}: primary_url must be a valid HTTPS URL.")
            if count == 0:
                errors.append("CSV contains no candidate records.")
    except OSError as exc:
        errors.append(f"Cannot read {path}: {exc}")
    except csv.Error as exc:
        errors.append(f"CSV parsing error: {exc}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()
    errors = validate(args.csv_path)
    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1
    print(f"PASS: candidate catalog structure is valid ({args.csv_path}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
