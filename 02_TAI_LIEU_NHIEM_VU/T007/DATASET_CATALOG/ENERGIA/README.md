# ENERGIA — Energy Systems and Emissions Dataset Guide

**Working domain:** electricity generation, demand, capacity, renewable energy and emissions.  
**Status:** candidate sources; confirm whether the world models national energy transition, local generation or grid operation.

## Candidate datasets

### ENERGIA-01 — Ember Monthly Electricity Data

- **What it is:** monthly electricity generation, demand and emissions statistics for a broad set of geographies.
- **Variables to inspect:** generation by source/fuel, demand and emissions; inspect country coverage, revisions and definitions.
- **Potential use:** time-series animation of electricity mix and seasonal patterns.
- **Limitations:** country-level monthly statistics do not represent dispatch at each power plant or power flow through individual transmission lines.
- **Official source:** https://ember-energy.org/data/monthly-electricity-data/
- **Catalog status:** CANDIDATE.

### ENERGIA-02 — Ember Yearly Electricity Data

- **What it is:** annual electricity statistics including generation, capacity, emissions, imports and demand for a wider country set.
- **Potential use:** long-term energy transition and country comparisons.
- **Limitations:** annual aggregates hide hourly variability, congestion, reserve requirements and local reliability.
- **Official source:** https://ember-energy.org/data/yearly-electricity-data/
- **Catalog status:** CANDIDATE; confirm CC BY 4.0 attribution and exact dataset terms for selected release.

### ENERGIA-03 — IRENA Renewable Energy Statistics

- **What it is:** country/year/technology statistics for renewable electricity capacity and generation.
- **Variables to inspect:** installed capacity, generation and technology categories.
- **Potential use:** solar, wind, hydropower and other renewable deployment context.
- **Limitations:** not an operational grid model; definitions and reporting coverage vary by country/technology.
- **Official source:** https://www.irena.org/Data/Downloads/Tools
- **Catalog status:** CANDIDATE.

### ENERGIA-04 — Open Power System Data (OPSD)

- **What it is:** curated power-system datasets, with substantial European coverage.
- **Potential use:** generation by fuel, load and cross-border flow analysis where the selected package supports it.
- **Limitations:** not a Vietnam grid dataset; check source provenance, temporal resolution and license of each package.
- **Official source:** https://open-power-system-data.org/data-sources/
- **Catalog status:** CANDIDATE.

## Recommended combination

Ember provides a broad country-level electricity picture; IRENA adds renewable capacity/generation; OPSD can support more detailed European power-system examples. For Vietnam grid operation, seek national system operator and power-sector sources with suitable permissions and temporal detail.

## Before simulation

Decide whether the model is annual transition, hourly generation mix, dispatch, network flow or household energy access. These require different data. Grid simulation needs network topology, line limits, generator characteristics, demand profiles, storage and operating constraints; national statistics alone are insufficient.
