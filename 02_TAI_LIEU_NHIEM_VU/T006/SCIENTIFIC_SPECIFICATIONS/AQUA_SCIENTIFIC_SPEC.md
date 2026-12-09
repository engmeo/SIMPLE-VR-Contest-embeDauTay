# AQUA — Water Pollution, Microplastics and Aquatic Ecosystems

**Spec:** AQUA-SCI-001 | **Revision:** 1.1.0 | **Status:** CONCEPT-ALIGNED BASELINE / DOMAIN REVIEW REQUIRED / NOT CALIBRATED

## Authority and scope

The Concept Note defines AQUA around water pollution, microplastics and aquatic ecosystems. This is the organizing scope. Hydrology is a supporting transport/dilution mechanism where needed; it must not displace pollution sources, contaminant fate, exposure and ecosystem condition as the central question.

This dossier is a candidate scientific baseline, not a site-calibrated water-quality model.

## Research question

How do pollution sources and interventions change contaminant loads/concentrations, microplastic exposure and aquatic ecosystem condition across a defined waterbody, and do interventions reduce pollution or merely move it downstream?

## System boundary

Declare the waterbody/catchment, upstream/downstream boundaries, water/sediment/biota matrices included, spatial units, sampling depths, time horizon and CRS. Distinguish:
- source generation and release;
- transport, mixing, settling and transformation;
- concentrations and loads;
- exposure pathways;
- ecological response and habitat condition.

Groundwater, food-web bioaccumulation, toxicology for individual species and sediment legacy effects are excluded unless a mission and data support them.

## Causal structure

Pollution source → release/load → transport and fate → concentration/exposure in water, sediment or biota → ecological pressure/response.

Rainfall, runoff and discharge may modify transport and dilution. They are not substitutes for pollutant observations. A concentration (e.g. mg/L) is not a load (e.g. kg/day); load calculation requires compatible concentration and flow over the same interval and boundary.

Microplastics require explicit particle size range, shape, polymer identification method, matrix and reporting basis. Particle counts and mass concentrations are not interchangeable.

## Candidate variables

| Variable | Meaning | Unit / semantic constraint |
|---|---|---|
| Named pollutant concentration | Concentration of a named chemical/indicator | e.g. mg/L; pollutant, matrix, method and averaging period required |
| Pollutant load | Mass transported across a named boundary over time | e.g. kg/day; flow and concentration must align |
| Received sediment mass (conditional) | Sediment mass received at a named AQUA inflow boundary over the same declared event/period | t/event or t/period; candidate interface only, not concentration/turbidity; routing and retention required before model use |
| Microplastic abundance in water | Count of particles within declared size range and method | particles/m³; size range, polymer/shape method required |
| Microplastic abundance in sediment | Count per dry sediment mass | particles/kg dry sediment; not interchangeable with water |
| Dissolved oxygen | Oxygen concentration at declared depth/time | mg/L; sampling method and depth required |
| Water temperature | Temperature at declared depth/time | °C or K; depth and time required |
| Turbidity / suspended solids | Optical turbidity or mass concentration | NTU and mg/L are different quantities |
| Aquatic habitat/ecosystem indicator | Named index or measured ecological endpoint | method, taxa, sampling effort and spatial support required |

## Modelling strategy

Use the simplest model supported by evidence:
1. Source/load accounting for each pollution source.
2. Transport/mixing/settling only where geometry, flow and boundary data support it.
3. Contaminant-specific fate models only when parameters and transformation pathways are known.
4. Ecosystem response indicators only when the selected indicator has a documented method and suitable observations.
5. Microplastic fate should not be reduced to a generic scalar pollution score. Particle size, polymer density, shape, aggregation and matrix affect transport and measurement.

Hydrological models such as rainfall-runoff or river routing may provide supporting flow fields. They do not independently model microplastic or chemical pollution.

## Interventions and evaluation

Use only actions already defined by the Concept Note missions. Scientific outcome metrics may include source load reduction, concentration at defined stations, microplastic abundance by matrix/size range, dissolved oxygen, habitat/ecological indicator and downstream transfer. Report whether the intervention reduces total release, changes transport, or shifts exposure to another compartment.

## Cross-world relationships

Candidate interfaces for T010 review:
- TERRA → AQUA: sediment/runoff only where erosion and receiving-water transport are modelled.
- ATMOS → AQUA: precipitation/temperature/evaporation as forcing, with interval and spatial alignment.
- NOVA → AQUA: stormwater/outfall/wastewater loads only if the urban mission and data include them.
- AQUA ↔ GAIA: aquatic habitat/wetland indicators only with compatible ecological definitions and spatial support.

No coupling is authorized by this dossier alone. The TERRA → AQUA event-mass endpoint is a typed candidate only; mission inclusion, boundary mapping and routing/retention require T010 review.

## Data quality, uncertainty and validation

Require method detection limits, sampling frequency, station geometry, matrix, depth, size fraction, polymer identification method, lab QA/QC, blank/contamination controls, flow rating uncertainty and temporal matching. Microplastic datasets are especially sensitive to sampling and analytical protocols. Compare like-for-like methods; do not merge incompatible particle-count datasets without harmonization.

Validate mass balance and compare predicted concentration/load/ecological indicators against independent observations where available. If no observations exist, mark the model UNCALIBRATED and outputs ILLUSTRATIVE/SCENARIO.

## Sources to evaluate (not blanket approvals)

- UNEP GEMS/Water GEMStat (station observations; inspect record-level metadata).
- Regional/national water-quality monitoring agencies.
- Peer-reviewed microplastics monitoring protocols and datasets with explicit method metadata.
- NASA GPM / hydrological products only as supporting forcing, not as pollution measurements.

Every selected product needs an exact T007 record, license review and domain review.
