# ATMOS — Khí tượng, khí hậu và chất lượng không khí

**Spec:** ATMOS-SCI-001 | **Status:** BASELINE_SPECIFIED / SITE_PENDING / NOT_CALIBRATED

## Câu hỏi
Khí tượng và nguồn phát thải quyết định nồng độ/chuyển vận chất ô nhiễm và phơi nhiễm như thế nào? Chọn pollutant cụ thể (PM2.5, PM10, NO2, SO2, O3, CO), averaging period và receptor. Không gộp thành một biến “air quality”.

## Biên và cơ chế
Regional/urban airshed; cần domain, vertical levels, surface receptors và time resolution. Emission source → release height/speciation/time profile → wind advection + turbulent mixing + boundary-layer height → chemistry/deposition → ambient concentration → exposure. PM2.5 có primary và secondary components. O3 là secondary pollutant với hóa học NOx/VOC/solar radiation phi tuyến.

## Biến cốt lõi
ATMOS-T2M (K hoặc °C), WIND-U/V (m/s), PBLH (m), PRECIP (mm/time), PM25/PM10 (µg/m³), NO2/SO2/O3/CO (pollutant-specific), EMISSION (kg/s hoặc kg/h), EXPOSURE (metric định nghĩa rõ). Ghi measurement height, vertical level, averaging period, instrument method và timezone.

## Mô hình
Observation analytics cho monitor time series. Gaussian plume/box chỉ dùng screening khi giả định nguồn/khí tượng phù hợp; không mô tả đầy đủ urban chemistry. CMAQ/WRF-Chem hoặc chemical transport model tương đương cần emissions inventory, meteorology, chemistry mechanism, boundary conditions và tài nguyên tính toán. Population-weighted exposure cần align thời gian/không gian.

## Dataset mapping
ERA5: regional meteorological reanalysis, không phải local station truth và quá coarse cho street canyon. CAMS EAC4: composition reanalysis, phải kiểm tra variable/level/unit/release. OpenAQ: monitor records có coverage/method khác nhau. Cần local station, sector/source emissions, stack parameters, traffic activity and local meteorology.

## Can thiệp/KPI
Giảm phát thải giao thông/công nghiệp/điện, cleaner fuels, activity timing, planning. KPI pollutant-specific concentration, averaging period, exposure, exceedance duration and source contribution. Không so sánh khác averaging period hoặc regulatory standard.

## Cross-world
ENERGIA → ATMOS generation emissions; INFERNO → ATMOS fire smoke; NOVA → ATMOS traffic/building emissions and receptors; ATMOS → AQUA/TERRA/GAIA deposition and weather forcing; TERRA → ATMOS dust susceptibility only with explicit model.

## Uncertainty/review
Emission inventory, speciation, monitor representativeness, sensors, vertical profile, meteorology, chemistry, boundary and grid resolution. Grid value không phải observation tại mọi địa chỉ. Review independent monitors and report bias/RMSE/correlation with spatial performance.

## Sources
ERA5 https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels  
CAMS https://ads.atmosphere.copernicus.eu/  
OpenAQ https://docs.openaq.org/about/about  
CMAQ https://www.epa.gov/cmaq
