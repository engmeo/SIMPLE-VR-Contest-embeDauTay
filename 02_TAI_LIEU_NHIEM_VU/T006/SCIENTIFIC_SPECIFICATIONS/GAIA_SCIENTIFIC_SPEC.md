# GAIA — Sinh cảnh, đa dạng sinh học và tính liên tục hệ sinh thái

**Spec:** GAIA-SCI-001 | **Status:** BASELINE_SPECIFIED / SITE_PENDING / NOT_CALIBRATED

## Câu hỏi
Thay đổi thảm phủ/sử dụng đất, phân mảnh sinh cảnh và áp lực con người ảnh hưởng thế nào tới diện tích, cấu trúc, tính liên tục và mức phù hợp sinh cảnh của nhóm loài được chọn? Không mô phỏng “toàn bộ đa dạng sinh học”; phải chọn hệ sinh thái, taxon và scale.

## Biên và cơ chế
Landscape/ecoregion hoặc watershed-linked habitat mosaic; temporal support phải khớp land-cover epochs và occurrence dates. Chuỗi: land-use change → habitat area/structure → patch size/edge/isolation/connectivity → movement/resources/microclimate → occupancy/survival/reproduction → ecosystem function. Phản ứng khác nhau theo loài, life stage và dispersal. Không suy abundance từ GBIF occurrence count.

## Biến cốt lõi

| Variable | Meaning | Unit |
|---|---|---|
| GAIA-LC | land-cover class | class code |
| GAIA-HAB-AREA | diện tích habitat phù hợp | ha/km² |
| GAIA-PATCH-N | số patch | count |
| GAIA-PATCH-SIZE | diện tích patch | ha |
| GAIA-EDGE-DENSITY | mật độ rìa | m/ha |
| GAIA-CONNECTIVITY | connectivity metric, phải nêu công thức | index |
| GAIA-OCCURRENCE | occurrence record đã QA | event |
| GAIA-OCCUPANCY | xác suất chiếm cứ nếu model phù hợp | 0–1 |
| GAIA-CANOPY | canopy cover/height | % / m |

## Mô hình
Landscape metrics mô tả cấu trúc, không tự chứng minh tác động sinh học. SDM (species distribution model) như MaxEnt/GAM cần presence/background hoặc presence-absence, bias correction và covariates. InVEST Habitat Quality là proxy theo giả định pressure-sensitivity, không phải đo trực tiếp biodiversity. Occupancy/demographic models cần repeated surveys và detection/demographic data.

## Dataset mapping
GBIF occurrence: taxonomy/date/coordinates/basis-of-record; sampling bias, duplicate, coordinate uncertainty. ESA WorldCover: land-cover epochs 2020/2021, thuật toán version khác nhau nên pixel difference không tự động là change thuần túy. GEDI L2B: canopy footprints thưa, không phải raster phủ kín. ATMOS/TERRA cung cấp covariates sau khi align support.

## Can thiệp/KPI
Bảo vệ patch lõi, corridor, phục hồi riparian/wetland, giảm áp lực tại hotspot, hạn chế chuyển đổi. KPI: habitat/core area, connectivity, fragmentation, occupancy/suitability khi đủ dữ liệu. Nêu ai chịu chi phí và nguy cơ displacement của áp lực khai thác.

## Cross-world
TERRA → GAIA: soil/slope/moisture. ATMOS → GAIA: temperature/precipitation/drought. INFERNO → GAIA: burn severity/recurrence and recovery. AQUA → GAIA: water availability/wetland condition. NOVA → GAIA: roads/built-up fragmentation. GAIA → AQUA: vegetation retention/interception chỉ khi có hệ số và evidence.

## Uncertainty/review
GBIF sampling/detectability/taxonomy, land-cover classification, scale mismatch, species response, extrapolation beyond training covariates. QA taxonomy and coordinates, align land-cover versions, spatially independent validation where possible, ecological reviewer sign-off.

## Sources
GBIF https://www.gbif.org/occurrence/download  
ESA WorldCover https://esa-worldcover.org/en/data-access  
NASA GEDI https://gedi.umd.edu/data/download/  
InVEST https://naturalcapitalproject.stanford.edu/software/invest
