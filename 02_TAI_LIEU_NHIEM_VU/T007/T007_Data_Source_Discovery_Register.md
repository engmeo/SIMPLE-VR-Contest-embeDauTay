# T007 — Data Source Discovery Register

**Document ID:** T007-SOURCE-REG  
**Version:** 1.0.0  
**Discovery date:** 2026-12-09  
**Status:** Candidate-source inventory; no candidate below is automatically an approved project dataset.

## 1. Purpose

This register is the bridge between the T007 metadata rules and the actual data needed by the eight worlds. It records credible places to begin searching, what kind of data they may provide, and what must be checked before a specific product/download is admitted to the Data Register.

A portal or catalogue is not itself a dataset record. A source becomes a T007 dataset only after the team selects a specific product/version, geography, time range, resolution, variables, license/terms, download date, file and quality evidence.

## 2. World-to-domain mapping status

T006 currently names the eight worlds but does not define their research questions, boundaries, variables or scientific themes. The mapping below is therefore a **working hypothesis for source discovery only**, inferred from world names and common environmental domains. It must be confirmed against each world's approved T006 dossier before a candidate is assigned as an actual project source.

| World | Provisional discovery theme | Candidate source families | Assignment status |
|---|---|---|---|
| AQUA | Water, hydrology, precipitation, water quality | NASA GPM IMERG; USGS Water Data APIs; national hydrometeorological/water agencies relevant to the chosen site | PROVISIONAL — confirm problem and geography |
| GAIA | Biodiversity, species occurrence, ecosystems | GBIF occurrence data; national biodiversity inventories; protected-area/ecosystem datasets | PROVISIONAL — confirm whether biodiversity is actually in scope |
| TERRA | Soil, terrain, land cover and land surface | ISRIC SoilGrids; Copernicus DEM; ESA WorldCover | PROVISIONAL — confirm target variables and study area |
| NOVA | Urban settlements and infrastructure (repository-level description); detailed research question and boundary pending in T006 | GHSL built-up surface / population / settlement layers; OpenStreetMap vector features as a candidate | CANDIDATE — aligned with repository-level description; confirm exact T006 scope and local data needs |
| ATMOS | Atmosphere, weather, climate, air quality | Copernicus ERA5/ERA5-Land; national meteorological agency; suitable air-quality monitoring networks | PROVISIONAL — distinguish weather/climate from pollutant monitoring |
| INFERNO | Wildfire, burned area, thermal anomalies (if fire is the intended topic) | NASA FIRMS; MODIS MCD64A1 burned-area product | PROVISIONAL — confirm fire is the intended system |
| OMEGA | Materials, waste and resource cycles (repository-level world description; detailed T006 research question still pending) | World Bank What a Waste 3.0; OECD Municipal Waste; UNEP/IRP Global Material Flows; Vietnam NSO/agency waste statistics | CANDIDATE — domain aligned to repository README; define system boundary and variables in OMEGA dossier |
| ENERGIA | Energy systems and renewable electricity | IRENA renewable electricity capacity/generation statistics; national energy statistics; grid operator data | PROVISIONAL — confirm energy-system boundary |

## 3. Candidate source catalogue

### AQUA candidates

| Candidate ID | Portal / product family | Potential use | Coverage and caveats | Official entry point |
|---|---|---|---|---|
| SRC-AQUA-01 | NASA GPM IMERG | Precipitation rate/accumulation, hydrological forcing, rainfall event analysis | Multiple runs and temporal products; distinguish Early/Late/Final, units (rate vs accumulation), version and latency. Research use generally favours Final rather than near-real-time runs where latency is acceptable. | https://gpm.nasa.gov/data/imerg |
| SRC-AQUA-02 | USGS Water Data APIs | Streamflow, gage height, monitoring locations, time-series metadata and selected water-quality observations | USGS observations are geographically limited to monitored US locations; not a global water dataset and not a substitute for Vietnamese site observations. Use the modern APIs, not legacy WaterServices scheduled for decommissioning. | https://api.waterdata.usgs.gov/ |

### GAIA candidates

| Candidate ID | Portal / product family | Potential use | Coverage and caveats | Official entry point |
|---|---|---|---|---|
| SRC-GAIA-01 | GBIF occurrence data / Occurrence Download API | Species occurrence records and biodiversity distribution analysis | Occurrence records are not complete species ranges or unbiased abundance estimates. Inspect basisOfRecord, coordinate uncertainty, geospatial issues, temporal coverage, dataset citations and download DOI/key. Bulk download requires a GBIF account. | https://www.gbif.org/ and https://techdocs.gbif.org/en/data-use/api-downloads |

### TERRA candidates

| Candidate ID | Portal / product family | Potential use | Coverage and caveats | Official entry point |
|---|---|---|---|---|
| SRC-TERRA-01 | ISRIC SoilGrids | Global gridded soil properties, including pH, soil organic carbon, texture and bulk density | 250 m maps and standard depth intervals; prediction uncertainty is provided. The REST API is currently reported as temporarily paused / beta; use the documented alternative access methods and record product version. The source page states CC BY 4.0 for SoilGrids maps; verify the exact product terms. | https://isric.org/explore/soilgrids/ |
| SRC-TERRA-02 | Copernicus DEM | Digital Surface Model for terrain/context analysis | GLO-30 and GLO-90 have different access conditions; DSM includes buildings, infrastructure and vegetation, so do not treat it as bare-earth elevation without checking product semantics. | https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM |
| SRC-TERRA-03 | ESA WorldCover | Global land-cover classification and land-cover context | 2020 v100 and 2021 v200 use different algorithm versions; apparent change between them can include algorithm effects. Product downloads and use terms must be checked at the selected product page. | https://esa-worldcover.org/en/data-access |


### NOVA candidate (strictly provisional)

T002 uses urban development in NOVA as an **illustrative example**, not as an approved scientific definition or a finalized learning objective. It is therefore reasonable to record one discovery lead without treating the world theme as settled:

| Candidate ID | Portal / product family | Potential use | Coverage and caveats | Official entry point |
|---|---|---|---|---|
| SRC-NOVA-01 | European Commission Joint Research Centre — Global Human Settlement Layer (GHSL), especially GHS-BUILT-S, GHS-POP and GHS-SMOD | If NOVA is confirmed to cover urbanization/built environment: built-up surface, population grid and settlement classification | Product versions/epochs/resolutions/CRS differ. GHS products include estimates and derived classifications; inspect each datasheet and methodology. Reuse requires acknowledgment; verify exact terms for the selected product. This is a candidate source family, not a selected dataset. | https://human-settlement.emergency.copernicus.eu/datasets.php |

### ATMOS candidates

| Candidate ID | Portal / product family | Potential use | Coverage and caveats | Official entry point |
|---|---|---|---|---|
| SRC-ATMOS-01 | Copernicus Climate Data Store — ERA5 | Historical atmospheric reanalysis, hourly meteorological variables, climate context | ERA5 is a reanalysis, not a direct observation at every grid cell. It is provided on a regular 0.25° grid for atmospheric parameters and includes uncertainty estimates; inspect variable, level, time, grid and product version. | https://climate.copernicus.eu/climate-reanalysis |

### INFERNO candidates

| Candidate ID | Portal / product family | Potential use | Coverage and caveats |
|---|---|---|---|
| SRC-INFERNO-01 | NASA FIRMS | Active fire / thermal anomaly detections from MODIS and VIIRS | A hotspot detection is not identical to a confirmed wildfire perimeter or burned area. NRT data may be replaced by standard science-quality data; record sensor, processing level, acquisition time, confidence and product type. | https://firms.modaps.eosdis.nasa.gov/ |
| SRC-INFERNO-02 | MODIS MCD64A1 Collection 6.1 | Monthly global burned-area mapping at 500 m with quality information | Burned-area product, not active-fire detection. Use Collection 6.1 rather than decommissioned V6; inspect quality layers and limitations for small burns. | https://ladsweb.modaps.eosdis.nasa.gov/missions-and-measurements/products/MCD64A1/ |

### ENERGIA candidates

| Candidate ID | Portal / product family | Potential use | Coverage and caveats |
|---|---|---|---|
| SRC-ENERGIA-01 | IRENA renewable electricity statistics | Renewable electricity capacity and generation by country, year and technology | Global country/area coverage and data from 2000 onward are described by IRENA's download tool. Statistics are not a complete representation of grid dispatch, reliability, costs or local access. | https://www.irena.org/Data/Downloads/Tools |

### OMEGA candidates — materials, waste and resource cycles

The repository-level README describes OMEGA as “Vật liệu, chất thải và chu trình tài nguyên”. This is sufficient to discover relevant source families, but not to claim that the detailed scientific question, system boundary or variables have been approved in T006.

| Candidate ID | Portal / product family | Potential use | Coverage and caveats | Official entry point |
|---|---|---|---|---|
| SRC-OMEGA-01 | World Bank What a Waste 3.0 / What a Waste Global Database | Country-level municipal solid waste generation, composition and treatment context | Country aggregates and projections must be distinguished from observations; inspect exact fields, reference years, codebook and CC BY 4.0 attribution for selected asset. Not facility-level data. | https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database |
| SRC-OMEGA-02 | OECD Municipal Waste: Generation and Treatment | Waste generation and treatment/disposal time series | Country definitions and coverage differ; municipal waste excludes some industrial, construction and sewage streams. OECD Data Explorer exposes an SDMX API. | https://data-explorer.oecd.org/vis?bp=true&df%5Bag%5D=OECD.ENV.EPI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_MUNW%40DF_MUNW&df%5Bvs%5D=1.0 |
| SRC-OMEGA-03 | UNEP International Resource Panel Global Material Flows / materialflows.net | Domestic extraction, material consumption/footprint and national material-flow context | Macro-level national accounts, not local product/waste flows. Recent years may be estimates; inspect methodology and exact download terms. | https://www.materialflows.net/ |
| SRC-OMEGA-04 | Vietnam NSO PX-Web table E14.93 — Disposing solid waste and waste water by types of urban areas | Vietnam statistical context by urban-area type and year | Table metadata currently says “Official statistics: No”; verify definitions, dimensions, completeness and source notes before treating values as official observations. | https://pxweb.nso.gov.vn/pxweb/en/Health%2C%20Culture%2C%20Sport%20and%20Living%20standard/Health%2C%20Culture%2C%20Sport%20and%20Living%20standard/E14.93.px/ |
| SRC-OMEGA-05 | Vietnam environmental agency reports / National Statistics Office yearbooks | Documentary evidence and discovery of local data owners | Reports are not automatically machine-readable datasets; preserve exact table/page, reference year, scope and method. | https://vea.mae.gov.vn/ ; https://www.nso.gov.vn/en/statistic-book/ |

NOVA source discovery is aligned with the repository-level urban settlements/infrastructure description, while detailed T006 questions and boundaries remain pending. See the [NOVA Dataset Guide](DATASET_CATALOG/NOVA/README.md). OMEGA source discovery is aligned with the repository-level materials/waste/resource-cycle description; see the [OMEGA Dataset Guide](DATASET_CATALOG/OMEGA/README.md) for variable distinctions and mass-balance cautions.

## 4. Required admission workflow for each selected dataset

1. **Confirm world scope:** approved research question, system boundary, geography, time range and variables in the relevant T006 dossier.
2. **Select a product, not just a portal:** product name, collection/version, variable(s), spatial and temporal resolution, coverage, units and processing level.
3. **Inspect the original documentation:** product guide, methodology, quality flags, known limitations, update policy and citation instructions.
4. **Check access and legal terms:** exact license/terms for the selected product and its components; save a link or snapshot of the terms. Do not infer license from a portal's general statement.
5. **Retrieve and freeze evidence:** download date, file version, source URL/DOI, file name, checksum SHA-256 and canonical storage path.
6. **Assess fitness for use:** geographic/temporal representativeness, resolution, completeness, bias, quality flags, unit/CRS, uncertainty and compatibility with the model.
7. **Create T007 record:** assign Data ID; record evidence class; include parent IDs and processing steps for derived products.
8. **Review:** data owner and a separate reviewer sign off. Legal/license concerns are escalated rather than self-approved.
9. **Connect downstream:** reference Data IDs from T006 Data Inventory, T009 variable definitions and T010 cross-world contracts.

## 5. Dataset admission status

Use these statuses in the source discovery workflow:

- **CANDIDATE:** credible source/product family found; not yet selected.
- **SELECTED_PENDING_REVIEW:** a specific product/version has been chosen; metadata/legal/quality review remains.
- **APPROVED_FOR_SPECIFIED_USE:** review evidence exists for a defined world, region, period, variables and use.
- **REJECTED:** not fit or not permitted for the intended use; record reason.
- **SUPERSEDED:** replaced by a newer or more suitable product; retain lineage.

Approval is scoped. A dataset approved for one variable, geography, time period or visualization is not automatically approved for a different model or scientific conclusion.

## 6. Minimum source review record

For each selected dataset, retain:

- Data ID and Candidate ID;
- exact product name, collection/version and provider;
- source URL/DOI and product documentation URL;
- downloaded/accessed date and file checksum;
- publisher, citation and attribution text;
- exact license/terms URL and legal-review status;
- geography, time period, spatial/temporal resolution, CRS and units;
- quality flags, known biases, missing-data treatment and representativeness;
- uncertainty components, reported method/value or explicit NOT_REPORTED / NOT_ASSESSED;
- transformations, parent Data IDs and processing software/version;
- owner, reviewer, review date, evidence path and permitted use.

## 7. Known discovery limitations on 2026-12-09

- SoilGrids currently reports its REST API as temporarily paused and beta; use alternate documented access rather than designing a production pipeline around that endpoint.
- USGS modern Water Data APIs are the preferred path; legacy WaterServices are scheduled for decommissioning in 2027.
- NASA FIRMS near-real-time and standard science-quality fire products have different latency/quality status.
- MODIS MCD64A1 V6 is decommissioned; use Collection 6.1.
- Copernicus DEM GLO-30 and GLO-90 access conditions differ.
- ESA WorldCover 2020 and 2021 were generated with different algorithm versions; do not interpret their raw difference as pure land-cover change.
- ERA5 is reanalysis; do not label grid values as direct station observations.
- GBIF occurrence records have sampling and reporting biases; do not interpret point density as abundance without a defensible method.
- IRENA country-level capacity/generation statistics cannot by themselves support grid-level dispatch or reliability claims.
- World Bank/OECD municipal-waste aggregates and UNEP/IRP national material-flow accounts describe different system boundaries; do not combine them into a single mass balance without explicit definitions and reconciliation.
- The Vietnam NSO PX-Web E14.93 table metadata indicates “Official statistics: No”; inspect its metadata before use as official evidence.
- GHSL/OSM in the NOVA shortlist are aligned with the repository-level urban/built-environment description, but detailed T006 questions, boundaries and variables still require confirmation.

## 8. Evidence references

- NASA GPM IMERG: https://gpm.nasa.gov/data/imerg
- USGS Water Data APIs: https://api.waterdata.usgs.gov/
- GBIF download API: https://techdocs.gbif.org/en/data-use/api-downloads
- SoilGrids: https://isric.org/explore/soilgrids/
- Copernicus DEM: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- ESA WorldCover: https://esa-worldcover.org/en/data-access
- Copernicus ERA5: https://climate.copernicus.eu/climate-reanalysis
- NASA FIRMS: https://firms.modaps.eosdis.nasa.gov/
- MODIS MCD64A1: https://ladsweb.modaps.eosdis.nasa.gov/missions-and-measurements/products/MCD64A1/
- IRENA download tools: https://www.irena.org/Data/Downloads/Tools
- World Bank What a Waste Global Database: https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database
- OECD Municipal Waste: https://data-explorer.oecd.org/vis?bp=true&df%5Bag%5D=OECD.ENV.EPI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_MUNW%40DF_MUNW&df%5Bvs%5D=1.0
- UNEP/IRP material flows: https://www.materialflows.net/
- Vietnam NSO PX-Web E14.93: https://pxweb.nso.gov.vn/pxweb/en/Health%2C%20Culture%2C%20Sport%20and%20Living%20standard/Health%2C%20Culture%2C%20Sport%20and%20Living%20standard/E14.93.px/
- European Commission JRC GHSL datasets: https://human-settlement.emergency.copernicus.eu/datasets.php

**Final warning:** This document is a discovery shortlist, not a completed dataset inventory. Do not create OBSERVED records from these portal links alone.
