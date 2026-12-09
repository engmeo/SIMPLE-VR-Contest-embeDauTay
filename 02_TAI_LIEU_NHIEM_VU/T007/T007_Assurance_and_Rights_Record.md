# T007 — Data Provenance, Catalog & Dataset Lab Assurance Record

**Status:** TOOLING / DOCUMENTATION BASELINE — REAL DATA APPROVAL PENDING

## Delivered
- Provenance policy, metadata schema, data and assumption templates, source discovery register, standards mapping and acceptance/handover records.
- Dataset Catalog with 29 candidate records and per-world acquisition guides.
- Python Dataset Lab with hash/verify/inspect/audit/synthetic-demo/export helpers and tests.
- Synthetic diffusion example is explicitly illustrative, not real environmental evidence.

## Standards / references actually mapped
W3C PROV-DM/PROV-O concepts; DCMI Metadata Terms; FAIR Guiding Principles; DataCite Metadata Schema 4.7; ISO 19115-1:2014 plus applicable amendments; ISO 19157-1:2023; JCGM 100:2008 (GUM); Creative Commons resources; SPDX License List 3.29.0 (as recorded in T007 mapping).

These are mapped/adapted references, not proof of full conformance or certification. See project-level STANDARDS_REGISTER.csv.

## Verification boundaries
- T007 validator CI run 48231841011 passed compile, five regression tests and empty-template validation.
- PR #9 catalog contains candidates only; candidates were not thereby downloaded, hashed, licensed or approved.
- PR #10 tests/tooling do not establish actual data accuracy, legal rights, domain representativeness or model validity.
- No deep reader coverage for all GeoTIFF/NetCDF/GRIB/HDF formats is claimed; no actual deployed GAMA/Unity ingestion is claimed.

## Rights and license
Every dataset must have exact provider/product/version and terms. Check access, reuse, redistribution, derivative, commercial use, attribution, share-alike, non-commercial and database rights as applicable. Do not infer a dataset license from a portal homepage or a software license identifier. Dataset Lab audit records evidence; it does not grant legal approval.

## Required actions
Acquire selected exact products; preserve immutable raw files; compute SHA-256; record provider metadata/DOI, period/AOI/CRS/units/resolution; run missingness/outlier/temporal/spatial/duplicate checks; document representativeness and uncertainty; obtain legal and domain review; test adapters on real selected files.

## Gate decision
**STRUCTURALLY VERIFIED TOOLING ONLY.** Dataset legal clearance and scientific fitness remain pending per product.
