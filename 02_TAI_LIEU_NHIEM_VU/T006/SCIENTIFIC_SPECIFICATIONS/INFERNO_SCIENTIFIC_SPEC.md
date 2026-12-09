# INFERNO — THE CHANGING CLIMATE

**Spec:** INFERNO-SCI-001 | **Revision:** 1.1.0 | **Status:** CONCEPT-ALIGNED BASELINE / DOMAIN REVIEW REQUIRED / NOT CALIBRATED

## Authority and scope

The Concept Note is authoritative for the world's theme and gameplay. INFERNO is **THE CHANGING CLIMATE**: climate change, changing temperature, drought, ice melt and long-term climate scenarios. This specification replaces the prior wildfire/fire-spread framing. Wildfire may appear only as a secondary climate-related impact if a mission explicitly requires it; it is not the world's organizing model.

This document defines a candidate scientific baseline, not a validated forecast or an approved local climate model.

## Research question

How do alternative climate-forcing and adaptation pathways change long-term temperature, drought exposure and cryosphere-related indicators over a declared region and time horizon, and what trade-offs do interventions create for people and connected ecosystems?

## System boundary

- Spatial: named region/grid/administrative or ecological boundary with declared CRS and resolution.
- Temporal: historical baseline, present reference period and scenario horizons; exact periods must be chosen per source/model.
- Climate variables: near-surface air temperature, precipitation, temperature anomaly, drought indicator and (only where relevant) glacier/ice mass or area indicators.
- External drivers: emissions/concentration pathway, land-use assumptions, model boundary conditions and scenario definitions.
- Impacts: exposure/vulnerability indicators only where the project has defensible data and an explicit mission mapping.

Do not mix weather forecasts (days), seasonal outlooks and climate projections (multi-decadal) as interchangeable time scales.

## Causal structure

Emissions/forcing pathway → radiative forcing → regional climate response → temperature/precipitation change → drought and cryosphere response → exposure/ecosystem/water impacts.

This is a conceptual causal chain. Each quantitative edge requires a named model/source, spatial and temporal support, uncertainty description and validation evidence. Temperature increase does not mechanically imply the same drought response in every region.

## Candidate variables

| Variable | Meaning | Unit / semantic constraint |
|---|---|---|
| Mean near-surface air temperature | Mean over a declared interval and height | K or °C; distinguish absolute temperature from anomaly |
| Temperature anomaly | Difference from named reference climatology | K or °C difference; baseline required |
| Precipitation | Accumulated precipitation over a stated interval | mm/interval; not precipitation rate |
| Drought indicator | Named index such as SPI/SPEI or another justified method | Index is method- and accumulation-period-specific |
| Ice mass/area change | Change for named glacier/ice body and period | kg or km²; sign convention and observation/model method required |
| Scenario forcing | Named pathway and version | Categorical identifier; never an unlabelled scalar |

## Modelling strategy

1. Use authoritative climate projection products appropriate to the region and scenario; record model ensemble, scenario, baseline, bias-correction/downscaling method and resolution.
2. Compare multiple models or ensemble spread where possible. A single model run is not a probability distribution.
3. Calculate drought indices only with the specified input variables, reference period and accumulation window.
4. Treat cryosphere indicators as optional and region-dependent; do not fabricate ice-melt values where the selected region/data do not support them.
5. Use simplified illustrative scenarios only when clearly labelled ILLUSTRATIVE and never presented as calibrated prediction.

## Intervention and evaluation mapping

Potential interventions must be selected from the Concept Note missions. Candidate categories include mitigation pathways and adaptation/resilience actions only where those actions are present in the approved mission design. Evaluation should distinguish:
- climate-state change (e.g. anomaly, precipitation, drought index);
- exposure and vulnerability (with source and population boundary);
- intervention cost/feasibility (if the game models it);
- uncertainty and trade-offs across linked worlds.

Do not invent new player actions or turn INFERNO into a wildfire-management simulator.

## Cross-world relationships

Potential data relationships require T010 approval:
- ATMOS → INFERNO: historical meteorological observations or climate-model forcing, with explicit weather-vs-climate semantics.
- INFERNO → AQUA: precipitation/drought/temperature scenario variables only where hydrological response is modelled.
- INFERNO → GAIA: climate suitability or habitat stress only with ecological model/source support.
- INFERNO → ENERGIA: heating/cooling demand or energy-system exposure only if represented by an approved mission/model.

These are candidate interfaces, not automatically enabled couplings.

## Data quality, uncertainty and validation

Record model institution/version, scenario, ensemble member, baseline, temporal aggregation, grid resolution, CRS, bias correction, downscaling, missingness and uncertainty. Validate historical hindcasts against observations where feasible. Report model spread and limitations. Do not claim calibration merely because a visualization looks plausible.

## Safety and communication

Label projections as scenarios, not deterministic predictions. Display the time horizon and baseline. Do not provide operational disaster warnings or personal safety advice from an unvalidated prototype.

## Sources to evaluate (not blanket approvals)

- IPCC AR6 assessment products and scenario documentation.
- Copernicus Climate Data Store / CMIP-derived products where licensing and product metadata are checked.
- National meteorological and hydrological services for local observations, subject to access and terms.

Each selected product requires a T007 record and product-specific legal/scientific review.
