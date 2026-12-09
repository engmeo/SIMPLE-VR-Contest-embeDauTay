#!/usr/bin/env python3
"""Dependency-free structural checks for T010 design-time contract files."""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
WORLDS = {"AQUA", "GAIA", "TERRA", "NOVA", "ATMOS", "INFERNO", "OMEGA", "ENERGIA"}
STATUSES = {"PROPOSED", "IN_REVIEW", "APPROVED", "IMPLEMENTED", "VERIFIED", "DEPRECATED"}
ID_RE = re.compile(r"^[A-Z][A-Z0-9]*\.[A-Z0-9_]+\.[A-Z0-9_]+$")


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
            reader = csv.DictReader(handle)
            required = {"link_id", "producer_world", "consumer_world", "producer_variable_id", "consumer_variable_id", "status", "blocking_issue"}
            if not required.issubset(set(reader.fieldnames or [])):
                errors.append("Candidate register is missing required columns.")
            seen = set()
            for line, row in enumerate(reader, 2):
                link_id = (row.get("link_id") or "").strip()
                if not link_id or link_id in seen:
                    errors.append(f"Line {line}: blank or duplicate link_id.")
                seen.add(link_id)
                if row.get("producer_world") not in WORLDS or row.get("consumer_world") not in WORLDS:
                    errors.append(f"Line {line}: invalid producer/consumer world.")
                if row.get("status") not in STATUSES:
                    errors.append(f"Line {line}: invalid lifecycle status.")
                if not (row.get("blocking_issue") or "").strip():
                    errors.append(f"Line {line}: candidate must state blockers.")
                for key in ("producer_variable_id", "consumer_variable_id"):
                    value = (row.get(key) or "").strip()
                    if value and not ID_RE.fullmatch(value):
                        errors.append(f"Line {line}: {key} is malformed.")
                if row.get("status") in {"APPROVED", "IMPLEMENTED", "VERIFIED"}:
                    if not row.get("producer_variable_id") or not row.get("consumer_variable_id"):
                        errors.append(f"Line {line}: active link requires both T009 variable IDs.")
    except (OSError, csv.Error) as exc:
        errors.append(f"Cannot read candidate register: {exc}")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("\n".join("ERROR: " + item for item in problems))
        sys.exit(1)
    print("PASS: T010 design-time files are structurally consistent.")
    print("LIMIT: No scientific, legal, domain, or runtime acceptance is implied.")
