#!/usr/bin/env python3
"""Validate T110 runtime schemas and their cross-file references."""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).parent
SCHEMA_DIR = ROOT / "schemas"
NAMES = ["common-envelope", "world-state", "domain-event", "intervention", "cross-world-message", "session-control", "error-response"]
BASE_URI = "https://example.invalid/nexus/t110/"


def load_schemas():
    schemas = {name: json.loads((SCHEMA_DIR / f"{name}.schema.json").read_text(encoding="utf-8")) for name in NAMES}
    registry = Registry()
    for name, schema in schemas.items():
        registry = registry.with_resource(BASE_URI + f"{name}.schema.json", Resource.from_contents(schema))
    return schemas, registry


def validate_message(schema, registry, payload):
    validator = Draft202012Validator(schema, registry=registry, format_checker=FormatChecker())
    return list(validator.iter_errors(payload))


def validate_all():
    errors = []
    try:
        schemas, registry = load_schemas()
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Cannot load T110 schemas: {exc}"]
    for name, schema in schemas.items():
        try:
            Draft202012Validator.check_schema(schema)
            # Force resolution of common envelope references.
            Draft202012Validator(schema, registry=registry, format_checker=FormatChecker())
        except Exception as exc:
            errors.append(f"{name}: invalid schema or unresolved reference: {exc}")
    return errors


if __name__ == "__main__":
    issues = validate_all()
    if issues:
        print("\n".join("ERROR: " + issue for issue in issues))
        sys.exit(1)
    print("PASS: all T110 schemas are valid Draft 2020-12 documents and refs are registered.")
    print("LIMIT: schema validation does not prove runtime adapter or scientific correctness.")
