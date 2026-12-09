# T009 — World State Envelope (semantic contract)

**Status:** DRAFT. This defines semantic minimums; T110 creates machine-enforced runtime schemas.

## Snapshot identity

| Field | Meaning | Rule |
|---|---|---|
| world_id | One of eight World Modules | Required |
| world_state_id | Stable snapshot/entity identifier | Required |
| scenario_id | Scenario branch being evaluated | Required |
| run_id | One execution/evaluation run | Required when model output exists |
| dictionary_version | T009 dictionary version | Required |
| model_id / model_version | Model/configuration identity | Required for model-produced values |
| simulation_time | Time represented by the state | Separate from wall-clock time |
| generated_at | Wall-clock creation timestamp | ISO 8601 with timezone |
| spatial_domain | AOI/boundary/support reference | Required for spatial state |

## Variable value record

Each record references one canonical variable_id and carries value (or explicit null), unit, temporal_support, spatial_support, T007 evidence_class, data_ids, assumption_ids, uncertainty, quality_status, missing_reason when null, and lineage for derived/model-produced values.

## Input, state and output

- Input: external forcing, boundary condition, observation, initial condition or intervention parameter.
- State: condition of the represented system at stated time and support.
- Output: result produced by model/calculation with model/run identity.

An output becoming another model's input does not authorize a connection. T010 must approve causal basis and mapping.

## Time

Do not assume all modules share a timestep. Distinguish instant, interval mean, interval sum, event total, period statistic and scenario/climatology period. A monthly sum cannot silently become an hourly rate; daily mean is not an instantaneous measurement. T010 defines aggregation and synchronization.

## Space

Identify support and spatial reference. Where applicable carry CRS/EPSG, axis order, vertical datum, resolution, geometry/layer reference and aggregation method. Coordinates are not automatically metres; lat/lon requires a declared transformation before local metric use.

## Null and quality

- Null means unavailable and requires missing_reason.
- Zero is a real value, never a missing sentinel.
- Keep NOT_REPORTED, NOT_ASSESSED and NOT_APPLICABLE distinct.
- Stale values retain timestamp/source age.
- Structural validity is not scientific validity.

## Responsibility split

| Task | Owns |
|---|---|
| T007 | Data IDs, evidence, source, license, provenance, assumptions, uncertainty |
| T009 | Canonical variable identity, meaning, type, unit, range, temporal/spatial semantics, dictionary version |
| T010 | Producer/consumer, causal mapping, conversions, spatial mapping, timestep alignment, rejection rules |
| T110 | Runtime JSON Schema for state, event, intervention and cross-world messages |
| T111–T113 | Runtime ingestion, WebSocket and cross-world adapters |
