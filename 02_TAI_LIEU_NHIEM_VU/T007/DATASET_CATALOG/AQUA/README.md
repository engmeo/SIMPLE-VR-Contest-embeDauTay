# AQUA — Water, Hydrology and Water Quality Dataset Guide

**Working domain:** water systems, rainfall, surface hydrology, river networks and water quality.  
**Status:** candidate sources only; confirm the research question and study area in the T006 AQUA dossier.

## What the datasets describe

AQUA needs several different evidence layers. Rainfall describes atmospheric input; river discharge and runoff describe hydrological response; water-quality stations describe sampled chemical/physical conditions; terrain-derived drainage networks describe spatial connectivity. These are complementary, not interchangeable.

## Candidate datasets

### AQUA-01 — NASA GPM IMERG

- **What it is:** satellite-based precipitation estimates combining measurements from the GPM constellation and other precipitation observations.
- **Variables to inspect:** precipitation rate and/or accumulation; select the correct product field and units.
- **Potential use:** rainfall animation, event chronology, hydrological model forcing and comparison of wet/dry periods.
- **Scale:** approximately 0.1° grid (roughly 10 km) and half-hourly products; exact product/run/version must be recorded.
- **Vietnam/global role:** global context and broad Vietnam rainfall patterns.
- **Limitations:** not street-scale rainfall; satellite estimates have retrieval uncertainty, terrain/coastal effects and product latency differences. Distinguish Early, Late and Final runs.
- **Official source:** https://gpm.nasa.gov/data/directory
- **Catalog status:** CANDIDATE.

### AQUA-02 — Copernicus GloFAS Historical

- **What it is:** model-based global hydrological reanalysis/simulation product, including river discharge and other hydrological variables.
- **Variables to inspect:** river discharge, runoff, soil wetness and snow water equivalent where available in the chosen product.
- **Potential use:** basin-scale river-flow context, flood-history visualization and broad hydrological forcing/comparison.
- **Scale:** product grid around 0.05° and daily temporal support; verify exact release/version and variable.
- **Limitations:** LISFLOOD model output forced by meteorological data, not direct gauge observations. Do not label it OBSERVED. It cannot resolve urban drainage pipes or street flooding.
- **Official source:** https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical
- **Catalog status:** CANDIDATE; evidence class normally MODEL_OUTPUT.

### AQUA-03 — UNEP GEMStat / GFQA v3 open archive

- **What it is:** water-quality measurements contributed by monitoring stations and compiled into a global archive.
- **Variables to search:** dissolved oxygen (DO), pH, nitrate, phosphate, temperature, conductivity and other parameters actually present in the selected station records.
- **Potential use:** station-based water-quality evidence, historical comparison and model plausibility checks.
- **Coverage:** heterogeneous station/country/time coverage; inspect metadata and per-variable availability.
- **Limitations:** uneven sampling, different methods/units/detection limits and missing records. Not every station measures every variable. The open archive's license must be checked at record/file level; do not assume all GEMStat portal data have identical access terms.
- **Official record:** https://zenodo.org/records/18459694
- **Catalog status:** CANDIDATE; selected open archive and exact files still need review.

### AQUA-04 — HydroSHEDS

- **What it is:** hydrological terrain derivatives and vector layers such as flow direction, flow accumulation, river networks and catchments.
- **Potential use:** basin boundaries, drainage topology, upstream/downstream relationships and spatial context for water simulation.
- **Limitations:** derived spatial products, not observed water level, discharge or chemistry. Product resolution and source DEM lineage must be checked.
- **Official source:** https://www.hydrosheds.org/products
- **Catalog status:** CANDIDATE; evidence class depends on product and processing.

### AQUA-05 — Mekong River Commission Data Portal (Vietnam/regional lead)

- **What it is:** regional Mekong Basin data and information services, including hydrometeorological series, maps and flood-related information.
- **Potential use:** Vietnam/Mekong case study where the selected stations, variables and data-sharing terms match the research question.
- **Limitations:** basin coverage and access conditions vary by dataset; inspect the record-level metadata and usage terms. Do not assume every portal dataset is open for redistribution.
- **Official source:** https://www.mrcmekong.org/data-and-information-systems-and-services/
- **Catalog status:** CANDIDATE; local selection pending.

## Recommended combination

For a basin-scale case study, investigate IMERG (rainfall forcing) + GloFAS (modelled hydrological response) + HydroSHEDS (catchment topology) + MRC or GEMStat station records (independent observations where available). Do not use GloFAS as validation truth for itself. For a water-quality/eutrophication question, GEMStat variables and site-specific measurements are essential; rainfall and discharge alone cannot establish nutrient or dissolved-oxygen conditions.

## Before using in GAMA/Unity

- Choose one basin/AOI and an explicit date range.
- Check coordinate reference systems and units (e.g. precipitation rate versus accumulation; discharge units).
- Keep point stations distinct from gridded raster cells and river-line geometry.
- Preserve station identifiers, sampling dates, method and quality flags.
- Record data lineage and any interpolation/reprojection/resampling.
- Do not upscale 5–10 km products and claim street-scale precision.

## Vietnam-first acquisition lead

Start with MRC for a Mekong basin case study and inspect Vietnamese station/agency data for the selected AOI. The MRC portal is a discovery source, not proof that a particular record is downloadable or licensed for redistribution.
