# T009 — World State Data Dictionary Assurance & Rights Record

**Status:** STRUCTURALLY VERIFIED / DRAFT / DOMAIN REVIEW REQUIRED

## Delivered
- 23 proposed canonical variable records across eight worlds.
- CSV dictionary and variable-entry template.
- JSON Schema Draft 2020-12 for one normalized dictionary record.
- Semantic envelope describing T007/T009/T010/T110 responsibilities.
- Standard-library validator and unit tests.

## Verification evidence
GitHub Actions run 48265435414 passed:
1. JSON Schema file parse.
2. Validation of the actual repository CSV dictionary.
3. Eight unit tests, including repository dictionary validation, uniqueness, invalid roles/evidence, missing definitions, NaN bounds and integer-bound semantics.

This verifies only the programmed structural checks. It does not validate the schema against the complete JSON Schema test suite, scientific correctness, unit compatibility, data provenance, domain approval or runtime payloads.

## Standards / practices
- JSON Schema Draft 2020-12 declared for a normalized dictionary record.
- T007 evidence/provenance/uncertainty semantics reused.
- CSV blank optional cells require normalization to JSON null before JSON Schema validation.
- T110 remains responsible for runtime state/event/intervention/cross-world payload schemas.
- No formal ISO/OGC conformance or certification is claimed.

## Rights and license
The dictionary and envelope are project documentation/data-model artifacts. A license grant requires confirmation of contributor rights. External source metadata and definitions remain attributed to their owners. No dataset rights are transferred by listing a variable.

## Remaining actions
1. Trace every variable to an approved Concept Note mission, intervention, simulation output, cross-world impact or Impact Passport field.
2. Review quantity kind, type, unit, range, temporal/spatial support, cadence and missing policy with domain owners.
3. Obtain domain sign-off; all current records remain PROPOSED.
4. Add source_data_ids only after exact dataset product approval in T007.
5. T010 must define producer/consumer mappings and authorize only justified transfers.
6. T110 must define versioned runtime schemas and positive/negative tests.

## Gate decision
**STRUCTURALLY VERIFIED FOR CURRENT CHECKS. NOT DOMAIN-APPROVED, NOT RUNTIME-INTEGRATED, NOT CERTIFIED.**
