# T010 — Cross-world Interface Assurance & Rights Record

**Status:** STRUCTURAL CI PASS / TERRA→AQUA CANDIDATE CROSS-REFERENCED / NO INTERFACE APPROVED

## Delivered
- Cross-world Interface Specification with lifecycle, producer/consumer, causal mechanism, unit/dimension, time, space, provenance, uncertainty, versioning and failure behavior.
- JSON Schema Draft 2020-12 for design-time interface contracts.
- Contract template and candidate link register.
- Structural validator, unit test and GitHub Actions workflow.

## Verification evidence
GitHub Actions run 48273773853 passed the T009 cross-reference validator and unit tests. This checks JSON parseability, schema draft declaration, template structure, candidate register fields, unique link IDs and active-link ID requirements. It is not a complete JSON Schema conformance test or a scientific/runtime test.

## Candidate link status
TERRA → AQUA sediment transfer remains PROPOSED. T009 now has AQUA.SEDIMENT.RECEIVED_MASS (t/event or t/period) paired with TERRA.SEDIMENT.OUTLET_LOAD (t/event or t/period). Both are mass, not concentration or flow. The validator confirms both IDs exist in the correct worlds. Mission inclusion, receiving-boundary identity, exact event alignment, sediment routing/retention and uncertainty propagation remain unresolved. The contract explicitly prohibits mapping sediment mass to discharge, water level or microplastic concentration.

No cross-world link is APPROVED, IMPLEMENTED or VERIFIED.

## Standards / practices
JSON Schema Draft 2020-12 is used for a design-time contract. Time, CRS, unit and provenance semantics are specified as project requirements; formal ISO/OGC conformance is not claimed.

## Rights and license
T010 authored specification/code is subject to project contributor rights confirmation. It grants no rights to external datasets, maps, scientific text or assets referenced by future links.

## Remaining acceptance gaps
- Add the receiving AQUA variable to T009 only after mission/domain approval.
- Validate causal basis and quantity compatibility with domain specialists.
- Specify and test unit, time and spatial transformations using real, approved input data.
- Obtain project-owner and domain sign-off.
- Implement runtime adapter and verify in actual GAMA/Unity/WebPlatform integration.

## Gate decision
**DOCUMENTED AND STRUCTURALLY CHECKED. NO APPROVED OR RUNTIME-VERIFIED CROSS-WORLD INTERFACE.**
