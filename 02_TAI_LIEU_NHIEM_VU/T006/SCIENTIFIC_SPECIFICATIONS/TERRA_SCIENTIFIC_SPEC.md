# TERRA — Đất, địa hình, thấm và xói mòn

**Spec:** TERRA-SCI-001 | **Status:** BASELINE_SPECIFIED / SITE_PENDING / NOT_CALIBRATED

## Câu hỏi
Địa hình, đặc tính đất, thảm phủ và mưa ảnh hưởng thế nào tới thấm, runoff, soil moisture và xói mòn? Quản lý đất nào giảm mất đất mà không chuyển rủi ro sang vùng khác?

## Biên và cơ chế
Catchment/slope units; cần AOI, DEM, soil depth, land cover. Mưa intensity + slope + soil + cover → infiltration excess/saturation excess → runoff → detachment/transport → soil loss/deposition → fertility, channel sedimentation và water quality. Phân biệt soil erosion trên sườn dốc với sediment yield tới sông; giữa chúng có deposition và connectivity.

## Biến cốt lõi

| Variable | Meaning | Unit |
|---|---|---|
| TERRA-ELEV | elevation + vertical datum | m |
| TERRA-SLOPE | slope | degree hoặc % |
| TERRA-SOIL-TEXTURE | sand/silt/clay fraction | % |
| TERRA-SOC | soil organic carbon | g/kg hoặc % |
| TERRA-BD | bulk density | g/cm³ |
| TERRA-SM | soil moisture | m³/m³ |
| TERRA-INFIL | infiltration rate | mm/h |
| TERRA-RUNOFF | runoff depth/volume | mm/event hoặc m³/event |
| TERRA-COVER | cover factor/class | fraction/class |
| TERRA-EROSION | soil loss estimate | t/ha/period |
| TERRA-SEDYIELD | sediment at outlet | t/period |

## Mô hình
DEM preprocessing: hydrological conditioning, slope, flow direction/accumulation. RUSLE screening: A = R × K × LS × C × P; ước tính soil loss trung bình dài hạn trong miền áp dụng, không dự báo từng trận hoặc landslide. Hydrology dùng curve-number/infiltration model hoặc SWAT+ nếu cần watershed water balance. Sediment delivery cần routing/deposition module. Không đồng nhất RUSLE soil loss với sediment tới outlet.

## Dataset mapping
SoilGrids 250m là soil prediction/model output, không phải sample. Copernicus DEM GLO-30/90 là DSM có thể gồm nhà/cây, không tự động bare-earth DTM. WorldCover là classification, không phải ground survey. HydroSHEDS ở scale sản phẩm. GPM/ERA5 là forcing coarse, không thay gauge tại site.

## Can thiệp/KPI
Cover crops, contour farming, terracing, buffer strips, reforestation, soil-sealing controls. KPI: runoff volume/peak, soil-loss estimate, sediment delivery, soil carbon khi có time series phù hợp. Báo trade-off land/water/cost.

## Cross-world
TERRA → AQUA runoff/sediment/moisture; TERRA → GAIA soil/slope; INFERNO → TERRA burn severity/cover loss; NOVA → TERRA imperviousness/cut-fill; ATMOS → TERRA rainfall/evaporative demand.

## Uncertainty/review
Soil prediction intervals, DEM artefacts, datum, map scale, rainfall interpolation, RUSLE factors and sediment delivery. Không dùng 250m grid để kết luận một lô nhỏ. Review DEM, units, factor provenance and independent field/sediment data.

## Sources
SoilGrids https://isric.org/explore/soilgrids/  
Copernicus DEM https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM  
HydroSHEDS https://www.hydrosheds.org/products  
ESA WorldCover https://esa-worldcover.org/en/data-access
