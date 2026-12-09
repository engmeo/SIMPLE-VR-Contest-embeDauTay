# T110 — Runtime JSON Schema Catalog

**Version:** 1.0.0 | **Status:** SCHEMA BASELINE IMPLEMENTED / RUNTIME ADAPTERS NOT IMPLEMENTED

## Delivered schemas
| Schema | Purpose | Message type |
|---|---|---|
| schemas/common-envelope.schema.json | Common identity, session, world, clock, sequence, spatial reference | Shared |
| schemas/world-state.schema.json | Versioned World State snapshot and variable records | world_state |
| schemas/domain-event.schema.json | Domain event with causation and affected entities | domain_event |
| schemas/intervention.schema.json | Intervention request and result lifecycle | intervention_request / intervention_result |
| schemas/cross-world-message.schema.json | T010-authorized cross-world data transfer envelope | cross_world |
| schemas/session-control.schema.json | Handshake, readiness, heartbeat, acknowledgement and snapshot request | session_* / heartbeat / acknowledgement |
| schemas/error-response.schema.json | Deterministic machine-readable errors | error_response |

## Contract rules
- JSON Schema Draft 2020-12.
- Every message has schema_version, message_id, session_id, world_id, message_type, simulation_time, generated_at, sequence and payload.
- Simulation time is separate from wall-clock generated_at.
- Variable records retain unit, temporal/spatial support, evidence class, data/assumption IDs, uncertainty and quality.
- Null is not zero. A null World State value requires missing_reason.
- Cross-world payload must retain T010 link ID/version, producer/consumer, variable ID, unit, temporal/spatial mapping and provenance.
- Schema validation checks structure only. T009 domain status, T010 approval, allowed units/ranges, causal validity and model semantics require additional runtime policy checks.

## Responsibility boundaries
T009 owns canonical variable meaning/type/unit. T010 owns approved transfer semantics. T110 owns runtime message shape/version. T111–T113 own ingestion, transport and adapters.

## Verification
Run `python -m pip install -r requirements.txt`, then `python validate_t110_schemas.py` and `python -m unittest -v`. CI validates schema syntax, local references, valid fixtures and selected invalid payloads.

## Explicitly not claimed
No live GAMA/Unity/WebPlatform adapter, no deployed runtime, no performance/security/recovery acceptance and no scientific approval are claimed.
