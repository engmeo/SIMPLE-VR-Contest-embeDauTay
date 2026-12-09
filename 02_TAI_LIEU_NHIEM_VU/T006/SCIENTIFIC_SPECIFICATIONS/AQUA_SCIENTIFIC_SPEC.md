# AQUA — Lưu vực, thủy văn và chất lượng nước

**Spec:** AQUA-SCI-001 | **Status:** BASELINE_SPECIFIED / SITE_PENDING / NOT_CALIBRATED

## Câu hỏi nghiên cứu
Trong lưu vực và thủy vực nhận nước được xác định, mưa, đặc điểm lưu vực và tải N/P ảnh hưởng thế nào tới lưu lượng, chất lượng nước và rủi ro suy giảm oxy hòa tan (DO)? Biện pháp nào giảm tải mà không chỉ chuyển ô nhiễm xuống hạ lưu?

## Biên hệ thống
Catchment/subcatchment → river/lake/estuary receiving water. Bên trong: mưa, thấm, runoff, routing, nguồn N/P, tải lượng, pha loãng/chuyển hóa, tảo và DO ở fidelity được chọn. Ngoại sinh: khí tượng, xả thải ngoài biên, vận hành hồ/cống, triều, nhiệt độ và điều kiện thượng lưu. Chưa bao gồm độc tố từng loài tảo, food-web đầy đủ, groundwater và sediment legacy.

## Cơ chế
Mưa → runoff/infiltration → vận chuyển N/P → tải vào thủy vực → phản ứng sinh học tùy ánh sáng/nhiệt độ/dòng chảy → sinh khối tảo → phân hủy và nhu cầu oxy → DO giảm → stress sinh thái. Algal bloom không đồng nghĩa harmful algal bloom. Nồng độ mg/L khác tải lượng kg/day; tải lượng cần nồng độ nhân lưu lượng và quy đổi đúng đơn vị.

## Biến cốt lõi đề xuất cho T009

| Variable | Định nghĩa | Unit | Support |
|---|---|---|---|
| AQUA-PRECIP | lượng mưa | mm/timestep | raster/catchment |
| AQUA-Q | lưu lượng | m³/s | gauge/reach |
| AQUA-RUNOFF | runoff depth hoặc volume | mm/event hoặc m³/event | cell/catchment |
| AQUA-TN, AQUA-TP | tổng N/P | mg/L | station/reach |
| AQUA-NLOAD, AQUA-PLOAD | tải N/P | kg/day hoặc kg/timestep | subcatchment/reach |
| AQUA-DO | oxy hòa tan | mg/L | station/reach/depth |
| AQUA-WTEMP | nhiệt độ nước | °C | station/reach |
| AQUA-CHLA | chlorophyll-a | µg/L | station/reach |
| AQUA-TURB | độ đục | NTU | station/reach |

## Mô hình
Phân tầng: rainfall-runoff (đơn giản, SWAT+ hoặc HEC-HMS tùy dữ liệu) → river routing → nutrient mass balance → DO model. Streeter–Phelps chỉ phù hợp khi giả định và dữ liệu BOD/reaeration đáp ứng. WASP/hydrodynamic coupling là fidelity cao hơn, đòi geometry, boundary, forcing và calibration. Cân bằng khối lượng: thay đổi khối lượng = tải vào − tải ra + nguồn/sink nội tại.

## Dataset mapping
GPM IMERG: rainfall forcing khu vực, không phải mưa đường phố. GloFAS: dòng chảy lưu vực lớn từ mô hình, không phải gauge và không phải cống đô thị. GEMStat: quan trắc trạm không đồng nhất về phương pháp/tần suất. MRC: phải chọn record cụ thể và review quyền truy cập. HydroSHEDS: topology lưu vực, không thay survey mặt cắt.

## Can thiệp/KPI
Giảm thất thoát phân bón, quản lý phân chuồng, xử lý nước thải, buffer strips, wetland/retention. KPI: tải N/P tại outlet, peak flow, DO minima và duration dưới ngưỡng sinh thái được chuyên gia chọn. Báo cáo tác động upstream/downstream.

## Cross-world
TERRA → AQUA: runoff, sediment, soil moisture. ATMOS → AQUA: rainfall, temperature, wind/evaporation. NOVA → AQUA: stormwater hydrograph, outfall, wastewater load. GAIA ↔ AQUA: wetland/riparian habitat và water availability.

## Uncertainty/review
Rainfall bias, gauge sparsity, rating curve, sampling gaps, unknown source loads, model structure/parameters. Chốt AOI; kiểm tra mass balance, units, timestep, CRS, flow direction; so sánh flow và water quality với observations độc lập. Không ngoại suy lưu vực lớn sang cống/phố.

## Sources
NASA GPM https://gpm.nasa.gov/data/directory  
Copernicus GloFAS https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical  
UNEP GEMS/Water https://gemstat.org/  
MRC https://www.mrcmekong.org/data-and-information-systems-and-services/  
HydroSHEDS https://www.hydrosheds.org/products  
US EPA nutrient pollution https://www.epa.gov/nutrientpollution
