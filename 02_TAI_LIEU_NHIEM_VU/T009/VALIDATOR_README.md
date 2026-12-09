# T009 Dictionary Validator

Run from this directory:

```bash
python validate_t009_dictionary.py
python -m unittest -v
```

The validator uses only Python's standard library. It checks required columns, identifiers, unique IDs/names, world/type/role/status vocabularies, required semantic fields, numeric bounds and min/max consistency.

**Scope limitation:** this validates dictionary-record structure only. It does not execute the JSON Schema, establish domain correctness, validate source datasets, certify unit conversions, approve cross-world links, or validate runtime state/event/intervention payloads. Those belong to domain review, T010 and T110 respectively.
