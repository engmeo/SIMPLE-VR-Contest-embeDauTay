# T007 — Kiến trúc truy cập và sử dụng dữ liệu thực tế

**Version:** 1.0.0 | **Status:** TARGET ARCHITECTURE; chưa tuyên bố connector/API nào đã triển khai.

## Mục tiêu
Sử dụng dữ liệu từ nguồn công khai/chính thức mà không đưa file thô vào GitHub và không buộc tải trước toàn bộ dữ liệu. Hệ thống chỉ truy vấn phần cần theo world, AOI, thời gian, biến và mục đích. Ghi lại source, version, terms, transforms và approval. Không phải mọi nguồn đều có API; mỗi product phải được phân loại theo access mode thực tế.

## Kiến trúc logic
Provider/API/STAC/OGC/file portal → Source Registry → provider-specific Adapter → Query Planner (world/AOI/time/variables/use) → immutable raw reference/cache → validation & provenance → canonical data model → spatial-temporal harmonization → QA and use approval → model adapter → GAMA/backend JSON/WebSocket → Unity/SIMPLE/XR.

## Pull on demand
Mỗi request khai báo world_id, dataset_id, product/version, variables, AOI, time_start/end, timestep, desired spatial/temporal support, intended_use (visualization/exploration/forcing/calibration/validation), maximum extent/volume. Adapter xác thực endpoint, terms, rate limits and pagination. Nếu nguồn không hỗ trợ subset, lấy tile/file cần thiết vào controlled cache/object storage; không commit raw bytes vào Git.

Nguồn chỉ có file download vẫn dùng được: chọn product/tile/period → tải vào controlled storage → giữ raw immutable → hash → parse → lineage. Không giả lập API cho portal không có endpoint.

## Source Registry
Mỗi record gồm source_id, provider, exact product/version, access_mode (API/STAC/OGC/FILE_DOWNLOAD/BULK_ARCHIVE/MANUAL), official landing URL, endpoint/template chỉ khi xác thực, variables/units/levels, spatial/temporal support, subset capability, auth/rate limits, terms/attribution, quality flags, uncertainty, owner, review date and status. Không lưu API keys.

## Canonical Data Model
Mỗi layer/record mang dataset_id, source_id, product_version, data_id, variable_id/name, unit, quantity_kind (state/concentration/flux/rate/stock/index), geometry/spatial_support, CRS/axis order/vertical datum, time_start/end/support/timezone/calendar, value, missing/nodata, quality_flag, evidence_class, uncertainty, processing lineage, license status, ingested_at, content_hash and schema_version.

Raster adds affine transform, dimensions, bounds, resolution, bands, scale_factor, add_offset and fill_value. NetCDF/GRIB adds dimensions, calendar, vertical level and units. Vector adds geometry type/topology. Không được bỏ quality flags.

## Harmonization rules
CRS transform ghi source/target CRS, operation and axis order. Vertical datum không được bỏ qua. Categorical raster dùng nearest-neighbour; continuous raster dùng method phù hợp; extensive quantities cần conservation-aware aggregation. Temporal totals dùng sum; rates/means chỉ aggregate khi support đúng; extremes dùng max/min theo mục tiêu. Point observations giữ nguyên điểm/thời gian; interpolation là DERIVED. Resampling/reprojection tạo DERIVED data và phải giữ parent Data IDs. Không resample rồi tuyên bố tăng độ chính xác.

## QA gates
1 Identity/product/version/request captured.
2 Integrity/checksum if bytes exist.
3 Structural schema/dimensions/geometry.
4 Semantic variable/unit/scale/offset/level/calendar/flags.
5 Spatial CRS/bounds/resolution/topology/AOI.
6 Temporal coverage/timestep/gaps/timezone.
7 Provider quality flags/missingness/outliers/representativeness.
8 Exact terms/attribution review for intended use.
9 Scientific fitness for specified dossier/model.
10 Named reviewer and evidence for scoped approval.

QA PASS không tự tạo legal/scientific approval.

## Storage and integration
GitHub stores code, docs, schemas, source registry, manifests, small synthetic fixtures and QA summaries. Large/restricted raw files live in approved provider access or object storage. T007 stores canonical URI and checksum, not necessarily bytes. GAMA/GAML owns selected scientific process/agent models; backend orchestrates scenarios and versioned state/events; Unity/SIMPLE owns visualization/interactions. JSON/WebSocket is target integration, not proof of an existing endpoint. T110 schema, T111 ingestion adapter, T112 WebSocket, T113 cross-world adapter remain implementation tasks. Unity needs explicit source CRS → local projected CRS → Unity origin/scale/axis transform; lat/lon are never metres.

## Caching, security and resilience
Cache key = provider + product/version + variables + AOI + time + query. TTL follows provider policy; static versioned products are immutable. Store content hash, source version, access time and request parameters. Use provider rate limits, retries/backoff, pagination, timeout, request IDs and circuit breakers. Secrets in secret manager/environment only. Distinguish no-data, outage, access denied, rate-limited, malformed and stale. Stale data must display age.

## Candidate access pattern by world
AQUA: GPM/GloFAS/HydroSHEDS product catalog/files; GEMStat/MRC station portal or dataset-specific API. GAIA: GBIF API/download; GEDI/WorldCover product catalogs/tiles. TERRA: SoilGrids service/product access; Copernicus DEM/HydroSHEDS tile downloads. NOVA: GHSL product downloads; OSM Overpass/planet extracts where allowed; local drainage files. ATMOS: CDS/ADS API or files for ERA5/CAMS; OpenAQ API. INFERNO: FIRMS API; MCD64A1 product catalog; GWIS downloads. OMEGA: World Bank/OECD/IRP data APIs or exports; NSO PX-Web. ENERGIA: Ember/IRENA data downloads or endpoints per release; OPSD packages. This table is a discovery plan, not verified endpoint inventory.

## Completion boundary
- [x] Target layers, on-demand principle, canonical metadata, harmonization, QA and storage policy specified.
- [ ] Exact product/API endpoints and terms verified per selected release.
- [ ] AOI/time profiles and source adapters implemented.
- [ ] T009 canonical variables and T010 JSON Schema approved.
- [ ] Runtime ingestion/cache/monitoring deployed.

See [Cross-world contracts](CROSS_WORLD_CONTRACTS.md) and [Implementation backlog](IMPLEMENTATION_BACKLOG.md).
