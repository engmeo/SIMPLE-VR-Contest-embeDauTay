# Data Architecture — Implementation backlog and acceptance gates

**Status:** proposed engineering sequence, not implemented.

| Order | Work package | Deliverable | Acceptance gate |
|---|---|---|---|
| 1 | Source Registry | machine-readable exact product/source registry | product/version/access mode/terms/variables; no guessed endpoint |
| 2 | Query contract | AOI/time/variable/use schema | rejects missing scope and oversized request |
| 3 | Provider adapters | adapter per selected provider/product | pagination/rate limits/errors/attribution captured |
| 4 | Raw metadata | immutable source record/checksum | reproducible query, version, access time |
| 5 | Format readers | CSV/JSON/GeoJSON, GeoTIFF, NetCDF/GRIB, HDF as needed | product-specific units/flags/dimensions tested |
| 6 | Canonical schema | versioned data/variable/geometry/time envelope | schema and unit tests |
| 7 | Harmonizer | CRS/time transforms and aggregation | conservation/unit/support tests, lineage retained |
| 8 | World QA profiles | domain-specific checks | report PASS/WARN/FAIL and intended-use scope |
| 9 | T009/T010 | canonical variables and JSON Schema | scientific/data reviewers sign off |
| 10 | Model adapters | GAMA input/output and backend state mapping | explicit mappings, provenance retained |
| 11 | Unity adapter | geospatial transform/presentation metadata | CRS/axis/scale explicit |
| 12 | Operations | cache, retries, monitoring, secrets | outage/stale/no-data visible and safe logs |

## Priority
P0: choose AOI, time window, model fidelity and intended use. No source is “best” without this.
P1: source registry, query schema, canonical metadata, T009 and T010.
P2: first vertical slice AQUA + TERRA, with ATMOS rainfall forcing, one catchment and limited variables.
P3: expand GAIA, NOVA, ATMOS air quality, INFERNO, OMEGA and ENERGIA.
P4: legal review, scientific validation, observability and performance.

## Definition of done for a source
A source is DONE only for a declared purpose when exact product/version/access method are confirmed; variables/units/levels/support are documented; AOI/time coverage is adequate; terms/attribution reviewed; ingestion preserves quality flags/provenance; QA and representativeness reviewed; model owner accepts mapping/limitations; refresh/staleness policy is defined.

“Catalogued”, “API reachable”, “downloaded” and “scientifically approved” are separate states.
