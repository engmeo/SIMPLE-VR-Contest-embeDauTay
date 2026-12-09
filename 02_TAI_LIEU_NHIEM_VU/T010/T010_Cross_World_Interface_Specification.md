# T010 — Cross-world Interface Specification

**Version:** 0.1.0  
**Status:** DRAFT / CAUSAL REVIEW REQUIRED / NO LINK ENABLED

## 1. Purpose and boundaries
T010 defines the contract for passing a scientifically meaningful output from one World Module to another: producer, consumer, causal mechanism, canonical variable identity, units, temporal/spatial support, transformations, provenance, uncertainty, validation, versioning and failure behavior.

T010 does not invent gameplay or missions, assume every pair of worlds must exchange data, create a universal equation, or authorize a candidate link merely because it is physically imaginable. A link remains PROPOSED until T009 mapping, domain review, transformation tests and owner approval are recorded.

## 2. Authority
1. Concept Note controls world themes, missions, player decisions and visible consequences.
2. T006 supplies the scientific mechanism supporting a mission.
3. T007 controls source identity, rights, provenance, evidence class and uncertainty.
4. T009 defines canonical variable identity and semantics.
5. T010 defines mapping, conversion, temporal/spatial alignment and rejection rules.
6. T110+ defines runtime payload schemas and adapters.

A T010 contract cannot silently invent a missing T009 variable. Raise a T009 change request first.

## 3. Lifecycle
| Status | Meaning |
|---|---|
| PROPOSED | Candidate; evidence incomplete; documentation only |
| IN_REVIEW | Domain/integration review underway; test fixtures only |
| APPROVED | Design gates signed off; may be implemented |
| IMPLEMENTED | Adapter exists; runtime tests still required |
| VERIFIED | Contract and runtime tests pass against named versions |
| DEPRECATED | Superseded or invalidated; reject new messages |

APPROVED is not VERIFIED. Visual plausibility is not verification.

## 4. Required contract fields
Every link must specify:
- Link ID, contract version, lifecycle status and effective date.
- Producer world/module and T009 producer variable ID.
- Consumer world/module and T009 consumer variable ID.
- Causal mechanism and supporting mission/dossier reference.
- Quantity kind, unit and sign convention on both sides.
- Temporal support, period boundaries, timezone/calendar, aggregation and maximum lag.
- Spatial support, CRS/EPSG, geometry identity, resolution and mapping method.
- Transformation steps, parameters, order and implementation version.
- T007 data/assumption IDs, evidence class and uncertainty propagation.
- Preconditions, quality thresholds and rejection conditions.
- Missing/stale/out-of-domain behavior.
- Schema compatibility policy and positive/negative test vectors.
- Domain reviewer, integration reviewer and decision record.

Unknown values remain explicit. Never substitute zero or an invented default.

## 5. Transformation rules
### Units and dimensions
Convert only when units and quantity kinds are known. Record source/target units, constants and rounding. Do not convert stock to flow, concentration to load, depth to volume, or energy to power without additional geometry/time/physical data and a documented equation. Preserve original value and unit.

### Time
Each value represents an instant, interval mean, interval sum, event total, period statistic or scenario period. Include interval start/end, timezone/calendar and timestamp convention. Never silently upsample monthly values to hourly data or use future values in past simulation steps. State aggregation and weighting; define maximum lag and stale-data policy.

### Space
Identify station, reach, catchment, raster cell, polygon, facility or network segment. Carry CRS/EPSG and axis order; include vertical datum where relevant. State mapping method and limitations. A spatial join is not automatically a physical transport model.

### Provenance and uncertainty
Preserve T007 source/data/assumption IDs and evidence class. Distinguish measurement, model, parameter and mapping uncertainty where known. Do not report more precision than inputs support. If uncertainty cannot be propagated, state NOT_PROPAGATED and block dependent claims.

## 6. Initial candidate register decision
Only one candidate is retained because the T010 task itself names TERRA sediment load to AQUA as an example. It is NOT APPROVED.

| Link | Producer | Consumer | Current decision | Blocking issue |
|---|---|---|---|---|
| TERRA → AQUA sediment transfer | TERRA | AQUA | PROPOSED | T009 has no canonical AQUA receiving sediment-load variable; mission inclusion, outlet/reach mapping, period alignment, transport/fate and domain sign-off unresolved |

Other cross-world arrows mentioned in PR #11 remain hypotheses. They are not approved interfaces.

## 7. TERRA → AQUA sediment candidate
Producer candidate in current T009:
- T009 ID: TERRA.SEDIMENT.OUTLET_LOAD
- Quantity: mass; unit: t
- Temporal support: event or period total
- Spatial support: catchment outlet or reach
- Status: PROPOSED

Consumer variable: none currently approved in AQUA. Do not route this value into AQUA.WATER.DISCHARGE, AQUA.WATER.LEVEL or microplastic concentration; these are different physical quantities.

Before activation:
1. Add a distinct AQUA receiving sediment mass variable to T009.
2. Confirm the approved AQUA mission/model includes sediment transport.
3. Define outlet-to-reach mapping and routing/retention assumptions.
4. Align event/period start and end; do not turn event mass into kg/s without a supported duration.
5. Define uncertainty propagation and mass-balance checks.
6. Obtain domain and project-owner approval.
7. Add positive, negative, missing, stale and boundary-mismatch tests.

Until then this is an architecture candidate, not an executable interface.

## 8. Failure behavior
| Condition | Required behavior |
|---|---|
| Unknown variable ID/schema version | Reject; emit structured error |
| Unit/quantity mismatch | Reject; never guess conversion |
| Missing CRS/geometry or incompatible support | Reject or quarantine |
| Time mismatch or future timestamp | Reject/quarantine according to link policy |
| Missing value | Preserve null and missing reason; never coerce to zero |
| Stale value | Mark stale; apply link-specific maximum lag |
| Failed quality/range rule | Quarantine and report validation failure |
| Uncertainty not propagated | Mark explicitly; block dependent claims |

Errors include link ID, message ID, field/path, error code and contract version. Never silently drop records.

## 9. Versioning
Use MAJOR.MINOR.PATCH. MAJOR changes are breaking; MINOR adds backward-compatible fields or approved links; PATCH clarifies without changing meaning. Variable meaning/unit changes require a new T009 dictionary version. Runtime messages carry contract_version and dictionary_version. Consumers reject unsupported major versions.

## 10. Acceptance
- [ ] Every link traces to a mission and causal mechanism.
- [ ] Producer and consumer IDs both exist in T009 and are compatible.
- [ ] Units, quantity kinds, sign conventions and conversions are dimensionally valid.
- [ ] Time support, timezone/calendar, aggregation and lag are explicit.
- [ ] Space support, CRS, mapping and resolution are explicit.
- [ ] Provenance and uncertainty survive transformation.
- [ ] Missing, stale, out-of-domain and invalid values have deterministic behavior.
- [ ] Schema and positive/negative tests exist.
- [ ] Domain and owner decisions are recorded.
- [ ] Runtime adapter has separate implementation and integration evidence.

**Current gate result:** Documentation baseline prepared; no cross-world link is APPROVED, IMPLEMENTED or VERIFIED.
