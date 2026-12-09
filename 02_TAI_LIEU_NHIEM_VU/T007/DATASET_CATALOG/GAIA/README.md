# GAIA — Biodiversity, Ecosystems and Habitat Dataset Guide

**Working domain:** species occurrence, habitat/land cover and vegetation structure.  
**Status:** candidate sources; confirm ecological question, taxa, ecosystem and AOI in the T006 dossier.

## Candidate datasets

### GAIA-01 — GBIF Occurrence Download

- **What it is:** records of where and when organisms were observed or otherwise recorded, contributed by museums, surveys, research projects and citizen-science programs.
- **Variables to inspect:** scientificName, taxonKey, eventDate, decimalLatitude/Longitude, coordinateUncertaintyInMeters, basisOfRecord, occurrenceStatus, datasetKey and institutionCode.
- **Potential use:** map species observations, explore reported range patterns and build biodiversity discovery interactions.
- **Vietnam/global role:** global downloads can be filtered to Vietnam and a defined taxonomic group; use a DOI-bearing download for reproducible citation.
- **Limitations:** occurrence points are not abundance, population density or complete species ranges. Sampling effort and reporting bias are substantial; coordinate uncertainty and taxonomic quality need filtering.
- **Official source:** https://www.gbif.org/occurrence/download
- **API/download documentation:** https://techdocs.gbif.org/en/data-use/api-downloads
- **Catalog status:** CANDIDATE.

### GAIA-02 — NASA GEDI L2B

- **What it is:** spaceborne lidar-derived metrics describing vertical vegetation structure and canopy properties.
- **Variables to inspect:** selected L2B canopy cover and vertical profile metrics; retain quality flags and beam/footprint metadata.
- **Potential use:** vegetation structure visualization and forest structure analysis.
- **Sampling:** approximately 25 m footprint measurements along orbital tracks; sparse samples, not a continuous 25 m wall-to-wall map.
- **Limitations:** sampling gaps, orbit/track geometry, quality flags and product version matter. Do not interpolate sparse footprints into a continuous forest surface without a documented method and uncertainty assessment.
- **Official source:** https://gedi.umd.edu/data/download/
- **Catalog status:** CANDIDATE.

### GAIA-03 — ESA WorldCover

- **What it is:** global land-cover classification raster.
- **Variables/classes:** land-cover class labels; inspect class code table and product quality/metadata.
- **Potential use:** habitat/land-cover context, ecosystem backdrop and broad change visualization.
- **Resolution:** 10 m products for 2020 (v100) and 2021 (v200).
- **Limitations:** 2020 and 2021 used different algorithm versions. Differences between the maps can reflect algorithm changes as well as actual land-cover change. A land-cover class is not a species habitat validation.
- **Official source:** https://esa-worldcover.org/en/data-access
- **Catalog status:** CANDIDATE.

## Recommended combination

Use WorldCover for continuous land-cover context, GBIF for occurrence evidence and GEDI for sampled vertical vegetation structure. They represent different observation types and spatial supports. Do not convert GBIF point density directly into animal/plant abundance.

## Vietnam-first acquisition lead

Filter GBIF records by Vietnam, taxonomic group, date and coordinate quality. Check for national biodiversity inventories and protected-area datasets for the selected AOI. No national dataset is marked approved in this catalog until its exact record, terms and metadata are reviewed.

## Before simulation

A biodiversity simulation needs more than occurrence points: define populations, habitat suitability, demographic rates, dispersal, interactions and calibration evidence. If these are not measured or sourced, register them as ASSUMPTION or use an explicitly ILLUSTRATIVE prototype.
