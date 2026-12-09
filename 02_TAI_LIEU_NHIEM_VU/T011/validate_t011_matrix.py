#!/usr/bin/env python3
"""Structural checks for the T011 prototype prioritization matrix."""
import csv
import sys
from pathlib import Path

EXPECTED = {"AQUA", "GAIA", "TERRA", "NOVA", "ATMOS", "INFERNO", "OMEGA", "ENERGIA"}
DECISIONS = {"SELECT_BASELINE", "SELECT_PROTOTYPE_SCOPE", "DEFER", "REJECT"}


def validate():
    errors = []
    path = Path(__file__).with_name("T011_Prototype_Prioritization_Matrix.csv")
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        required = {"item_type", "item_id", "data_readiness", "modeling_feasibility", "decision", "reason", "blockers"}
        if not required.issubset(set(reader.fieldnames or [])):
            return ["Missing required matrix columns."]
    world_rows = {row["item_id"]: row for row in rows if row["item_type"] == "WORLD"}
    if set(world_rows) != EXPECTED:
        errors.append(f"Expected exactly eight worlds; found {sorted(world_rows)}.")
    for row in rows:
        if row["decision"] not in DECISIONS:
            errors.append(f"Invalid decision for {row['item_id']}.")
        if not row["reason"].strip() or not row["blockers"].strip():
            errors.append(f"{row['item_id']} needs rationale and blockers.")
        if row["data_readiness"] == "NOT_ASSESSED" and row["decision"] == "SELECT_PROTOTYPE_SCOPE":
            # Scope selection is allowed, but it must not be misread as delivery readiness.
            continue
    return errors


if __name__ == "__main__":
    errors = validate()
    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        sys.exit(1)
    print("PASS: T011 matrix covers eight worlds and records rationale/blockers.")
    print("LIMIT: This is structural validation, not a feasibility or owner sign-off.")
