# INFERNO — Fire, Thermal Anomalies and Burned Area Dataset Guide

**Working domain:** fire occurrence, thermal anomaly detections, burned area and fire-weather context.  
**Status:** candidate sources; confirm whether the scientific question is wildfire behavior, fire impacts or thermal extremes.

## Candidate datasets

### INFERNO-01 — NASA FIRMS (MODIS and VIIRS)

- **What it is:** satellite active-fire/thermal-anomaly detections.
- **Fields to inspect:** acquisition date/time, satellite/sensor, confidence, brightness temperature, FRP (Fire Radiative Power) where supplied, scan/track and quality flags.
- **Potential use:** map detected hotspots, show fire-event chronology and explore broad spatial patterns.
- **Limitations:** a hotspot is not a complete fire perimeter, not necessarily a confirmed wildfire, and not the same as burned area. Clouds, overpass timing, fire size and surface conditions affect detection.
- **Official source:** https://firms.modaps.eosdis.nasa.gov/
- **Catalog status:** CANDIDATE.

### INFERNO-02 — MODIS MCD64A1 Collection 6.1

- **What it is:** monthly global burned-area product at 500 m with quality information.
- **Potential use:** burned-area extent, seasonal comparisons and regional fire-impact visualization.
- **Limitations:** monthly burned-area mapping does not show a live flame front; small or short-duration burns may be missed or mapped with uncertainty. Inspect QA layers.
- **Official source:** https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MCD64A1
- **Catalog status:** CANDIDATE.

### INFERNO-03 — JRC Global Wildfire Information System (GWIS)

- **What it is:** wildfire information and country-level profile/download products, including burned-area statistics.
- **Potential use:** regional/country comparison and contextual fire statistics.
- **Limitations:** check source product, time aggregation and methodology for each download; statistics are not a substitute for event-level perimeter data.
- **Official source:** https://gwis.jrc.ec.europa.eu/apps/country.profile/downloads
- **Catalog status:** CANDIDATE.

### INFERNO-04 — ERA5 fire-weather context (shared ATMOS source)

- **What it is:** meteorological reanalysis fields that may support fire-weather context.
- **Potential use:** temperature, wind, humidity and precipitation context around fire events.
- **Limitations:** not a direct measurement of fuel moisture or local fire behavior; global grid resolution is too coarse for local fire-front dynamics.
- **Official source:** https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels
- **Catalog status:** CANDIDATE; reuse ATMOS provenance rather than creating a duplicate file record.

## Recommended combination

FIRMS gives detected hotspots; MCD64A1 gives mapped burned area; GWIS provides contextual statistics; ERA5 supplies broad weather context. These products are complementary. Do not treat active-fire points as a burned-area polygon or infer local fire spread from coarse reanalysis alone.

## Vietnam-first acquisition lead

Filter FIRMS and burned-area products to the chosen Vietnamese region and period. Compare with official forest-fire reports and local incident records where available. Record detection confidence and distinguish forest fire from other thermal anomalies.
