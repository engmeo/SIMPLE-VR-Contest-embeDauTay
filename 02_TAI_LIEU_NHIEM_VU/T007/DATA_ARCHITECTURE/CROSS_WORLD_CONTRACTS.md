# Cross-world Data Contracts — T010 interface baseline

**Version:** 1.0.0 | **Status:** PROPOSED; T009/T010 approval pending.

## Contract envelope
Every payload must include schema_version, message_id, scenario_id, run_id, producer_world, consumer_world, model_id/version, variable_id/name, quantity_kind, value, unit, spatial_support, geometry reference, CRS/vertical datum, time_start/end/support/timezone, evidence_class, data_id(s), assumption_id(s), uncertainty, generated_at, source_age/staleness, quality_status and transformation lineage.

Missing is explicit null + missing_reason, never 0. Stale data carries age. Consumers reject unknown schema versions and incompatible units.

## Candidate interfaces

| Producer → Consumer | Data/mechanism | Required semantics | State |
|---|---|---|---|
| TERRA → AQUA | runoff, sediment delivery | event/period, depth vs volume, outlet/reach, routing | PROPOSED |
| ATMOS → AQUA | precipitation, air temperature, wind | accumulation interval, station/grid, aggregation | PROPOSED |
| NOVA → AQUA | stormwater/outfall/wastewater load | outlet ID, hydrograph, load vs concentration | PROPOSED |
| AQUA → GAIA | water availability/wetland condition | habitat unit, season, ecological evidence | PROPOSED |
| GAIA → AQUA | vegetation/wetland retention | class, process factor, calibration | PROPOSED |
| TERRA → GAIA | soil, terrain, moisture | depth, slope units, uncertainty | PROPOSED |
| ATMOS → GAIA | temperature/precipitation/drought | period, downscaling and lag | PROPOSED |
| INFERNO → GAIA | burn severity/recurrence | hotspot vs burned area, severity scale/date | PROPOSED |
| ATMOS → INFERNO | fire weather | FWI version, wind, humidity, fuel moisture | PROPOSED |
| GAIA → INFERNO | fuel type/continuity | fuel model, season, resolution | PROPOSED |
| INFERNO → ATMOS | fire emissions | species, emission factor, FRP/area, plume height | PROPOSED |
| INFERNO → TERRA | burn severity/cover loss | severity, cover recovery, rainfall period | PROPOSED |
| TERRA → NOVA | elevation/slope/infiltration | vertical datum, DSM/DTM, urban scale | PROPOSED |
| ATMOS → NOVA | rainfall/heat/wind | local downscaling, event time, air vs surface temperature | PROPOSED |
| NOVA → ATMOS | traffic/building activity emissions | inventory, fleet/fuel, time profile | PROPOSED |
| NOVA → ENERGIA | building/transport demand | load profile, kW/MWh, timezone | PROPOSED |
| ENERGIA → ATMOS | generation emissions | pollutant, factor boundary, source profile | PROPOSED |
| NOVA → OMEGA | population/activity/waste generation | waste scope, kg/person/day, coverage | PROPOSED |
| OMEGA → ENERGIA | waste-to-energy/facility demand | input mass, LHV/moisture, efficiency, net/gross | PROPOSED |
| OMEGA → ATMOS | facility emissions | species, process, controls, stack parameters | PROPOSED |
| OMEGA → TERRA | landfill/stockpile footprint | material class, land area, leachate if modeled | PROPOSED |
| OMEGA → AQUA | leachate/wastewater load | pollutant, concentration/load, treatment/outfall | PROPOSED |

## Rules
1. One semantic quantity per field; avoid overloaded value/quality/risk.
2. Keep mass, volume, concentration, rate and stock distinct.
3. Every transformation records parent Data IDs and algorithm/version.
4. Spatial joins declare CRS, resolution, weighting and boundary handling.
5. Temporal aggregation declares sum/mean/max/instant and interval semantics.
6. Consumers validate units and support; never silently coerce incompatible data.
7. Uncertainty and assumptions propagate across world boundaries.
8. Feedback loops need explicit timestep/orchestration to avoid circular execution.
9. Contracts are versioned and compatibility reviewed.
10. UI labels evidence class.

## Initial coupled slice
Recommended order: ATMOS rainfall → TERRA forcing; TERRA soil/terrain/cover → runoff/sediment; TERRA outputs → AQUA inflow/sediment; AQUA computes water state; NOVA stormwater can later add urban hydrograph; GAIA receives water/habitat state only after ecology mapping. This follows the agreed TERRA → AQUA priority; do not implement all links at once.

IDs above are interface IDs, not canonical T009 Variable IDs. No API endpoint, GAMA species, WebSocket message or Unity component is claimed to exist. Arrows do not imply causal magnitude. T110 JSON Schema, T111 ingestion adapter, T112 WebSocket and T113 cross-world adapter remain future implementation/verification.
