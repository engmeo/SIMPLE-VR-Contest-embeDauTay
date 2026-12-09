# ATMOS — Weather, Climate and Air Quality Dataset Guide

**Working domain:** atmospheric state, meteorology, climate and pollutant concentrations.  
**Status:** candidate sources; define whether the world focuses on weather/climate, air pollution or both.

## Candidate datasets

### ATMOS-01 — Copernicus ERA5

- **What it is:** global atmospheric reanalysis combining model output with assimilated observations.
- **Variables to inspect:** 2 m temperature, precipitation, wind components, surface pressure, humidity and other selected fields.
- **Potential use:** historical weather context, boundary/forcing data and global atmospheric visualization.
- **Scale:** hourly time steps; atmospheric single-level grid around 0.25° (roughly 25 km); product-specific details vary.
- **Limitations:** reanalysis is not a direct station observation at every grid cell. Grid scale cannot resolve street/building microclimates.
- **Official source:** https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels
- **Catalog status:** CANDIDATE; evidence class MODEL_OUTPUT/REANALYSIS, not OBSERVED.

### ATMOS-02 — Copernicus CAMS Global Reanalysis EAC4

- **What it is:** global atmospheric composition reanalysis.
- **Variables to inspect:** selected gas/aerosol species, particulate matter-related fields and quality/metadata as documented by the product.
- **Potential use:** broad-scale pollutant transport and atmospheric composition context.
- **Temporal support:** 3-hourly product; inspect selected version and spatial resolution in the product documentation.
- **Limitations:** model/reanalysis product; not equivalent to surface monitor readings at a particular street or neighborhood.
- **Official source:** https://ads.atmosphere.copernicus.eu/datasets/cams-global-reanalysis-eac4
- **Catalog status:** CANDIDATE.

### ATMOS-03 — OpenAQ

- **What it is:** API and data platform aggregating publicly contributed air-quality measurements from monitoring sources.
- **Variables to inspect:** PM2.5, PM10, NO2, SO2, CO, O3 and black carbon where present; retain sensor/monitor metadata, units and timestamps.
- **Potential use:** station observations for local comparison and public-facing air-quality visualization.
- **Limitations:** coverage is incomplete and depends on contributing sources. Check provider, instrument, measurement method, unit, averaging period, calibration and applicable terms.
- **Official source:** https://docs.openaq.org/about/about
- **Catalog status:** CANDIDATE.

## Recommended combination

ERA5 for meteorological context, CAMS for broad atmospheric composition and OpenAQ for available ground-monitor evidence. They have different spatial supports and evidence classes. Do not validate CAMS against ERA5 as if they were independent surface observations.

## Vietnam-first acquisition lead

Inspect OpenAQ coverage and original Vietnamese monitoring-agency records for the chosen city/stations. Confirm whether station coordinates, time coverage, units and instrument metadata are available. A national or city average should not be presented as a local street concentration.

## Before simulation

Specify averaging period (instantaneous/hourly/daily), pollutant units, station siting, missing-data policy, wind/temperature boundary conditions and uncertainty. Building-scale dispersion needs local emissions, meteorology and geometry beyond these global products.
