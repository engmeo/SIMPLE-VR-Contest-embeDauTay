#!/usr/bin/env python3
"""Validate T010 contracts against the canonical T009 variable dictionary."""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
T009 = ROOT.parent / "T009" / "T009_World_State_Data_Dictionary.csv"
WORLDS = {"AQUA", "GAIA", "TERRA", "NOVA", "ATMOS", "INFERNO", "OMEGA", "ENERGIA"}
STATUSES = {"PROPOSED", "IN_REVIEW", "APPROVED", "IMPLEMENTED", "VERIFIED", "DEPRECATED"}
ID_RE = re.compile(r"^[A-Z][A-Z0-9]*\\.[A-Z0-9_]+\\.[A-Z0-9_]+$")


def validate_link_rows(rows, dictionary_rows):
    errors = []
    variables = {row["variable_id"]: row for row in dictionary_rows}
    seen = set()
    for line, row in enumerate(rows, 2):
        link_id = (row.get("link_id") or "").strip()
        if not link_id or link_id in seen:
            errors.append(f"Line {line}: blank or duplicate link_id.")
        seen.add(link_id)
        producer_world = (row.get("producer_world") or "").strip()
        consumer_world = (row.get("consumer_world") or "").strip()
        status = (row.get("status") or "").strip()
        if producer_world not in WORLDS or consumer_world not in WORLDS:
            errors.append(f"Line {line}: invalid producer/consumer world.")
        if status not in STATUSES:
            errors.append(f"Line {line}: invalid lifecycle status.")
        if not (row.get("blocking_issue") or "").strip():
            errors.append(f"Line {line}: candidate must state blockers.")

        producer_id = (row.get("producer_variable_id") or "").strip()
        consumer_id = (row.get("consumer_variable_id") or "").strip()
        if not producer_id or not ID_RE.fullmatch(producer_id):
            errors.append(f"Line {line}: producer_variable_id is missing or malformed.")
        elif producer_id not in variables:
            errors.append(f"Line {line}: producer variable {producer_id} does not exist in T009.")
        elif variables[producer_id]["world_id"] != producer_world:
            errors.append(f"Line {line}: producer variable world does not match producer_world.")

        if consumer_id:
            if not ID_RE.fullmatch(consumer_id):
                errors.append(f"Line {line}: consumer_variable_id is malformed.")
            elif consumer_id not in variables:
                errors.append(f"Line {line}: consumer variable {consumer_id} does not exist in T009.")
            elif variables[consumer_id]["world_id"] != consumer_world:
                errors.append(f"Line {line}: consumer variable world does not match consumer_world.")
        elif status in {"APPROVED", "IMPLEMENTED", "VERIFIED"}:
            errors.append(f"Line {line}: active link requires an existing T009 consumer variable.")

        if status in {"APPROVED", "IMPLEMENTED", "VERIFIED"}:
            if producer_id in variables and consumer_id in variables:
                producer, consumer = variables[producer_id], variables[consumer_id]
                if producer["quantity_kind"] != consumer["quantity_kind"]:
                    errors.append(f"Line {line}: active link quantity_kind mismatch; define and review a valid transformation before approval.")
                if producer["unit"] != consumer["unit"]:
                    errors.append(f"Line {line}: active link unit mismatch; define and review an explicit conversion before approval.")
            if (row.get("blocking_issue") or "").strip():
                errors.append(f"Line {line}: active link cannot retain an unresolved blocking_issue.")
    return errors


def validate():
    errors = []
    try:
        schema = json.loads((ROOT / "T010_Interface_Contract_Schema.json").read_text(encoding="utf-8"))
        template = json.loads((ROOT / "T010_Contract_Template.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Cannot parse schema/template JSON: {exc}"]

    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        errors.append("Schema must declare JSON Schema Draft 2020-12.")
    if schema.get("type") != "object" or not schema.get("required"):
        errors.append("Contract schema must be an object with required fields.")
    if template.get("status") not in STATUSES:
        errors.append("Template has unsupported lifecycle status.")
    for side in ("producer", "consumer"):
        obj = template.get(side, {})
        if obj.get("world_id") not in WORLDS:
            errors.append(f"Template {side}.world_id is invalid.")
        if not ID_RE.fullmatch(obj.get("variable_id", "")):
            errors.append(f"Template {side}.variable_id must use canonical T009 ID syntax.")

    try:
        with (ROOT / "T010_Candidate_Link_Register.csv").open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        with T009.open(encoding="utf-8-sig", newline="") as handle:
            dictionary_rows = list(csv.DictReader(handle))
        required = {"link_id","producer_world","consumer_world","producer_variable_id","consumer_variable_id","status","blocking_issue"}
        if rows and not required.issubset(set(rows[0].keys())):
            errors.append("Candidate register is missing required columns.")
        else:
            errors.extend(validate_link_rows(rows, dictionary_rows))
    except (OSError, csv.Error) as exc:
        errors.append(f"Cannot read T009 dictionary or T010 candidate register: {exc}")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("\\n".join("ERROR: " + item for item in problems))
        sys.exit(1)
    print("PASS: T010 contracts are structurally consistent and cross-referenced to T009.")
    print("LIMIT: This does not establish causal, scientific, legal, or runtime approval.")
