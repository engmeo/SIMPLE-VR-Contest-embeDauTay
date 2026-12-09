# NOVA — Đô thị, ngập và phơi nhiễm nhiệt

**Spec:** NOVA-SCI-001 | **Status:** BASELINE_SPECIFIED / SITE_PENDING / NOT_CALIBRATED

## Câu hỏi
Đô thị hóa (built-up, imperviousness, địa hình) tương tác với mưa và năng lực thoát nước thế nào để tạo ngập và phơi nhiễm? Can thiệp xanh-xanh lam giảm rủi ro ở đâu, có chuyển ngập sang nơi khác không?

**Ưu tiên baseline:** urban rainfall-runoff/drainage/flood exposure. Urban heat là module sau; không trộn hai mô hình. Surface temperature không đồng nghĩa air temperature.

## Biên và cơ chế
Urban catchment, drainage subcatchments, streets/building blocks và receiving water. Urban expansion → imperviousness/connectivity thay đổi → infiltration/retention giảm và runoff peak có thể tăng → drainage/storage vượt capacity → surcharge/overland flow → flood depth/duration → exposure. Kết quả địa phương còn phụ thuộc terrain, river/tidal boundary, pumps, blockages và drainage upgrades.

## Biến cốt lõi

| Variable | Meaning | Unit |
|---|---|---|
| NOVA-IMP | impervious fraction | 0–1 |
| NOVA-RAIN | rainfall intensity/depth | mm/h, mm/event |
| NOVA-RUNOFF | runoff | m³/s |
| NOVA-PIPE-CAP | drainage capacity | m³/s |
| NOVA-STORAGE | detention volume | m³ |
| NOVA-FLOOD-DEPTH | water depth | m |
| NOVA-FLOOD-DURATION | duration above defined depth | h |
| NOVA-POP-EXPOSED | exposed population estimate | persons |
| NOVA-BUILT | built-up surface/volume | m²/m³ |

## Mô hình
Screening rainfall-runoff for early comparison. EPA SWMM for subcatchments, conduits, nodes, inlets, outfalls, rainfall and controls. Coupled 1D/2D hydraulic model for surface flooding only with high-resolution terrain, drainage geometry and boundary conditions. Overlay flood depth with population/buildings yields exposure, not damage. Heat extension needs morphology, shade, albedo, wind, humidity and air-temperature evidence.

## Dataset mapping
GHSL provides built-up/population epochs, not building asset inventory or drainage network. OSM provides mapped roads/buildings and sometimes drainage tags; completeness varies and ODbL review required. Copernicus DEM is surface elevation product with DSM limitations. GPM/ERA5 are broad forcing, not street-scale convective rainfall. Local data needed: as-built drainage, inlets, pipe dimensions, pumps/gates, rain gauges/radar, terrain, observed flood events.

## Can thiệp/KPI
Permeable surfaces, green roofs, bioswales, detention, restored waterways, drainage upgrades, zoning and warning. KPI: peak runoff, flood extent/depth/duration, exposed people/assets, critical-service disruption, downstream displacement and equity impacts.

## Cross-world
ATMOS → NOVA rainfall/heat/wind; TERRA → NOVA elevation/slope/infiltration; NOVA → AQUA stormwater/wastewater loads; NOVA → GAIA urban habitat fragmentation; NOVA → ENERGIA demand; NOVA → OMEGA municipal waste activity.

## Uncertainty/review
Drainage topology/capacity, DEM resolution, rainfall variability, blockage, roughness, boundary levels, population day/night and OSM completeness. No city flood-depth claim without local hydraulic inputs. Verify network topology, units, mass/volume balance and compare independent flood events.

## Sources
GHSL https://human-settlement.emergency.copernicus.eu/datasets.php  
OSM https://www.openstreetmap.org/  
EPA SWMM https://www.epa.gov/water-research/storm-water-management-model-swmm  
Copernicus DEM https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
