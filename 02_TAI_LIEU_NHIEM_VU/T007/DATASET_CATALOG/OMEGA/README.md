# OMEGA — Materials, Waste and Resource Cycles Dataset Guide

**Working domain:** material extraction/use, material flows, municipal waste generation and treatment, recycling/recovery and circular-resource pathways. This matches the current repository-level world description: “Vật liệu, chất thải và chu trình tài nguyên”.

**Status:** candidate sources. This domain-level alignment does not replace a complete T006 OMEGA scientific dossier.

## Why OMEGA needs multiple datasets

A circular-resource system is not described by one “waste” number. At minimum, distinguish:
1. **Material input:** extraction, imports and materials entering an economy.
2. **Material use/stock:** materials consumed or accumulated in products and infrastructure.
3. **Waste generation:** material leaving a product/use phase.
4. **Treatment pathway:** reuse, recycling, composting, energy recovery, incineration and landfill.
5. **Environmental pressure:** emissions, land use, leakage and extraction impacts.

Mass balance must be respected. Waste generated, waste collected, waste treated and recycled output are not the same quantity.

## Candidate datasets

### OMEGA-01 — World Bank What a Waste 3.0 / What a Waste Global Database

- **What it is:** country-level municipal solid waste data and supporting codebook/report resources.
- **Variables to inspect:** waste generation, composition, collection coverage, treatment/disposal pathways and projections where available in the selected release.
- **Potential use:** global comparison, waste-system overview, scenario visualization and initial Vietnam country context if the country record is present and suitable.
- **Coverage:** country-level dataset with historical data and projections through 2050 in the catalog metadata; inspect individual field years and whether values are observed, estimated or projected.
- **License:** World Bank Data Catalog lists CC BY 4.0 for the dataset; confirm the exact downloaded asset and attribution.
- **Limitations:** country-level estimates cannot describe a specific city, district, landfill or facility. Projections are not observations. Do not mix estimates and measured values without evidence labels.
- **Official source:** https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database
- **Catalog status:** CANDIDATE.

### OMEGA-02 — OECD Municipal Waste: Generation and Treatment

- **What it is:** country-level time series for municipal waste generation and treatment/disposal methods.
- **Variables to inspect:** total municipal waste, recycling, composting, landfill, incineration with/without energy recovery and other treatment categories; inspect measure/unit and reporting flags.
- **Potential use:** compare waste-treatment pathways and time trends across countries.
- **Coverage:** international dataset; OECD data are collected through OECD/Eurostat processes and non-OECD data may use UNSD/UNEP country files. Coverage is not uniform.
- **Limitations:** municipal waste has a defined scope and excludes some industrial, construction and sewage wastes. Country definitions and reporting completeness can differ. Not facility-level operational data.
- **Official source:** https://data-explorer.oecd.org/vis?bp=true&df%5Bag%5D=OECD.ENV.EPI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_MUNW%40DF_MUNW&df%5Bvs%5D=1.0
- **API:** OECD SDMX API; use the dataflow structure and query builder linked from the Data Explorer page.
- **Catalog status:** CANDIDATE.

### OMEGA-03 — UNEP International Resource Panel (IRP) Global Material Flows Database

- **What it is:** national material-flow accounts describing extraction, trade-related material flows and material consumption/footprints across material categories.
- **Variables to inspect:** domestic extraction, imports/exports in raw-material equivalents, domestic material consumption and material footprint by biomass, fossil fuels, metal ores and non-metallic minerals.
- **Potential use:** global material demand, resource dependency and long-run material-cycle context.
- **Coverage:** the materialflows.net portal reports more than 200 countries, 1970–2024 and 300+ materials aggregated into 13 categories; 2022–2024 values are estimated using economic proxies.
- **Limitations:** macroeconomic national accounts do not track an individual product or local waste stream. Material footprint methods have limitations and may not account for unused extraction residues. Recent years may be estimates.
- **Official/maintained portal:** https://www.materialflows.net/
- **UNEP SDG explanation:** https://sdgs.unep.org/article/2a2-material-footprint-or-raw-material-consumption
- **Catalog status:** CANDIDATE.

### OMEGA-04 — Vietnam National Statistics Office PX-Web: solid waste and wastewater disposal

- **What it is:** an official statistical table titled “Disposing solid waste and waste water by types of urban areas”.
- **Potential use:** Vietnam-focused statistical context by urban-area type and year, subject to selected table dimensions and available indicators.
- **Limitations:** the table metadata currently labels “Official statistics: No”; inspect definitions, units, completeness and source notes before treating values as official observations. It is not a geospatial facility inventory.
- **Official source:** https://pxweb.nso.gov.vn/pxweb/en/Health%2C%20Culture%2C%20Sport%20and%20Living%20standard/Health%2C%20Culture%2C%20Sport%20and%20Living%20standard/E14.93.px/
- **Catalog status:** CANDIDATE; requires careful metadata review.

### OMEGA-05 — Vietnam environmental reports and agency statistics (documentary evidence lead)

- **What it is:** official agency publications and reports containing national or local waste statistics, treatment-system descriptions and policy context.
- **Potential use:** triangulate national statistics and identify local data owners, facility lists and reporting definitions.
- **Starting points:** https://vea.mae.gov.vn/ and https://www.nso.gov.vn/en/statistic-book/
- **Limitations:** a news article or report excerpt is not a machine-readable longitudinal dataset. Extracted figures need publication date, reference year, methodology, geographic scope and exact source table/page. Do not treat one reported national estimate as a complete time series.
- **Catalog status:** CANDIDATE; specific report/table not yet selected.

## Recommended combination

For a first OMEGA data package:
- World Bank What a Waste 3.0 for global municipal-waste context.
- OECD municipal-waste series for treatment-pathway comparison and additional country time series.
- UNEP IRP Global Material Flows for upstream material demand and national resource cycles.
- Vietnam NSO/agency sources for local case-study context after definitions and metadata are checked.

These datasets describe different levels of the system. Do not add macro-level material consumption to municipal waste tonnage as if they were one mass balance. A city/facility simulation additionally needs local waste composition, collection routes, facility capacities, process yields, residue streams and measured mass-flow records.

## Suggested OMEGA variables to define in T009

- material_input_mass (kg or t, with material category and period)
- domestic_material_extraction (kg or t per year)
- municipal_waste_generated (kg or t per period)
- waste_collected (kg or t per period)
- recycling_input_mass and recovered_material_output
- composting_input_mass and compost_output
- incineration_input_mass, energy_recovered and ash/residue_mass
- landfill_input_mass and relevant emissions/leachate variables where supported

Do not create these as canonical variables until the OMEGA owner approves semantics, units, boundaries and accounting rules.

## Vietnam evidence caution

Official agency pages report figures for different reference years, populations and waste scopes. For example, a reported national estimate, a rural estimate and a Hanoi estimate are not directly comparable unless the reference period, definition and collection boundary match. Store each source as a separate evidence record with exact citation and do not combine figures into a synthetic time series without methodology.
