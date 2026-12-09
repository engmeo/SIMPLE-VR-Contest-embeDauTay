# TERRA — Soil, Terrain and Land Surface Dataset Guide

**Working domain:** soil properties, elevation/terrain, drainage context and land cover.  
**Status:** candidate sources; select the geomorphological/soil question and AOI before acquisition.

## Candidate datasets

### TERRA-01 — ISRIC SoilGrids

- **What it is:** global machine-learning predictions of soil properties at 250 m, for multiple standard depth intervals.
- **Variables to inspect:** pH, soil organic carbon, sand/silt/clay fractions, bulk density and other available properties.
- **Potential use:** soil-property maps, broad soil-water/land-surface context and initialization of exploratory models.
- **Uncertainty:** SoilGrids provides prediction uncertainty information; preserve it where available.
- **Limitations:** modeled predictions, not direct measurements at every pixel. Reported model performance varies by property and depth. A 250 m pixel is not a guarantee of 250 m accuracy. Check the current download route because the REST API has been reported as paused/beta.
- **Official source:** https://isric.org/explore/soilgrids/
- **Catalog status:** CANDIDATE.

### TERRA-02 — Copernicus DEM

- **What it is:** digital surface model (DSM) elevation product, including surface features such as buildings and vegetation.
- **Potential use:** terrain backdrop, broad elevation and slope analysis, landscape rendering.
- **Products:** GLO-30 and GLO-90; inspect product version, coverage and access terms.
- **Limitations:** DSM is not automatically bare-earth terrain. It may be unsuitable for hydrological flow modelling or ground elevation without correction/validation.
- **Official source:** https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- **Catalog status:** CANDIDATE.

### TERRA-03 — HydroSHEDS

- **What it is:** derived hydrographic layers and terrain-based drainage products.
- **Potential use:** catchments, flow direction/accumulation and river-network context.
- **Limitations:** derived product lineage and scale must match the selected study area; not a substitute for a high-resolution local terrain survey.
- **Official source:** https://www.hydrosheds.org/products
- **Catalog status:** CANDIDATE.

### TERRA-04 — ESA WorldCover

- **What it is:** 10 m global land-cover classes for 2020 and 2021.
- **Potential use:** surface-class context for terrain/soil interpretation and land-cover visualization.
- **Limitations:** classification is not a soil map; 2020/2021 algorithm versions differ.
- **Official source:** https://esa-worldcover.org/en/data-access
- **Catalog status:** CANDIDATE.

## Recommended combination

Use Copernicus DEM for broad surface geometry, SoilGrids for modeled soil properties, WorldCover for land-cover classes and HydroSHEDS for drainage topology. Preserve each product's spatial support and uncertainty. Do not merge them into one generic “terrain truth” layer.

## Vietnam-first acquisition lead

Select an AOI first (e.g. a watershed or a specific landscape), then compare the global products with Vietnamese topographic, geological, soil-survey and land-use sources from the responsible agencies. Local survey products may have access restrictions or incompatible scales; record exact source metadata rather than assuming open availability.

## Before GAMA/Unity

Document horizontal/vertical CRS, vertical datum, units, nodata, cell size, resampling method and whether the surface is DSM or bare-earth DTM. For simulation, test slope/flow sensitivity to DEM choice and compare with local reference data if available.
