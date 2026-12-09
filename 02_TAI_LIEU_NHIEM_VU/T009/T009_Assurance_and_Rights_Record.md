# T009 — World State Data Dictionary Assurance & Rights Record

**Status:** DRAFT / STRUCTURAL CHECKS ONLY / DOMAIN REVIEW REQUIRED

## Delivered
- 23 proposed canonical variable records across eight worlds.
- CSV dictionary and blank variable-entry template.
- JSON Schema Draft 2020-12 for one dictionary record.
- Semantic envelope describing T007/T009/T010/T110 responsibilities.

## Standards / practices
- JSON Schema Draft 2020-12 is explicitly declared in the record schema.
- T009 reuses T007 evidence/provenance/uncertainty semantics.
- No runtime World State/event/intervention/cross-world payload schema is delivered by T009; T110 is assigned that responsibility.
- No formal ISO/OGC conformance claim is made.

## Verified
CSV rows have the expected column count; variable IDs and machine names are unique; schema parses as JSON. These checks do not prove scientific correctness, completeness, unit compatibility or runtime acceptance.

## Rights and license
The dictionary and envelope are project documentation/data-model artifacts; a license grant requires confirmation of contributor rights. External source metadata/definitions remain attributed to their owners. No third-party dataset rights are transferred by listing a variable.

## Required actions
1. Trace each proposed variable to a Concept Note mission, intervention, simulation output, cross-world impact or Impact Passport field.
2. Review quantity kind, type, unit, range, temporal support, spatial support, cadence and missing policy with domain owners.
3. Resolve INFERNO and OMEGA scope; recheck AQUA variable coverage.
4. Add source_data_ids only after exact dataset product approval in T007.
5. T010 must define producer/consumer mappings and only authorize justified causal transfers.
6. T110 must define versioned runtime payload schemas and positive/negative tests.
7. Add deprecation/compatibility policy and schema evolution tests.

## Gate decision
**DRAFT STRUCTURALLY CHECKED.** Not domain-approved, not runtime-integrated, not independently audited, not certified.
