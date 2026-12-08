# T006 — Example World Scientific Dossier: AQUA

> **ILLUSTRATIVE EXAMPLE — NOT AN APPROVED WORLD DOSSIER.** Đây là ví dụ cấu trúc dựa trên tài liệu khoa học công khai ở mức cơ chế định tính. Không chứa quan trắc tại địa điểm dự án, tọa độ, tham số hiệu chỉnh hoặc kết quả mô phỏng của dự án.

| Metadata | Value |
|---|---|
| Document ID | AQUA-WS-DOSSIER-EXAMPLE |
| Version | 1.0.0 |
| Case | Nutrient enrichment and dissolved-oxygen stress |
| Status | Example only / not approved |
| Scope level | Research/specification only |

## 01. Tóm tắt điều hành

Một thủy vực tiếp nhận nước từ lưu vực có hoạt động nông nghiệp/đô thị có thể nhận nitrogen (N) và phosphorus (P) qua runoff, wastewater và các đường vận chuyển khác. Dinh dưỡng dư thừa có thể kích thích tăng trưởng tảo; sinh khối chết và phân hủy tiêu thụ dissolved oxygen (DO — oxy hòa tan), có thể tạo điều kiện thiếu oxy.

**Research question:** Trong một thủy vực tiếp nhận được xác định, nguồn/tải lượng N và P thay đổi như thế nào theo kịch bản, và điều kiện thủy văn/nhiệt độ/trộn nước có thể làm thay đổi rủi ro suy giảm DO ra sao?

**Decision relevance:** So sánh nhóm biện pháp giảm nutrient input với baseline, đồng thời nhận diện nơi/nhóm hưởng lợi hoặc chịu chi phí.

**Current finding:** EPA, NOAA và USGS mô tả cơ chế tổng quát giữa dư thừa N/P, tăng trưởng tảo và suy giảm oxy do phân hủy sinh khối. Điều này hỗ trợ conceptual mechanism, không đủ để định lượng phản ứng của một thủy vực chưa được xác định.

## 02. Xác định vấn đề

| Nội dung | Mô tả |
|---|---|
| Problem | Dinh dưỡng N/P từ lưu vực có thể làm tăng áp lực phú dưỡng tại thủy vực nhận nước |
| Pressure | Fertilizer/manure runoff, wastewater, urban stormwater và các nguồn liên quan |
| Receptors | Thủy vực, sinh vật thủy sinh, hệ sinh thái ven bờ, người sử dụng nước |
| Consequences | Algal growth/bloom, giảm ánh sáng, suy giảm DO; một số HAB có thể tạo độc tố |
| Baseline | Chưa xác định; cần chọn địa điểm, thời kỳ và dữ liệu nền |
| Decision | So sánh biện pháp giảm nguồn dinh dưỡng và đánh đổi upstream/downstream |

EPA mô tả nutrient pollution là dư thừa nitrogen/phosphorus; NOAA/USGS mô tả tảo phát triển và phân hủy có thể làm giảm oxy. Không suy ra mọi bloom đều độc hoặc mọi thủy vực phản ứng giống nhau.

## 03. Ranh giới hệ thống

**Boundary cần chốt khi làm dossier thật:**
- Spatial: một lưu vực/tiểu lưu vực và thủy vực nhận nước; ranh giới chính xác TBD.
- Temporal: phải bao phủ mùa/điều kiện thủy văn liên quan; kỳ thời gian TBD theo dữ liệu.
- Components: nguồn N/P, vận chuyển, thủy vực nhận, tảo/sinh khối, DO và receptors.
- External drivers: mưa, nhiệt độ, lưu lượng, gió/trộn nước, nguồn dinh dưỡng ngoài boundary.
- Excluded until data exists: độc tố từng loài tảo, food-web chi tiết, groundwater transport, sediment legacy.

**Status:** ASSUMPTION — chưa chọn địa điểm dự án; không có CRS/AOI cụ thể.

## 04. Cơ chế nhân quả

**Conceptual chain:**

Land use / wastewater / runoff → N and P delivery → nutrient availability → algal biomass response → biomass death and decomposition → oxygen consumption → low-DO stress → ecological / human-use impact.

| Link | Mechanism | Evidence status | Conditions / limits |
|---|---|---|---|
| C-01 | Mưa và runoff có thể vận chuyển N/P từ đất nông nghiệp/đô thị vào sông, hồ, cửa sông | Literature-supported | Phụ thuộc nguồn, đất, mưa, quản lý, thủy văn |
| C-02 | N/P tăng có thể kích thích tảo/thực vật thủy sinh | Literature-supported | Ánh sáng, nhiệt độ, dòng chảy, độ mặn và trộn nước cũng quan trọng |
| C-03 | Sinh khối chết/phân hủy tiêu thụ DO | Literature-supported | Phụ thuộc sinh khối, nhiệt độ, phân hủy, trao đổi khí và mixing |
| C-04 | DO thấp có thể gây stress/tử vong cho sinh vật thủy sinh | Literature-supported | Ngưỡng khác nhau theo loài, giai đoạn và thời gian phơi nhiễm |

**Nuance:** Algal bloom không đồng nghĩa harmful algal bloom. Một số bloom tạo độc tố; các bloom khác gây hại qua tiêu thụ oxy, cản sáng hoặc tác động vật lý. Độc tố phụ thuộc loài và điều kiện môi trường.

## 05. Các biến trạng thái

Các biến dưới đây là candidate variables, chưa phải dictionary được phê duyệt.

| Mã biến dự kiến | Tên biến | Định nghĩa đo lường | Đơn vị dự kiến | Vai trò | Phạm vi không gian / thời gian |
|---|---|---|---|---|---|
| AQUA-VAR-001 | Total nitrogen (TN) | Tổng N theo phương pháp phân tích được chọn | mg N/L hoặc mass/time | Input/state | Station/sample interval |
| AQUA-VAR-002 | Total phosphorus (TP) | Tổng P theo phương pháp phân tích được chọn | mg P/L hoặc mass/time | Input/state | Station/sample interval |
| AQUA-VAR-003 | Discharge (Q) | Lưu lượng qua mặt cắt | m³/s | Driver/input | River reach / sub-daily–daily |
| AQUA-VAR-004 | Algal biomass proxy | Chỉ báo sinh khối (ví dụ chlorophyll-a nếu có data) | µg/L for chlorophyll-a | State/output | Water sample / interval |
| AQUA-VAR-005 | Dissolved oxygen (DO) | Nồng độ oxy hòa tan | mg/L | State/output/KPI | Station/depth / hourly–daily |
| AQUA-VAR-006 | Water temperature | Nhiệt độ nước tại điểm/độ sâu đo | °C | Driver/state | Station/depth / hourly–daily |
| AQUA-VAR-007 | Residence time / flushing proxy | Thời gian lưu hoặc proxy thay nước theo định nghĩa | day | Parameter/output | Waterbody / scenario |

TN/TP concentration không thay thế nutrient load. Chlorophyll-a là proxy, không phải phép đo toàn bộ biomass/toxicity. DO cần ghi độ sâu, thời điểm và phương pháp. Variable IDs phải được đối chiếu T009 trước triển khai.

## 06. Danh mục dữ liệu

| Dữ liệu cần có | Nguồn có thể sử dụng | Nhãn bằng chứng khi thu thập | Thông tin bắt buộc | Trạng thái |
|---|---|---|---|---|
| TN/TP observations | Government/environment monitoring or peer-reviewed dataset | OBSERVED | Station, method, unit, period, QA/QC, license | NOT ACQUIRED |
| Flow/discharge | Hydrological monitoring | OBSERVED | Gauge, time step, rating curve, uncertainty | NOT ACQUIRED |
| DO/temperature | Water-quality monitoring | OBSERVED | Depth, method, calibration, interval | NOT ACQUIRED |
| Land use/watershed | Authoritative GIS data | OBSERVED or DERIVED after processing | CRS, date, resolution, class | NOT ACQUIRED |
| Nutrient load | Concentration × flow or source model | DERIVED / MODEL_OUTPUT | Formula, time alignment, conversion, lineage | NOT COMPUTED |
| Demo values | Synthetic UI test values | ILLUSTRATIVE | Generator, range, seed, visible label | NOT CREATED |

Potential institutional references: US EPA nutrient pollution/agriculture/HAB resources; NOAA eutrophication/nutrient pollution resources; USGS nutrients and eutrophication. Các trang này hỗ trợ cơ chế tổng quát, không phải dataset tại địa điểm dự án.

## 07. Mô tả mô hình

**Proposed model class:** bắt đầu bằng conceptual causal model và input–output prototype minh bạch. Chỉ cân nhắc process-based nutrient/DO dynamics sau khi chọn thủy vực thật, có data, boundary conditions và calibration/validation data.

Candidate blocks:
1. Nutrient input/delivery (N và P riêng).
2. Transport, mixing, flushing.
3. Algal biomass response, có điều kiện rõ.
4. Organic matter decomposition / oxygen consumption.
5. DO state và ecological stress indicator.

**Không có phương trình hoặc parameter nào được phê duyệt trong ví dụ này.** Mô hình chạy trong tương lai phải ghi equations, parameter sources, initial/boundary conditions, timestep, mass balance, calibration, verification và validation.

GAMA có thể biểu diễn spatial agents/regions, source nodes, receiving reaches và scenario interventions nếu phù hợp T003. Detailed hydrodynamics/biogeochemistry có thể cần process solver chuyên dụng hoặc hybrid. Không mặc định GAMA tự giải được aquatic chemistry chi tiết.

## 08. Phương án can thiệp

| Can thiệp dự kiến | Cách tác động | Lợi ích có thể có | Đánh đổi / điểm chưa chắc chắn |
|---|---|---|---|
| Nutrient management in agriculture | Giảm thất thoát phân bón/phân chuồng qua rate, timing, placement | Giảm nutrient runoff/leaching potential | Chi phí áp dụng, yield, legacy nutrients, weather |
| Wastewater nutrient removal | Giảm N/P discharge tại point source | Giảm point-source load | Capital/operating cost, sludge, energy |
| Riparian buffers / wetland restoration | Giữ/chuyển hóa một phần nutrient trước khi vào thủy vực | Retention và habitat co-benefits | Hiệu quả phụ thuộc thiết kế, hydrology, maintenance |
| Urban stormwater controls | Giảm/giữ runoff và pollutant transport | Giảm tải theo sự kiện | Space, maintenance, bypass khi mưa cực đoan |

Đây là nhóm giải pháp, không phải cam kết hiệu quả. Cần site-specific evidence hoặc ghi rõ model assumptions.

## 09. Ai được lợi, ai chịu tác động?

| Đối tượng chịu tác động | Lợi ích / thiệt hại có thể có | Phạm vi không gian / thời gian | Bằng chứng |
|---|---|---|---|
| Aquatic organisms | Harm từ low DO, habitat change hoặc toxin của một số HAB | Receiving water; event/season | Mechanism supported; local exposure unknown |
| Downstream communities | Water-use, recreation, treatment/livelihood impacts | Downstream / seasonal–long term | Local evidence required |
| Farmers / wastewater operators | Investment, operating, practice-change costs | Source areas / ongoing | Cost not assessed |
| Fisheries / tourism | Có thể hưởng lợi từ water quality tốt hơn hoặc bị bloom gây hại | Receiving body / seasonal | Site-specific |
| Wetland/riparian ecosystems | Restoration co-benefits; có thể tích lũy pollutant | Buffer/catchment | Site-specific |

Không giả định bên trả chi phí can thiệp cũng là bên nhận lợi ích.

## 10. Liên kết giữa các thế giới

Các liên kết dưới đây là PROPOSED semantic links, chưa phải runtime integration.

| Mã liên kết | Nguồn → đích | Thông tin dự kiến truyền | Cơ chế | Điều cần thống nhất |
|---|---|---|---|---|
| XW-AQUA-01 | TERRA → AQUA | Land use, erosion/runoff, nutrient source pressure | Land management/hydrology influence nutrient delivery | Catchment boundary, spatial mapping, timestep, provenance |
| XW-AQUA-02 | GAIA → AQUA | Riparian/wetland condition, habitat state | Vegetation/wetlands alter retention and habitat | Semantics, ecological scale, seasonality |
| XW-AQUA-03 | NOVA → AQUA | Wastewater/stormwater discharge, imperviousness proxy | Urban infrastructure and land cover affect water pressure | Outfall/network mapping, event timing, units |
| XW-AQUA-04 | ATMOS → AQUA | Atmospheric deposition or meteorological drivers | Deposition/weather affect nutrient input and water conditions | Deposition units, grid/time alignment |
| XW-AQUA-05 | ENERGIA → AQUA | Energy demand/emissions associated with treatment | Treatment/pumping create energy/emissions trade-offs | Energy unit, system boundary, scenario linkage |

T010 phải định nghĩa producer/consumer contract trước khi các link trở thành operational.

## 11. Kiểm tra và đối chiếu

**Future verification plan:** unit consistency for concentration/flow/load/oxygen; time alignment; boundary inflow/outflow; mass-balance checks where applicable; missing/out-of-range behavior; reproducibility by fixed model version/config/seed; UI evidence labels.

**Future validation plan:** compare outputs with independent water-quality observations at selected site/time; report error metrics and domain limitations.

**Current status:** no implementation, calibration or validation performed.

## 12. Giới hạn và câu hỏi mở

1. Chưa chọn waterbody/catchment của dự án.
2. Chưa thu thập/QA dữ liệu quan trắc địa phương.
3. Chưa duyệt nutrient/DO equations hoặc parameters.
4. Hydrodynamics, sediment nutrient release, food-web interactions và species-specific toxicity nằm ngoài conceptual chain đơn giản.
5. N vs P limitation phụ thuộc từng thủy vực; không mặc định một nutrient luôn chi phối.
6. Climate, temperature, stratification, residence time, salinity và mixing có thể thay đổi kết quả.
7. Model class (GAMA rules, process model, hybrid, input-output) còn là quyết định theo T003/T004.

## 13. Tài liệu tham khảo và lịch sử thay đổi

### References
1. U.S. Environmental Protection Agency, “Basic Information on Nutrient Pollution.” https://www.epa.gov/nutrientpollution/basic-information-nutrient-pollution
2. U.S. Environmental Protection Agency, “Sources and Solutions: Agriculture.” https://www.epa.gov/nutrientpollution/sources-and-solutions-agriculture
3. U.S. Environmental Protection Agency, “What Causes HABs.” https://www.epa.gov/habs/what-causes-habs
4. NOAA National Ocean Service, “What is eutrophication?” https://oceanservice.noaa.gov/facts/eutrophication.html
5. NOAA National Ocean Service, “What is nutrient pollution?” https://oceanservice.noaa.gov/facts/nutpollution.html
6. U.S. Geological Survey, “Nutrients and Eutrophication.” https://www.usgs.gov/mission-areas/water-resources/science/nutrients-and-eutrophication

### Change log
| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-08 | Initial illustrative dossier; no project-specific data/model result claimed |

### Sign-off
- Scientific reviewer: PENDING
- Data/provenance reviewer: PENDING
- Model/integration reviewer: PENDING
- Approval: NOT APPROVED — example only
