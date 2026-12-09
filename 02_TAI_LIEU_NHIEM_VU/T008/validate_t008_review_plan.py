#!/usr/bin/env python3
"""Structural checks for the T008 eight-world expert review plan."""
import csv
import sys
from pathlib import Path

EXPECTED = {"AQUA", "GAIA", "TERRA", "NOVA", "ATMOS", "INFERNO", "OMEGA", "ENERGIA"}
STATUSES = {"REVIEWER_NOT_ASSIGNED", "INVITED", "ACCEPTED", "REVIEW_IN_PROGRESS", "REVIEW_COMPLETE"}


def validate():
    path = Path(__file__).with_name("T008_Expert_Review_Plan.csv")
    errors = []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"world_id", "required_competence", "review_scope", "review_questions", "reviewer_status", "reviewer_name", "review_record_id", "decision"}
        if not required.issubset(set(reader.fieldnames or [])):
            return ["Missing required columns."]
        rows = list(reader)
    worlds = [row["world_id"] for row in rows]
    if set(worlds) != EXPECTED or len(worlds) != len(EXPECTED):
        errors.append("Review plan must contain each of the eight worlds exactly once.")
    for row in rows:
        if row["reviewer_status"] not in STATUSES:
            errors.append(f"{row['world_id']}: invalid reviewer status.")
        if not row["required_competence"].strip() or not row["review_scope"].strip() or not row["review_questions"].strip():
            errors.append(f"{row['world_id']}: competence, scope and questions are required.")
        if row["reviewer_status"] == "REVIEWER_NOT_ASSIGNED" and row["reviewer_name"].strip():
            errors.append(f"{row['world_id']}: do not name a reviewer before acceptance.")
        if row["reviewer_status"] == "REVIEW_COMPLETE" and not row["review_record_id"].strip():
            errors.append(f"{row['world_id']}: completed review needs a review record ID.")
    return errors


if __name__ == "__main__":
    errors = validate()
    if errors:
        print("\n".join("ERROR: " + error for error in errors))
        sys.exit(1)
    print("PASS: T008 review plan covers eight worlds with explicit reviewer status.")
    print("LIMIT: No reviewer has been assigned or scientific review performed.")
