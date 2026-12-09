#!/usr/bin/env python3
"""Structural checks for project assurance and licensing registers."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).parent
SPECS = {
    "GATE_ASSURANCE_MATRIX.csv": ({"gate_id","task_or_gate","overall_assessment","blocking_actions"}, "gate_id", {"G-T004","G-T005","G-T006","G-T007","G-T008","G-T009","G-T010","G-T011","G-T110"}),
    "RIGHTS_AND_LICENSE_REGISTER.csv": ({"record_id","scope_or_artifact_class","license_or_terms","review_status","decision_or_action"}, "record_id", {f"LIC-{i:03d}" for i in range(1,10)}),
    "STANDARDS_REGISTER.csv": ({"ref_id","reference_or_standard","where_used","implementation_level","conformance_status","certification_status"}, "ref_id", {f"STD-{i:02d}" for i in range(1,18)}),
}


def validate():
    errors = []
    for filename, (required, id_column, expected_ids) in SPECS.items():
        path = ROOT / filename
        try:
            with path.open(encoding="utf-8-sig", newline="") as handle:
                reader = csv.DictReader(handle)
                headers = set(reader.fieldnames or [])
                missing = required - headers
                if missing:
                    errors.append(f"{filename}: missing columns {sorted(missing)}")
                    continue
                rows = list(reader)
        except (OSError, csv.Error) as exc:
            errors.append(f"{filename}: cannot parse CSV: {exc}")
            continue
        ids = [row.get(id_column, "").strip() for row in rows]
        if len(ids) != len(set(ids)):
            errors.append(f"{filename}: duplicate {id_column}")
        if set(ids) != expected_ids:
            errors.append(f"{filename}: unexpected ID set; found {sorted(ids)}")
        for line, row in enumerate(rows, 2):
            if not row.get(id_column, "").strip():
                errors.append(f"{filename}:{line}: blank {id_column}")
    for filename in ("README.md", "EVIDENCE_INDEX.md", "PR11_CORRECTIVE_ACTION_REGISTER.md"):
        if not (ROOT / filename).is_file():
            errors.append(f"Missing required compliance document: {filename}")
    return errors


if __name__ == "__main__":
    errors = validate()
    if errors:
        print("\n".join("ERROR: " + error for error in errors))
        sys.exit(1)
    print("PASS: assurance, standards and rights registers are structurally consistent.")
    print("LIMIT: This does not establish legal clearance, standard conformance or certification.")
