# INFERNO — Nguy cơ cháy, lan truyền và hậu quả

**Spec:** INFERNO-SCI-001 | **Status:** BASELINE_SPECIFIED / SITE_PENDING / NOT_CALIBRATED

## Câu hỏi
Thời tiết, nhiên liệu thực vật, địa hình và ignition pressure ảnh hưởng thế nào tới fire danger và potential spread? Cháy tác động tới sinh cảnh, đất, khí quyển và cộng đồng ra sao?

Tách ba bài toán: fire danger, fire occurrence/detection, fire spread/severity/impact. Hotspot satellite không trả lời cả ba.

## Biên và cơ chế
Landscape/fire management unit; daily/hourly fire weather, event-level spread, monthly/annual burned area. Ignition + combustible fuel + oxygen → combustion; spread phụ thuộc fuel continuity/moisture, wind và slope. Weather danger không đảm bảo ignition. Burn severity/recurrence tác động vegetation recovery, soil cover, erosion và smoke emissions.

## Biến cốt lõi
FWI (index + method/version), temperature (°C), RH (%), wind (m/s/direction), fuel class/load/moisture (class, kg/m², %), slope (degree), ignition event, FRP (MW), burned area (ha/km²), severity class/index, species-specific emission (kg/time).

## Mô hình
Fire danger: Canadian Fire Weather Index hoặc index được địa phương chấp nhận. Spread: Rothermel-based hoặc fire-behaviour system chỉ khi fuel model, moisture, wind, slope đầy đủ. FIRMS hỗ trợ detection; MCD64A1 hỗ trợ burned-area product. Cellular/agent spread demo phải gắn ILLUSTRATIVE/SCENARIO nếu chưa parameterize và validate. Không suy fire perimeter/speed từ hotspot points.

## Dataset mapping
NASA FIRMS: MODIS/VIIRS active fire detections, confidence/FRP/time; hotspot ≠ perimeter. MODIS MCD64A1: monthly burned-area and QA, không phải live front. GWIS: aggregate statistics, methods product-specific. ERA5: broad weather context, không thay local wind/fuel moisture. GAIA/TERRA cung cấp vegetation/fuel/terrain covariates.

## Can thiệp/KPI
Ignition prevention, fuel management, prescribed burning chỉ khi phù hợp pháp lý/sinh thái, early detection, defensible space, restoration. KPI: burned area, event count, severity, exposed population/assets, recovery time, smoke exposure, post-fire erosion. Không mặc định mọi fire đều có hại; ecological fire regimes khác nhau.

## Cross-world
ATMOS → INFERNO fire weather; GAIA → INFERNO fuel; TERRA → INFERNO slope; INFERNO → ATMOS emissions; INFERNO → GAIA burn/recovery; INFERNO → TERRA/AQUA cover loss/runoff/sediment.

## Uncertainty/review
Overpass/cloud/smoke, pixel size, QA flags, fuel map, weather interpolation, ignition, suppression, severity classification and recovery. Không dùng cho tactical emergency decisions without dedicated validation/safety review.

## Sources
FIRMS https://firms.modaps.eosdis.nasa.gov/  
MCD64A1 https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MCD64A1  
GWIS https://gwis.jrc.ec.europa.eu/  
Canadian FWI https://cwfis.cfs.nrcan.gc.ca/background/summary/fwi
