# T007 Dataset Catalog — THE INFINITE EARTH: THE NEXUS

**Version:** 1.0.0  
**Created:** 2026-12-09  
**Status:** Discovery and acquisition planning package — not an approved scientific dataset inventory.

## 1. Purpose

This catalog explains what each candidate dataset represents, why it may be useful in a world, what it cannot support, where to obtain it, and what must be checked before use in GAMA or Unity.

The catalog is the human-readable companion to T007's Data Register and Assumption Register. It does not replace them. A catalog candidate is not automatically a registered, downloaded, quality-assessed, legally reviewed or scientifically approved dataset.

## 2. Geographic strategy and intended use

The project-wide default is **mixed geography**:
- Global products provide consistent context and allow world-scale visualization.
- Vietnam-specific sources are preferred for local case studies when they provide sufficient spatial, temporal and methodological detail.
- A global product must not be described as locally validated merely because it covers Vietnam.

The intended use is **both 3D visualization and scientific simulation**, but each product must be approved separately for each use. A product suitable for a global visual backdrop may be too coarse or biased for causal simulation.

## 3. Machine-readable candidate list

[DATASET_CANDIDATES.csv](DATASET_CANDIDATES.csv) records candidate IDs, provider, domain, variables/content, spatial/temporal coverage, evidence class, source URL, pending license review, limitations and intended visualization/simulation use. It is a discovery inventory, not the T007 approved Data Register.

## 4. World profiles

| World | Working data domain | Profile |
|---|---|---|
| AQUA | Water, hydrology and water quality | [AQUA](AQUA/README.md) |
| GAIA | Biodiversity, ecosystems and habitat | [GAIA](GAIA/README.md) |
| TERRA | Soil, terrain and land surface | [TERRA](TERRA/README.md) |
| NOVA | Urban settlements and built environment | [NOVA](NOVA/README.md) |
| ATMOS | Weather, climate and air quality | [ATMOS](ATMOS/README.md) |
| INFERNO | Fire, thermal anomalies and burned area | [INFERNO](INFERNO/README.md) |
| OMEGA | Materials, waste and resource cycles | [OMEGA](OMEGA/README.md) |
| ENERGIA | Energy systems and emissions | [ENERGIA](ENERGIA/README.md) |

These are data-discovery domains aligned with the repository's current world descriptions and prior task material. They do not mean that all eight T006 scientific dossiers have been completed or approved.

## 5. Status vocabulary

- `CANDIDATE`: a credible source/product family has been identified.
- `SELECTED_PENDING_REVIEW`: a specific product/version and study scope have been selected, but review is incomplete.
- `DOWNLOADED_PENDING_QA`: a file has actually been downloaded and its identity recorded; quality review remains incomplete.
- `APPROVED_FOR_SPECIFIED_USE`: source, version, license, quality, representativeness and review evidence support a named use, region, period and variables.
- `REJECTED`: unsuitable or impermissible for the intended use.
- `SUPERSEDED`: replaced, with lineage retained.

Current catalog entries are **CANDIDATE** unless a profile explicitly states otherwise. No download, checksum, local data QA or independent scientific approval is claimed by this catalog commit.

## 6. How to use the catalog

1. Read the world profile and confirm its research question and system boundary against the approved T006 dossier.
2. Select an exact product, not just a portal. Record collection/version, variables, geography, time period, resolution, units and processing level.
3. Read the product documentation and inspect quality flags, missing-data conventions, uncertainty and known biases.
4. Verify the exact license/terms for the selected product and intended redistribution/use. Portal access does not imply permission to redistribute raw files.
5. Download to a controlled local or object-storage location. Preserve the original file unchanged.
6. Record filename, source URL, access date, version, file size, SHA-256 checksum and canonical storage URI in T007.
7. Run data-specific checks: schema, units, CRS, coordinate validity, temporal coverage, nodata, duplicates and representative coverage.
8. Register the dataset in T007 Data Register. Register material assumptions in Assumption Register.
9. Connect Data IDs to T006 Data Inventory, T009 canonical variables and T010 cross-world interfaces.
10. Obtain a separate review before using the dataset as scientific evidence or marking it approved.

## 7. Storage policy

- Commit documentation, metadata, small examples, scripts and manifests to Git.
- Do not commit large raw satellite, climate, lidar, raster or gridded model files by default.
- Use the authoritative provider download or an approved object store for large source files.
- Consider Git LFS only when versioning a specific large artifact in GitHub is justified and its storage/bandwidth quota is acceptable.
- Keep raw source immutable. Store transformations as reproducible scripts and derived outputs separately.
- Never commit API keys, access tokens, personal data or restricted data.

## 8. Visualization versus simulation fitness

| Use | Typical requirement | Common failure |
|---|---|---|
| 3D visualization | Correct geometry, coordinates, scale, classification, attribution and adequate visual resolution | A coarse global raster is upscaled and presented as detailed local truth |
| Scientific simulation | Valid variables, units, temporal support, boundary conditions, quality/uncertainty, representativeness and validation | A map layer is mistaken for a measured state variable or a model is calibrated against unrelated data |

Resampling a raster to smaller pixels does not create new information. Converting a dataset to Unity/GAMA formats does not improve its scientific quality.

## 9. Cross-world connections to investigate

These are candidate interfaces, not approved causal claims:
- AQUA ↔ TERRA: precipitation, runoff, soil moisture and catchment structure.
- AQUA ↔ ATMOS: precipitation, evaporation and atmospheric forcing.
- GAIA ↔ TERRA: habitat/land cover, soil and vegetation structure.
- GAIA ↔ ATMOS: temperature, precipitation and habitat suitability.
- NOVA ↔ AQUA/ATMOS: urban exposure, rainfall and heat/air-quality context.
- INFERNO ↔ GAIA/ATMOS/TERRA: fire occurrence, vegetation, weather and burned area.
- OMEGA ↔ NOVA/ENERGIA/TERRA: material demand, waste streams, recycling, energy recovery and extraction pressures.
- ENERGIA ↔ ATMOS/NOVA/OMEGA: generation mix, emissions, demand and material requirements.

Each interface requires matching variable semantics, units, spatial/temporal support and provenance under T010.

## 10. Source citation and licensing

Each world profile links to an official portal or primary institutional source where possible. Before acquisition, inspect the exact product-level documentation and terms. This catalog does not grant rights to redistribute source files and does not replace attribution requirements.

## 11. Current completion boundary

Completed in this package:
- Eight world-specific explanatory profiles.
- Candidate source shortlist with global and Vietnam-oriented leads where identified.
- Use cases, variable examples, limitations and acquisition checks.
- Storage and approval workflow aligned with T007.

Not completed by this package:
- Bulk downloading all candidate datasets.
- Selection of exact AOIs (Areas of Interest) and time windows for all worlds.
- File-level SHA-256 checksums and local QA reports.
- Product-specific legal review.
- Independent scientific review and approval.
- Production ETL (Extract, Transform, Load) pipelines into GAMA/Unity.

These are intentionally not represented as complete.
