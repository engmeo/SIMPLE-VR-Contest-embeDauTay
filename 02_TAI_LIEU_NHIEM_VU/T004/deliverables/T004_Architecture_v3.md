# T004 — Kiến trúc hệ thống THE INFINITE EARTH: THE NEXUS

**Phiên bản:** 3.1  
**Ngày:** 06-12-2026  
**Ngôn ngữ:** Tiếng Việt  
**Trạng thái:** Bản kiến trúc tham chiếu mở rộng hệ sinh thái công cụ chuyên ngành — chưa xác nhận các công cụ đã được cài, tích hợp, chạy hoặc nghiệm thu.

> **Quy tắc đọc:** `ĐÃ CÓ THEO TÀI LIỆU` nghĩa là chức năng được mô tả trong tài liệu chính thức của nền tảng; không tự động chứng minh nó đã được cài trên máy dự án. `ĐỀ XUẤT` là thiết kế cho dự án. `TBD / CẦN XÁC MINH` là quyết định hoặc bằng chứng còn thiếu. Không đổi trạng thái thành `VERIFIED` nếu chưa có log, commit, cấu hình hoặc kết quả kiểm thử truy xuất được.

---

## 1. Mục tiêu và phạm vi bàn giao

T004 xác định cách các thành phần của THE INFINITE EARTH: THE NEXUS phối hợp để tạo một Virtual Universe (vũ trụ ảo) tương tác: người chơi thao tác trong Unity/XR; GAMA chạy mô hình tác nhân và trạng thái môi trường; SIMPLE WebPlatform điều phối phiên và chuyển tiếp thông điệp; dữ liệu khoa học/GIS đi qua quy trình kiểm tra và chuẩn hóa; kết quả được hiển thị và ghi nhận.

Tài liệu phải giúp một thành viên mới trả lời được:

1. Thành phần nào chịu trách nhiệm cho chức năng nào?
2. Thành phần chạy ở đâu, phụ thuộc thành phần nào?
3. Editor kết nối với nhau bằng công cụ nào, và runtime trao đổi dữ liệu qua đường nào?
4. Dữ liệu khoa học/GIS được kiểm tra, chuyển đổi và đưa vào mô hình ra sao?
5. Tám world có những trạng thái nào và có thể trao đổi biến/sự kiện gì?
6. Khi kết nối, dữ liệu, mô hình hoặc XR gặp lỗi thì cần kiểm tra ở đâu?
7. Những việc nào đã có bằng chứng, việc nào mới là kế hoạch?

### 1.1 Ngoài phạm vi

T004 không thay thế:
- T009 — từ điển biến và định nghĩa đại lượng khoa học.
- T010 — hợp đồng liên kết giữa các world.
- T110–T113 — schema, ingestion, transport và adapter chi tiết.
- T083–T088 — thiết kế và triển khai mô hình GAMA.
- T101–T109 — scene, asset, tương tác và tối ưu Unity/XR.
- Hồ sơ thẩm định khoa học và kiểm thử chuyên ngành.

T004 chỉ xác định vị trí, trách nhiệm, ranh giới và các interface mà những nhiệm vụ trên phải tuân theo.

## 2. Quy ước trạng thái và mức độ chắc chắn

| Nhãn | Ý nghĩa | Điều kiện sử dụng |
|---|---|---|
| **BASELINE DOC** | Năng lực/luồng được tài liệu nền tảng mô tả | Có nguồn tài liệu chính thức; vẫn phải kiểm tra phiên bản thực tế |
| **PRESENT** | Có thành phần hoặc mã nguồn trong repository | Có đường dẫn và commit cụ thể |
| **CONFIGURED** | Đã cấu hình trong môi trường dự án | Có file cấu hình hoặc ảnh/log xác minh |
| **TESTED** | Đã chạy kiểm thử | Có test case, kết quả và môi trường chạy |
| **PROPOSED** | Đề xuất kiến trúc cho dự án | Chưa coi là triển khai |
| **TBD / NEEDS CONFIRMATION** | Chưa có đủ dữ liệu để quyết định | Phải ghi người phụ trách và điều kiện đóng |
| **BLOCKED** | Không thể tiếp tục vì phụ thuộc/lỗi | Ghi nguyên nhân và điều kiện gỡ chặn |

**Không suy diễn trạng thái:** tài liệu SIMPLE nói một menu tồn tại không có nghĩa menu đó đã được cài trong máy của dự án; một package xuất hiện trong sơ đồ không có nghĩa đã có trong build.

## 3. Kiến trúc tổng thể

### 3.1 Các lớp kiến trúc

| Lớp | Thành phần | Trách nhiệm chính | Không nên giao cho lớp này |
|---|---|---|---|
| Trải nghiệm | Unity 6, XR runtime, headset | Scene, render 3D, UI, tương tác, âm thanh và phản hồi trực quan | Tự tính lại kết quả khoa học mà GAMA/domain solver sở hữu |
| Điều phối phiên và truyền thông điệp | SIMPLE WebPlatform | Quản lý phiên/player, Admin UI, relay/protocol translation giữa GAMA và Unity | Thay thế mô hình môi trường hoặc solver khoa học |
| Mô phỏng tác nhân | GAMA/GAML + SIMPLE GAMA Plugin | Agent, quy tắc, experiment lifecycle, trạng thái và sự kiện mô phỏng | Render VR hoặc làm kho dữ liệu GIS tổng quát |
| Dữ liệu không gian | QGIS/GDAL và pipeline GIS | Kiểm tra, reprojection, clip, raster/vector processing, CRS và metadata | Thay thế mô hình mô phỏng |
| Tính toán khoa học chuyên ngành | Domain model/solver adapters | Chạy mô hình chuyên ngành khi cần độ trung thực vượt quá mô hình GAMA | Được giả định là một phần có sẵn của SIMPLE |
| Tài nguyên 3D | Blender và asset pipeline | Tạo, tối ưu, đóng gói mesh, texture, material, collider | Là nguồn sự thật cho dữ liệu khoa học |
| Quan sát và chất lượng | Logging, test harness, evidence | Log, metrics, trace, test report và khả năng tái lập | Chỉ lưu ảnh chụp mà không có phiên bản/cấu hình đi kèm |

### 3.2 Sơ đồ runtime chuẩn SIMPLE

**Luồng chuẩn cần nhớ: Unity không mặc định mở WebSocket trực tiếp tới GAMA Server. WebPlatform là lớp trung gian runtime.**

- WebPlatform kết nối outbound tới GAMA Server qua cổng GAMA WebSocket.
- Unity/Headset kết nối inbound tới WebPlatform qua cổng Headset WebSocket.
- Admin UI kết nối tới WebPlatform qua cổng Monitor WebSocket.
- GAMA Plugin mở rộng GAMA/GAML; Unity package/template hỗ trợ authoring và client runtime. Các menu trong hai editor không phải bằng chứng về một kết nối peer-to-peer giữa hai editor.

| Kênh | Cổng mặc định theo tài liệu | Hướng kết nối | Vai trò |
|---|---:|---|---|
| GAMA Server | `1000` | WebPlatform → GAMA | Giao tiếp GAMA Server |
| Headset | `8080` | Unity/Headset → WebPlatform | Player connection và dữ liệu phiên |
| Monitor | `8001` | Admin UI ↔ WebPlatform | Lệnh quản trị và trạng thái |
| HTTP app | `8000` | Browser → WebPlatform | Web application; xác minh theo cấu hình release |

Các cổng trên là giá trị mặc định được tài liệu WebPlatform mô tả, không phải cam kết rằng môi trường dự án đang dùng đúng các cổng đó.

### 3.3 Thành phần và quyền sở hữu trạng thái

| Dữ liệu/trạng thái | Nguồn chuẩn đề xuất | Bên tiêu thụ |
|---|---|---|
| Agent state, quy tắc và simulation time | GAMA | WebPlatform, adapter, Unity |
| Player pose/input | Unity XR runtime | Unity client, WebPlatform, GAMA theo API |
| Session/player lifecycle | WebPlatform phối hợp GAMA experiment | Admin UI, Unity client |
| CRS, đơn vị, provenance của dataset | Data/GIS pipeline và metadata registry | Domain adapter, GAMA |
| Mesh/material/LOD/collider | Asset source + Unity import settings | Unity |
| Kết quả solver chuyên ngành | Solver tương ứng + output adapter | GAMA hoặc visualization adapter |
| UI state/visual-only animation | Unity | Người chơi; không ghi đè simulation truth |

Mỗi biến có đúng một nguồn chuẩn (source of truth) cho từng phạm vi. Nếu Unity chỉ nội suy animation để hiển thị, phải ghi rõ đó là visual interpolation, không phải thay đổi trạng thái mô phỏng.

## 4. Hai loại tích hợp phải tách biệt

### 4.1 Editor / Tooling Integration

**Phía GAMA IDE**
- Tài liệu SIMPLE GAMA Setup mô tả cài plugin từ update site của `simple.toolchain`.
- Sau khi cài và khởi động lại GAMA, menu `UnityVR` xuất hiện theo workflow được tài liệu mô tả.
- Plugin bổ sung các thành phần GAML như species/type/operator/action phục vụ liên kết Unity. Tên experiment type/API phải kiểm tra theo đúng release; tài liệu có khác biệt giữa `VR_Experiment` và `unity` ở các nhánh/tài liệu khác nhau.

**Phía Unity Editor**
- Unity Template VR cung cấp cấu trúc project, scene, prefab và logic kết nối như `ConnectionManager`.
- Repository `SIMPLE-Unity-Plugin` mô tả menu `GAMA → GAMA Panel`, `Setup Scene`, `Generate Preview from GAMA`, cấu hình visual cho species và kiểm tra kết nối ở Play Mode.
- Đây là các thao tác authoring/configuration. Cần xác nhận package đang dùng là plugin độc lập hay template/toolchain tương ứng; không cài trộn nhiều nhánh chỉ vì tên menu giống nhau.

**Geometry authoring/import/export**
- Import/export geometry là thao tác authoring hoặc trao đổi asset theo workflow cụ thể.
- Không được xem một lần import geometry thành công là bằng chứng geometry đang đồng bộ realtime.
- Ghi rõ plugin version, định dạng, CRS, scale/origin và bước thao tác thực tế.

### 4.2 Runtime Integration

Luồng tương tác tham chiếu:

1. Operator mở GAMA, WebPlatform và Unity/VR client theo cấu hình.
2. Admin UI chọn learning package/experiment và gửi lệnh launch tới WebPlatform.
3. WebPlatform giao tiếp với GAMA Server để nạp/điều khiển experiment.
4. Unity client kết nối tới WebPlatform và đăng ký player/session.
5. GAMA phát simulation output; WebPlatform chuyển dữ liệu phù hợp tới Unity client.
6. Người chơi thao tác trong Unity/XR; client gửi interaction/action qua WebPlatform.
7. WebPlatform chuyển tiếp thông điệp tới GAMA; GAMA cập nhật model state.
8. State/event mới được chuyển về Unity và Admin UI.
9. Khi kết thúc, player/session được đóng; log và kết quả được lưu theo quy tắc dự án.

Đây là sequence logic. Handshake và thứ tự connect có thể phụ thuộc release và việc headset kết nối trước hay sau khi experiment launch. Contract message cụ thể phải lấy từ WebSocket API reference của phiên bản đang triển khai.

### 4.3 Cách kiểm tra khi menu không xuất hiện

| Hiện tượng | Kiểm tra theo thứ tự |
|---|---|
| Không có menu `UnityVR` trong GAMA | Đúng GAMA version chưa; plugin có cài thành công chưa; update site/release có tương thích không; đã restart IDE chưa |
| Không có `GAMA Panel` trong Unity | Đúng Unity package/template chưa; Package Manager có resolve thành công không; menu thuộc đúng repository/version không |
| Menu có nhưng preview không chạy | Kiểm tra experiment đang mở/chạy, plugin version, model API và log của editor |
| Unity Play Mode không kết nối | Kiểm tra WebPlatform đang chạy, địa chỉ host, port 8080, firewall và trạng thái client |
| GAMA không nhận tương tác | Kiểm tra WebPlatform → GAMA port 1000, player lifecycle và message contract |

## 5. Pipeline dữ liệu khoa học, GIS và mô hình chuyên ngành

### 5.1 Pipeline chuẩn

**Nguồn dữ liệu → kiểm tra → chuẩn hóa → adapter → mô hình → kết quả → visualization/đánh giá**

1. **Nguồn:** dữ liệu quan trắc, API, CSV, GeoJSON, shapefile, GeoTIFF/COG, NetCDF/GRIB/Zarr hoặc output mô hình.
2. **Validation:** kiểm tra schema, kiểu dữ liệu, missing values, license, thời gian, CRS, đơn vị và phạm vi giá trị.
3. **Normalization:** chuyển hệ tọa độ, đơn vị, độ phân giải, time-step và quy ước trục/scale.
4. **Domain adapter:** ánh xạ dữ liệu vào biến môi trường/agent của GAMA hoặc định dạng đầu vào solver.
5. **Execution:** GAMA chạy agent-based logic; solver chuyên ngành chạy phần vật lý/chuyên môn nếu được lựa chọn.
6. **Output adapter:** chuẩn hóa kết quả, metadata, uncertainty, provenance và trạng thái job.
7. **Visualization adapter:** ánh xạ entity/field/event sang prefab, material, terrain, particle hoặc UI trong Unity.
8. **Evidence:** lưu input revision, model version, config, seed, log, output và kết quả kiểm định.

### 5.2 Phân công công cụ theo chức năng

| Công cụ/định dạng | Vai trò phù hợp | Không nên hiểu nhầm |
|---|---|---|
| QGIS / GDAL | Xử lý GIS, reprojection, raster/vector, clip, resampling, metadata | Không phải solver mô phỏng mọi quá trình môi trường |
| GeoPackage / GeoJSON | Dữ liệu vector và trao đổi lớp GIS | Không thay thế metadata khoa học đầy đủ |
| GeoTIFF / COG | Raster địa hình, lớp môi trường và dữ liệu không gian | Phải ghi CRS, resolution, nodata, unit |
| NetCDF-CF / Zarr / GRIB | Chuỗi dữ liệu khí tượng/khí hậu và dữ liệu đa chiều | Cần xử lý time coordinate, variable, unit, grid |
| CSV / Parquet | Bảng quan trắc, time series, kết quả dạng bảng | Cần schema và encoding rõ |
| glTF / GLB / FBX | Asset 3D | Cần thống nhất scale, origin, material và license |
| JSON | Control/message payload nhỏ | Không gửi raster/NetCDF lớn như một JSON blob qua WebSocket |

### 5.3 Adapter boundary

- **Input adapter:** đọc nguồn, validate, chuẩn hóa CRS/unit/time và tạo payload cho model.
- **Scientific solver adapter:** chuẩn bị input, gọi solver, theo dõi trạng thái job, parse output và ghi provenance.
- **GAMA adapter:** ánh xạ output solver/dataset thành agent/environment attributes và GAMA events.
- **SIMPLE transport adapter:** ánh xạ GAMA state/event sang message contract tương thích WebPlatform.
- **Unity visualization adapter:** ánh xạ entity/attribute sang prefab/material/animation/visual rule.
- **Output/evaluation adapter:** lưu metrics, snapshots, events, logs và báo cáo kiểm thử.

### 5.4 Xử lý mô hình tính toán nặng

**ĐỀ XUẤT, không phải thành phần SIMPLE có sẵn:** nếu các solver chuyên ngành chạy lâu hoặc cần batch, có thể bổ sung Scientific Job Orchestrator (dịch vụ điều phối tác vụ khoa học) tách biệt với WebPlatform.

Orchestrator có thể quản lý job queue, adapter, timeout, trạng thái job, artifact và provenance. Nó không thay thế đường runtime SIMPLE giữa Unity ↔ WebPlatform ↔ GAMA. Unity frame loop không được chờ solver nặng; GAMA tick tương tác cũng không nên bị khóa bởi tác vụ batch.

Raster/NetCDF/time-series lớn nên lưu thành artifact và truyền reference/metadata; chỉ gửi qua WebSocket các state/event cần thiết cho phiên tương tác.

## 6. Tám thế giới và quan hệ liên thế giới

Các mô tả dưới đây là **phạm vi nội dung dự án**. Công cụ chuyên ngành nêu trong cột mô hình là ứng viên để đánh giá, không phải xác nhận đã tích hợp.

| World | Phạm vi nội dung | Dữ liệu/biến điển hình | Mô hình/công cụ ứng viên | Ranh giới cần giữ |
|---|---|---|---|---|
| **AQUA** | Nước, chất lượng nước, ô nhiễm, vi nhựa và hệ sinh thái thủy sinh | Lưu lượng, mưa, nhiệt độ nước, chất lượng nước, tải lượng ô nhiễm, rác nổi | SWAT+ cho lưu vực/đầu vào nước; mô hình thủy động lực/chất lượng nước hoặc rác biển cần chọn riêng | Dữ liệu hải dương nền không tự động mô tả phân bố vi nhựa/rác |
| **GAIA** | Rừng, đa dạng sinh học, sinh cảnh và phục hồi hệ sinh thái | Land cover, habitat quality, connectivity, biomass, disturbance | InVEST và dữ liệu viễn thám/GIS | Kết quả phụ thuộc độ phân giải, giả định sinh thái và dữ liệu hiệu chỉnh |
| **TERRA** | Đất, xói mòn, dinh dưỡng, nông nghiệp và suy thoái đất | Soil type, slope, soil moisture, erosion, nutrient load | SWAT+, QGIS/GDAL và mô hình đất phù hợp | Không coi lớp raster đất là kết quả mô phỏng nếu chưa có mô hình/quy tắc |
| **NOVA** | Đô thị, ngập, thoát nước, đảo nhiệt và không gian xanh | Rainfall, drainage, imperviousness, water depth, land surface temperature | EPA SWMM cho thoát nước/ngập; ENVI-met cho vi khí hậu đô thị | SWMM và ENVI-met giải quyết các bài toán khác nhau; cần ghép qua biến/đơn vị rõ |
| **ATMOS** | Khí quyển, phát thải, khí tượng và chất lượng không khí | Emission, wind, temperature, pollutant concentration, dispersion | CAMS/ERA5 làm nguồn dữ liệu; solver phân tán cục bộ cần lựa chọn riêng | Reanalysis/forecast không tự thay thế mô hình dispersion tại địa điểm |
| **INFERNO** | Biến đổi khí hậu, nhiệt, hạn hán, băng tan và thích ứng | Temperature anomaly, drought index, extreme events, climate scenario | CMIP6 làm forcing/scenario; chỉ số khí hậu và mô hình tác động phù hợp | Kịch bản khí hậu không đồng nghĩa dự báo chính xác cho một điểm nhỏ |
| **OMEGA** | Chất thải, tái chế, vật liệu, tuần hoàn và vòng đời | Waste flow, collection rate, material recovery, emissions, lifecycle impact | openLCA cho đánh giá vòng đời; GAMA cho hành vi/tác nhân và dòng vật liệu | openLCA là LCA, không phải mô hình agent logistics mặc định |
| **ENERGIA** | Năng lượng tái tạo, nhu cầu, cung ứng, lưu trữ và ổn định lưới | Demand, generation, capacity, storage, grid mix, emission factor | PyPSA cho hệ thống năng lượng và tối ưu lưới | Cần xác định độ chi tiết lưới và giả định vận hành |


### 6.3 Hệ sinh thái công cụ chuyên ngành cho từng world

Mỗi world được phân rã theo chuỗi **nguồn dữ liệu → tiền xử lý → mô hình/solver → phân tích/hiệu chỉnh → adapter → GAMA/Unity**. Đây là bản đồ lựa chọn công cụ, không phải yêu cầu cài tất cả cùng lúc. Nhãn **Ưu tiên** nghĩa là shortlist ứng viên; **Bổ trợ** là công cụ cho bài toán hẹp; **TBD** là phải chốt theo địa điểm, dữ liệu, độ phân giải, license và năng lực nhóm. Tất cả công cụ domain dưới đây là PROPOSED/CANDIDATE cho tới khi có bằng chứng cấu hình, adapter và kiểm thử trong repository.

#### AQUA — Nước, thủy văn, chất lượng nước, rác và vi nhựa

| Lớp | Công cụ / nguồn dữ liệu | Vai trò và ranh giới |
|---|---|---|
| Dữ liệu nền | Copernicus Marine, EMODnet, GEBCO, HydroSHEDS, trạm đo địa phương | Dòng chảy, sóng, độ sâu, bờ biển, lưu vực và quan trắc. NetCDF/CF, GeoTIFF, vector, CSV. Dataset nền không tự mô phỏng rác/vi nhựa. |
| Lưu vực | **SWAT+**, QSWAT+ (QGIS) | Cân bằng nước, dòng chảy, xói mòn, bùn cát, dinh dưỡng, quản lý lưu vực. Không phải solver thủy động lực cửa sông/ven biển. |
| Thủy động lực | **Delft3D FM / Delft3D 4**; HEC-RAS cho sông phù hợp | Dòng chảy, sóng, mực nước, bùn cát. Cần bathymetry, lưới, điều kiện biên và hiệu chỉnh. |
| Chất lượng nước | **D-Water Quality (Delft3D)**; WASP hoặc CE-QUAL-W2 tùy thủy vực | Oxy, dinh dưỡng, tảo, chất hữu cơ và chất ô nhiễm. Chọn theo thủy vực, số chiều và quá trình cần mô phỏng. |
| Hạt trôi/rác nổi | **OpenDrift**, OpenOil, Delft3D-PART | Quỹ đạo hạt theo dòng/gió/sóng, beaching/stranding. OpenDrift là framework quỹ đạo; phải định nghĩa đặc tính hạt, nổi/chìm và phân rã; không mặc định là mô hình vi nhựa hoàn chỉnh. |
| Phân tích/adapter | Python (xarray, pandas, SciPy), QGIS/GDAL, Jupyter; adapter Python CLI/API đề xuất | QA/QC, hiệu chỉnh, uncertainty; chuyển thành WaterState, pollutant field, particle layer. Raster lớn lưu artifact COG/NetCDF, WebSocket chỉ gửi metadata/state nhỏ. |

**Prototype AQUA:** SWAT+ nếu có lưu vực; QGIS/GDAL; chọn một solver thủy động lực theo miền nghiên cứu; OpenDrift cho hạt trôi. Chất lượng nước chuyên sâu và vi nhựa là bài toán riêng cần đặc tả.

#### GAIA — Rừng, đa dạng sinh học, sinh cảnh và phục hồi

| Lớp | Công cụ / nguồn dữ liệu | Vai trò và ranh giới |
|---|---|---|
| Viễn thám | Sentinel-1/2, Landsat, MODIS; **Google Earth Engine (GEE)**; QGIS/SNAP | Phân loại land cover, biến động rừng, cháy, chỉ số thực vật. Phải kiểm định mẫu; cloud mask, mùa vụ và độ phân giải ảnh ảnh hưởng kết quả. |
| Dịch vụ hệ sinh thái | **InVEST**: Habitat Quality, Carbon Storage, Crop Pollination, Water Yield, Sediment/Nutrient Delivery, Coastal Blue Carbon... | Định lượng/lập bản đồ dịch vụ hệ sinh thái. Dựa trên giả định/hàm sản xuất; không thay mô hình quần thể chi tiết. |
| Kết nối sinh cảnh | **Circuitscape**, Omniscape, Linkage Mapper | Hành lang sinh thái theo resistance surface. Phụ thuộc resistance surface và định nghĩa loài. |
| Ưu tiên bảo tồn | **Marxan / Marxan with Zones** | Chọn khu vực theo mục tiêu, chi phí và ràng buộc; là công cụ hỗ trợ quyết định không gian, không tự dự báo động lực sinh thái. |
| Dữ liệu loài/đánh giá | GBIF, IUCN Red List, eBird/nguồn địa phương; R/Python, spatial cross-validation, field survey | Occurrence, taxonomy, tình trạng bảo tồn; kiểm tra thiên lệch lấy mẫu, license, độ chính xác theo lớp/không gian. |
| Adapter | GIS/Python adapter | Đưa habitat, biomass/carbon, corridor, disturbance thành raster/vector artifact và GAMA/Unity state; phân biệt quan sát, kết quả mô hình và trạng thái agent. |

**Prototype GAIA:** Sentinel/Landsat + GEE hoặc QGIS; InVEST cho habitat/ecosystem services; Circuitscape nếu cần hành lang sinh thái. Marxan chỉ thêm khi có bài toán quy hoạch bảo tồn.

#### TERRA — Đất, nông nghiệp, xói mòn và suy thoái

| Lớp | Công cụ / nguồn dữ liệu | Vai trò và ranh giới |
|---|---|---|
| Dữ liệu nền | SoilGrids/ISRIC, FAO, DEM, Sentinel/Landsat, khảo sát địa phương | Soil texture, organic carbon, slope, land cover, moisture proxy. Dữ liệu toàn cầu không thay khảo sát địa phương. |
| Tiền xử lý | QGIS, GDAL, GRASS GIS, SAGA GIS | Terrain derivatives, watershed, raster algebra, soil maps. Ghi CRS, resampling, resolution, NoData. |
| Xói mòn | **RUSLE2**, **WEPP**, RHEM cho rangeland | Soil loss/runoff/erosion. RUSLE2 không mô tả đầy đủ mọi quá trình vận chuyển bùn cát; WEPP cần nhiều tham số. |
| Thủy văn/dinh dưỡng | **SWAT+** | Nước, nutrient, sediment, land management. Chọn quy mô lưu vực và hiệu chỉnh. |
| Cây trồng | **APSIM**, **DSSAT** khi cần | Sinh trưởng, năng suất, lịch mùa vụ, stress. Không cần nếu gameplay chỉ dùng soil-health indicator. |
| Độ ẩm/khô hạn/hiệu chỉnh | ERA5-Land, SMAP, Sentinel-1, trạm đo; SWAT-CUP/R-SWAT; Python/R | Soil-moisture forcing/indicator; sensitivity, calibration, uncertainty, validation. Không biến chỉ số nguy cơ thành lượng vật chất nếu chưa định nghĩa. |
| Adapter | Python GIS/model adapter | SoilState, erosion risk, nutrient/crop state qua raster/time series + metadata. |

**Prototype TERRA:** QGIS/GDAL + SWAT+ cho watershed/soil-water-nutrient; RUSLE2 hoặc WEPP cho câu hỏi xói mòn rõ ràng. APSIM/DSSAT chỉ thêm khi cần năng suất/cây trồng.

#### NOVA — Đô thị, ngập, thoát nước, đảo nhiệt và không gian xanh

| Lớp | Công cụ / nguồn dữ liệu | Vai trò và ranh giới |
|---|---|---|
| Dữ liệu đô thị | Building footprints, road network, DEM/LiDAR, land cover, dữ liệu quy hoạch | Hình học, cao độ, bề mặt không thấm, mạng đường. Thống nhất vertical datum, CRS, building height, LOD. |
| Mưa–thoát nước | **EPA SWMM** | Runoff, drainage network, storage, LID/green infrastructure, water quality. Là mô hình mạng thoát nước, không thay solver thủy lực 2D toàn mặt đất. |
| Ngập mặt đất/sông | **HEC-RAS 2D**, LISFLOOD-FP hoặc solver phù hợp | 1D/2D flood routing, depth, velocity, inundation. Cần terrain, mesh, roughness, boundary conditions và calibration. |
| Vi khí hậu | **ENVI-met**; PALM-4U/WRF tùy scale | Tương tác bề mặt–cây–không khí, nhiệt, gió, bức xạ, tiện nghi nhiệt. ENVI-met hợp micro-scale, tính toán tốn thời gian; không thay mô hình khí hậu vùng. |
| Tòa nhà | **EnergyPlus**, OpenStudio | Năng lượng công trình, tải nhiệt/lạnh, envelope/shading. Không thay mô hình lưới điện thành phố. |
| Không gian xanh | InVEST Urban Cooling/Urban Flood Risk Mitigation; GEE/QGIS | Dịch vụ hệ sinh thái đô thị, giữ nước, làm mát; không thay solver vi khí hậu/thoát nước vật lý. |
| Adapter | GIS raster/vector + time-series adapter | Flood depth, heat field, exposure, accessibility → COG/NetCDF/CSV → Unity overlay/terrain; đồng bộ timestep giữa solver. |

**Prototype NOVA:** SWMM cho drainage; HEC-RAS 2D nếu cần ngập mặt đất; ENVI-met cho một khu vực vi khí hậu nhỏ. EnergyPlus chỉ thêm khi có nội dung công trình/năng lượng tòa nhà.

#### ATMOS — Khí quyển, phát thải, khí tượng và chất lượng không khí

| Lớp | Công cụ / nguồn dữ liệu | Vai trò và ranh giới |
|---|---|---|
| Khí tượng nền | **ERA5 / ERA5-Land**, trạm khí tượng | Gió, nhiệt, độ ẩm, mưa, bức xạ, điều kiện biên. ERA5 có lưới toàn cầu cỡ hàng chục km; không đại diện trực tiếp street canyon. |
| Thành phần khí quyển | **CAMS** forecasts/reanalysis; trạm quan trắc | Aerosol, ozone, NO₂ và thành phần khí quyển theo sản phẩm; không thay mô hình phát tán nguồn thải cục bộ. |
| Kiểm kê phát thải | EDGAR/EMEP hoặc kiểm kê địa phương; MOVES/COPERT cho giao thông khi phù hợp | Emission inventory theo sector/source. Ghi năm cơ sở, phương pháp, độ phân giải, hệ số phát thải. |
| Phát tán cục bộ | **AERMOD**; CALPUFF khi bài toán phù hợp | Nồng độ do nguồn thải theo khí tượng/địa hình. Chọn theo guideline, địa hình, khoảng cách và loại nguồn. |
| Hóa học khu vực | **CMAQ**, WRF-Chem | Hóa học–vận chuyển–lắng đọng đa chất ô nhiễm; tính toán và dữ liệu đầu vào nặng, không phải MVP mặc định. |
| Quan trắc/QA/adapter | OpenAQ nếu coverage phù hợp, trạm địa phương, Python/R; Air-quality field adapter | So sánh model/observation; đưa pollutant concentration, plume/heatmap sang Unity và GAMA exposure. Không đổi concentration thành AQI nếu thiếu chuẩn, breakpoint và averaging period. |

**Prototype ATMOS:** ERA5 + CAMS làm nền; AERMOD nếu câu hỏi là nguồn thải cục bộ phù hợp. CMAQ/WRF-Chem là hướng khu vực nâng cao. Phải chốt chuẩn AQI và averaging period.

#### INFERNO — Khí hậu, cực đoan, hạn hán, nóng lên và thích ứng

| Lớp | Công cụ / nguồn dữ liệu | Vai trò và ranh giới |
|---|---|---|
| Kịch bản | **CMIP6 qua ESGF** | Ensemble mô hình khí hậu, SSP/forcing. CMIP6 là tập hợp output mô hình, không phải một solver duy nhất. |
| Lịch sử/baseline | ERA5, ERA5-Land, station observations | Baseline và đánh giá sai lệch; reanalysis cũng có bias/độ phân giải giới hạn. |
| Tác động liên ngành | **ISIMIP** protocols/data; impact models theo nước/cây trồng/hệ sinh thái | Đưa forcing khí hậu vào mô hình tác động. ISIMIP là framework/data/protocol, không phải impact solver. |
| Xử lý khí hậu | **xclim**, xarray, CDO/NCO | Climate indices, aggregation, bias adjustment, ensemble processing. Công bố baseline, threshold và bias-correction method. |
| Cực đoan/downscaling | Climpact/ETCCDI indices, Python/R; statistical downscaling hoặc WRF | Heatwave, extreme precipitation, drought, regional forcing. Downscaling không tự tạo độ chính xác; cần đánh giá độc lập. |
| Adapter | Climate scenario adapter | Climate forcing/heat/drought indicators sang AQUA/GAIA/TERRA/NOVA/ENERGIA; giữ model, SSP, time window, baseline, ensemble member. |

**Prototype INFERNO:** ESGF/CMIP6 + ERA5 baseline + xarray/xclim; đưa kịch bản có metadata sang các world. WRF/downscaling chỉ khi có yêu cầu và năng lực tính toán.

#### OMEGA — Chất thải, vật liệu, tái chế và kinh tế tuần hoàn

| Lớp | Công cụ / nguồn dữ liệu | Vai trò và ranh giới |
|---|---|---|
| Dòng vật liệu | Thống kê rác địa phương, Eurostat/World Bank/UN datasets tùy khu vực | Thành phần rác, phát sinh, thu gom, xử lý, tái chế. Dữ liệu quốc gia không đại diện chính xác cấp phường/quận. |
| LCA | **openLCA** + database phù hợp (ví dụ ecoinvent nếu license cho phép) | Tác động vòng đời, so sánh kịch bản. Phần mềm và database có license riêng; không mặc định database miễn phí. |
| LCA lập trình | **Brightway** (Python) | Workflow LCA tự động hóa, sensitivity/scenario; quản lý database, method version, process mapping. |
| Waste treatment | **EASETECH** hoặc model theo công nghệ/dòng rác | Xử lý chất thải, công nghệ, phát thải, thu hồi; chọn theo loại rác và phạm vi địa lý. |
| Material Flow Analysis | **STAN** hoặc Python/pandas custom MFA | Cân bằng vật chất giữa hộ gia đình, thu gom, phân loại, tái chế, chôn lấp. Phân biệt khối lượng ướt/khô và kiểm tra mass balance. |
| Hành vi/logistics | GAMA agents; OR-Tools/VRP solver nếu tối ưu tuyến | Phân loại, tham gia thu gom, tuyến xe, điểm tập kết. GAMA mô phỏng hành vi; tối ưu tuyến là bài toán riêng. |
| Adapter | Material-flow adapter | Waste generation, collection, recovery, landfill, emissions qua CSV/Parquet/GeoPackage; chuẩn hóa kg/tấn, wet/dry basis, thời gian, taxonomy. |

**Prototype OMEGA:** GAMA cho hành vi + MFA có kiểm tra cân bằng khối lượng; openLCA để so sánh tác động vòng đời khi có inventory/database hợp lệ. Brightway nếu cần tự động hóa Python.

#### ENERGIA — Nguồn điện, lưới, lưu trữ và chuyển dịch năng lượng

| Lớp | Công cụ / nguồn dữ liệu | Vai trò và ranh giới |
|---|---|---|
| Dữ liệu hệ thống | Load/generation/plant/network data, ERA5, dữ liệu vận hành địa phương | Phụ tải, công suất, phát điện, thời tiết, topology; kiểm tra quyền truy cập dữ liệu vận hành. |
| Quy hoạch/tối ưu | **PyPSA**, **Calliope**, **oemof.solph** | Capacity expansion, dispatch, storage, sector coupling, network constraints. Kết quả phụ thuộc giả định, độ phân giải và solver. |
| Phân tích lưới | **pandapower**, MATPOWER | Power flow, short circuit, network analysis; không đồng nghĩa tối ưu quy hoạch dài hạn. |
| Công trình/phụ tải | EnergyPlus/OpenStudio | Nhu cầu năng lượng tòa nhà; không thay mô hình vận hành toàn lưới. |
| Năng lượng tái tạo | NREL SAM, PVWatts, solar/wind resource datasets | Profile PV/wind/storage theo công nghệ/địa điểm; kiểm tra giả định thiết bị, suy hao, vị trí. |
| Solver tối ưu | **HiGHS**, CBC hoặc solver thương mại | LP/MILP/QP tùy framework; chọn theo license, kích thước và tính năng. |
| Adapter | Energy system adapter | Generation, demand, storage SOC, grid mix, emission factor → time series/network summary → GAMA/Unity. Không gửi lưới chi tiết tần suất cao nếu trải nghiệm không cần. |

**Prototype ENERGIA:** PyPSA cho hệ thống/lưới và tối ưu; pandapower cho phân tích lưới phân phối; SAM/PVWatts tạo profile PV khi cần. Không lấy lưới châu Âu làm đại diện Việt Nam nếu chưa thay topology và tham số.

### 6.4 Nền tảng dùng chung cho nhiều world

| Năng lực | Công cụ/chuẩn ứng viên | World | Quy tắc |
|---|---|---|---|
| GIS/ETL | QGIS, GDAL, GRASS GIS, SAGA GIS | Cả 8 | Chuẩn CRS, resolution, NoData, metadata; pipeline tái lập |
| Ảnh vệ tinh | Google Earth Engine, ESA SNAP, rasterio/rioxarray | GAIA, TERRA, NOVA, AQUA, INFERNO | GEE là dịch vụ cloud có quota/điều khoản; SNAP xử lý Sentinel tại máy |
| Dữ liệu đa chiều | xarray, netCDF4, cfgrib, Zarr, CDO, NCO | AQUA, TERRA, ATMOS, INFERNO, ENERGIA | Tuân thủ CF conventions, coordinate/time metadata, chunking |
| Phân tích | Python, pandas, NumPy, SciPy, Jupyter; R | Cả 8 | Notebook dùng khám phá; production cần script/job có test |
| Điều phối job | Scientific Job Orchestrator (PROPOSED) | World có solver nặng | Chạy async; lưu input/output/version; không khóa Unity frame loop |
| Agent-based | GAMA/GAML + SIMPLE GAMA Plugin | Cả 8 | Hành vi/agent/tương tác; không thay solver vật lý chuyên ngành |
| 3D/XR | Blender → GLB/glTF/FBX → Unity 6/XR | Cả 8 | Asset là lớp trình bày; dữ liệu khoa học giữ riêng |
| Kiểm định | pytest, Pandera/Great Expectations, model-specific validation | Cả 8 | Schema, unit, mass/energy balance, benchmark, uncertainty |

### 6.5 Quy tắc chọn công cụ — không cài cả hệ sinh thái cùng lúc

Mỗi domain owner phải tạo Tool Selection Record trước khi đưa công cụ vào build:

| Trường bắt buộc | Câu hỏi |
|---|---|
| Bài toán | Cần mô phỏng/đánh giá đại lượng nào, ở quy mô nào? |
| Độ trung thực | Indicator/gameplay abstraction hay solver vật lý/khoa học? |
| Input | Dataset, nguồn, license, CRS, unit, time-step? |
| Output | Biến, định dạng, độ phân giải, uncertainty, kích thước artifact? |
| Phương pháp | Physics-based, empirical, statistical, optimization hay agent-based? |
| Validation | Quan trắc/benchmark nào, metric nào? |
| Tích hợp | CLI, Python API, REST, file exchange hay GUI-only? |
| Vận hành | OS, CPU/RAM/GPU/HPC, thời gian chạy, dependencies? |
| Chi phí/rủi ro | License/database/cloud quota/dữ liệu nhạy cảm? |
| Quyết định | Adopt / Trial / Defer / Reject, người duyệt và ngày review? |

Ưu tiên công cụ chạy batch/headless hoặc có API/file contract ổn định. Công cụ GUI-only vẫn có thể dùng nghiên cứu nhưng không được giả định đã tự động hóa. Mỗi world chọn một vertical slice trước; các công cụ còn lại giữ candidate.

### 6.6 Luồng tích hợp chuẩn cho domain solver

```text
Dataset / API / Observation
        |
        v
Ingestion + License + Metadata Check
        |
        v
GIS / Scientific Preprocessing
        |
        v
Domain Input Adapter
        |
        +------> GAMA (agent & behavior model)
        |
        +------> Domain Solver (SWAT+, Delft3D, SWMM, ...)
                         |
                         v
               Output Adapter + QA
                         |
               Artifact Store (COG/NetCDF/Parquet)
                         |
               Small Result Contract (JSON)
                         |
                 GAMA / WebPlatform
                         |
                     Unity / XR
```

- Solver batch không chạy trong Unity main thread.
- Mỗi job có job_id, scenario_id, model_id, model_version, input_revision, config_hash, status, started_at, finished_at, artifact_uri và quality_flags.
- Unity nhận dữ liệu đủ cho hiển thị/tương tác: field tile/LOD, summary, event, timestamp và artifact reference.
- Khi người chơi đổi policy/scenario, GAMA phát command/event; orchestrator chạy async; output chỉ áp dụng khi QA đạt và scenario revision còn đúng. Không áp output cũ lên scenario mới.
- Cần cache theo input/config hash, timeout, retry, cancellation và trạng thái FAILED/STALE/INVALID.
- Kết quả hiển thị phải phân biệt OBSERVED, MODELLED, SCENARIO, ILLUSTRATIVE; không trình bày indicator minh họa như phép đo thực tế.

### 6.7 Kế hoạch triển khai theo ưu tiên

| Giai đoạn | Phạm vi | Kết quả bắt buộc |
|---|---|---|
| P0 — Nền dữ liệu | QGIS/GDAL, schema, CRS/unit/time, artifact storage | Một dataset mẫu/world, metadata và validation report |
| P1 — Một vertical slice | Chọn một world có dữ liệu và câu hỏi rõ; đề xuất TERRA hoặc NOVA | Input tái lập → solver → kiểm định → GAMA state → Unity visualization |
| P2 — Coupling | Mở rộng AQUA/GAIA/ATMOS/INFERNO theo dữ liệu | Một coupling có biến, unit, timestep, test và provenance |
| P3 — Kinh tế tuần hoàn/năng lượng | OMEGA + ENERGIA | Material/energy balance, scenario compare, KPI |
| P4 — Độ trung thực cao | Solver khu vực, ensemble, uncertainty, co-simulation | Benchmark, profiling, versioned workflow, evidence |

Thứ tự là đề xuất quản trị rủi ro, có thể đổi theo gameplay, dữ liệu và nhân lực.

### 6.8 Ma trận công cụ và trạng thái trong dự án

| Công cụ | World | Trạng thái tại thời điểm lập tài liệu |
|---|---|---|
| GAMA/GAML, SIMPLE WebPlatform, Unity 6/XR | Dùng chung | BASELINE DOC; phiên bản/cài đặt thực tế cần đối chiếu môi trường |
| QGIS/GDAL, Blender | Dùng chung | Candidate nền tảng; chưa xác nhận toàn bộ pipeline đã cấu hình |
| SWAT+, Delft3D, D-Water Quality, OpenDrift | AQUA/TERRA | PROPOSED/CANDIDATE; chưa có bằng chứng adapter/model run |
| GEE, InVEST, Circuitscape, Marxan | GAIA | PROPOSED/CANDIDATE |
| RUSLE2, WEPP, APSIM/DSSAT | TERRA | PROPOSED/CANDIDATE |
| EPA SWMM, HEC-RAS 2D, ENVI-met, EnergyPlus | NOVA | PROPOSED/CANDIDATE |
| CAMS, ERA5, AERMOD, CMAQ/WRF-Chem | ATMOS | PROPOSED/CANDIDATE |
| CMIP6/ESGF, ISIMIP, xclim, WRF | INFERNO | PROPOSED/CANDIDATE |
| openLCA, Brightway, EASETECH, STAN | OMEGA | PROPOSED/CANDIDATE |
| PyPSA, pandapower, Calliope/oemof, SAM, HiGHS | ENERGIA | PROPOSED/CANDIDATE |
| Scientific Job Orchestrator | Dùng chung | PROPOSED — cần thiết kế/triển khai nếu vertical slice chứng minh nhu cầu |

**Điều kiện nâng trạng thái:** CONFIGURED cần manifest/cấu hình; INTEGRATED cần adapter + contract trong repo; TESTED cần input/output mẫu, log, test và môi trường; VALIDATED cần benchmark/quan trắc và phương pháp do domain owner duyệt.


### 6.1 Ví dụ quan hệ nhân quả cần đánh giá

Đây là **ứng viên coupling** để T010/T126–T128 xác định chính thức; không phải toàn bộ đã được mô hình hóa:

| Nguồn → Đích | Biến/sự kiện trao đổi gợi ý | Hướng |
|---|---|---|
| TERRA → AQUA | Runoff, sediment load, nutrient load | Một chiều ban đầu |
| GAIA → TERRA | Land cover, vegetation cover, soil protection | Có thể hai chiều khi mô hình hóa phục hồi/suy thoái |
| GAIA → AQUA | Riparian cover, shade, habitat condition, runoff retention | Một chiều hoặc hai chiều tùy mô hình |
| INFERNO → AQUA | Temperature forcing, drought, precipitation/sea-level scenario nếu có | Một chiều ban đầu |
| INFERNO → GAIA | Heat/drought stress, fire-weather conditions | Một chiều ban đầu |
| INFERNO → TERRA | Soil moisture forcing, erosion risk, drought condition | Một chiều ban đầu |
| NOVA → ATMOS | Urban emissions, traffic activity, heat sources | Một chiều ban đầu |
| ATMOS → NOVA | Air-quality field, wind, heat/weather condition | Một chiều ban đầu |
| OMEGA → ATMOS | Waste treatment/landfill emissions | Một chiều ban đầu |
| OMEGA → ENERGIA | Recovered material, waste-to-energy feedstock, energy output | Một chiều ban đầu |
| ENERGIA → ATMOS | Grid emission factor, generation mix, power-sector emissions | Một chiều ban đầu |
| ATMOS/INFERNO → ENERGIA | Weather/climate forcing ảnh hưởng nhu cầu và nguồn tái tạo | Cần xác định biến và time-step |

### 6.2 Hợp đồng coupling bắt buộc

Mỗi kết nối phải có: `source_world`, `target_world`, `variable_or_event`, schema/type, unit, CRS nếu có, temporal resolution, spatial resolution, hướng truyền, trigger, synchronous/asynchronous/batch, missing/stale/conflict policy, provenance, version, owner và test case.

Không nối hai world chỉ bằng một mũi tên “có ảnh hưởng”. Phải chỉ rõ đại lượng nào được truyền, cách chuyển đổi và cách xác minh. Không mặc định tám world là tám process hoặc tám GAMA instance.

## 7. Hợp đồng dữ liệu và thông điệp

### 7.1 Metadata tối thiểu cho dataset

| Nhóm | Trường gợi ý |
|---|---|
| Định danh | `dataset_id`, `source_id`, `revision` |
| Thời gian | `observed_at`, `valid_from`, `valid_until`, `simulation_time`, timezone/time-step |
| Không gian | `geometry` hoặc `grid`, `crs`, `resolution`, `extent`, `elevation` |
| Đại lượng | `variable_id`, `quantity_kind`, `value`, `unit` |
| Chất lượng | `missingness`, `quality_flag`, `uncertainty`, `validation_status` |
| Nguồn gốc | `source_url`, license, collection method, processing history |
| Phiên bản | schema version, model version, dataset revision |

Không tự chuyển missing thành 0. Không chấp nhận dữ liệu chỉ vì parse được; phải kiểm tra đơn vị, CRS, thời gian và phạm vi giá trị.

### 7.2 Message contract runtime tối thiểu

- `message_id`: định danh duy nhất.
- `session_id`, `player_id`: định danh phiên/người chơi khi áp dụng.
- `message_type`: action, state, event, control hoặc diagnostic.
- `schema_version`: phiên bản cấu trúc.
- `timestamp` và/hoặc `simulation_time`.
- `payload`: nội dung theo schema đã định nghĩa.
- `correlation_id`: liên kết request với response/log.

Đây là **đề xuất contract ở cấp kiến trúc**, không thay thế JSON/API contract thực tế của SIMPLE. T110 phải chốt JSON Schema và mapping tới API message.

## 8. Triển khai, build boundary và cấu hình

### 8.1 Ranh giới sản phẩm

| Artifact | Đầu vào | Đầu ra | Nhóm sở hữu đề xuất |
|---|---|---|---|
| SIMPLE GAMA Plugin | Java/Eclipse/Tycho và extension source | GAMA plugin/update site | Toolchain |
| GAML Model | `.gaml`, data, experiment config | Runnable experiment | Simulation |
| WebPlatform | TypeScript/Node.js source và environment config | Runtime server/Admin UI | Platform |
| Unity Project/App | Scene, script, prefab, package | Unity project và Android build | Unity/XR |
| Learning Package | Model, `settings.json`, assets, metadata | Package được WebPlatform nhận diện | Content/Simulation |
| GIS/data pipeline | Dataset, CRS, processing config | Dataset đã validate/normalize | Data/GIS |
| Scientific adapter/solver | Input data, parameters, model config | Result artifact + metadata | Domain model |
| Observability | Logs, traces, test run | Evidence và report | QA/Integration |

### 8.2 Phiên bản tham chiếu từ tài liệu nền tảng

- GAMA: tài liệu SIMPLE hiện hành nêu GAMA **2025.06 trở lên**.
- SIMPLE GAMA Plugin: tài liệu giới thiệu phiên bản **2.0.0**.
- Unity Template VR: tài liệu template hiện hành ghi **Unity 6 / 6000.3.8f1**.
- WebPlatform: tài liệu chạy từ source nêu **Node.js 22 trở lên**.

Đây là version tham chiếu của tài liệu nền tảng tại thời điểm biên soạn, không phải version đã xác minh trong máy dự án. Trước khi build, lập version matrix gồm GAMA, plugin/update site, Unity editor, Unity package/template, WebPlatform commit, Node.js, XR packages và Android SDK/NDK nếu cần.

### 8.3 Cấu hình WebPlatform tham chiếu

| Biến | Giá trị mặc định được tài liệu mô tả | Ý nghĩa |
|---|---:|---|
| `GAMA_IP_ADDRESS` | `localhost` | Host GAMA |
| `GAMA_WS_PORT` | `1000` | Cổng GAMA WebSocket |
| `HEADSET_WS_PORT` | `8080` | Cổng client Unity/headset |
| `MONITOR_WS_PORT` | `8001` | Cổng Admin UI |
| `WEB_APPLICATION_PORT` | `8000` | HTTP app |
| `LEARNING_PACKAGE_PATH` | `./learning-packages` | Thư mục learning packages |
| `ENV_GAMALESS` | `false` | Chế độ tích hợp GAMA; xác minh theo release |

Không commit `.env`, token, mật khẩu hoặc thông tin truy cập. Với nhiều máy, `localhost` phải được thay bằng hostname/IP có thể định tuyến từ client tương ứng; mở đúng firewall port và tránh expose dịch vụ ra Internet không cần thiết.

## 9. Quy trình vận hành cho thành viên mới

### 9.1 Trước khi chạy

1. Đọc README gốc của T004 và tài liệu này.
2. Kiểm tra version matrix; không tự nâng version plugin/template trong lúc debug.
3. Xác nhận GAMA model/experiment cần chạy và learning package tương ứng.
4. Xác nhận WebPlatform host/port và vị trí learning packages.
5. Xác nhận Unity scene khởi động đã nằm trong Build Profile/Shared Scene List.
6. Kiểm tra XR runtime/headset hoặc dùng Play Mode nếu workflow cho phép.
7. Kiểm tra dataset, license, CRS, unit và model config.

### 9.2 Thứ tự khởi động tham chiếu

1. Khởi động GAMA và mở đúng experiment/model.
2. Khởi động WebPlatform với cấu hình host/port và learning package hợp lệ.
3. Mở Unity project, kiểm tra package/scene và chạy Play Mode hoặc build headset.
4. Mở Admin UI, kiểm tra headset/client đã xuất hiện.
5. Chọn đúng Virtual Universe/experiment và launch theo workflow của phiên bản SIMPLE.
6. Kiểm tra ít nhất một luồng action → GAMA state update → Unity visualization.

Thứ tự chi tiết có thể thay đổi theo phiên bản; dùng Quick Start của release đang cài làm thủ tục chuẩn.

### 9.3 Khi có lỗi

| Triệu chứng | Tầng cần kiểm tra | Bằng chứng cần thu |
|---|---|---|
| Unity báo không tải được Scene | Unity Build Profile, Shared Scene List, scene name/path | Console log, danh sách scene |
| Không thấy UnityVR/GAMA Panel | Editor tooling và version compatibility | Package list, GAMA log, Unity Package Manager |
| Unity không kết nối | WebPlatform, host, port 8080, firewall | WebPlatform log, client log, network endpoint |
| WebPlatform không tới GAMA | GAMA Server, host/port 1000, experiment | GAMA console, WebPlatform log |
| Player không được tạo/xóa đúng | Player lifecycle và session ID | Message trace, player ID, API response |
| Có hình nhưng sai vị trí/tỷ lệ | CRS, axis order, origin, scale, unit | Dataset metadata, transform config |
| Mô phỏng sai nhưng kết nối bình thường | GAML logic, input data, model assumptions | Model version, input revision, seed, output |
| Solver chạy lâu | Job state, timeout, queue, output artifact | Job ID, duration, solver log |
| XR mất tracking/không tương tác | XR runtime, permission, controller/input mapping | Device log, XR status, interaction trace |

### 9.4 Nguyên tắc xử lý lỗi

- Request có timeout; không chờ vô hạn.
- Retry chỉ với lỗi tạm thời và thao tác idempotent; không retry mù lệnh có thể tạo player/job trùng.
- Reconnect phải có quy tắc đồng bộ lại state.
- Payload sai schema phải từ chối có diagnostic.
- Message cần ID/correlation để truy dấu, phát hiện trùng/lỗi thứ tự.
- Lỗi dữ liệu CRS/unit phải chặn input; không “tự sửa” âm thầm.
- Tính năng phụ có thể degrade phải ghi rõ trạng thái; lỗi làm sai kết quả khoa học thì dừng hoặc đánh dấu phiên không hợp lệ.

## 10. Phân công trách nhiệm

| Nhóm/vai trò | Chịu trách nhiệm | Đầu ra cần bàn giao |
|---|---|---|
| System/Integration owner | Version matrix, interface, end-to-end integration, release decision | Architecture decision record, integration test |
| GAMA/Simulation | GAML, experiment lifecycle, state ownership, model correctness | Model, experiment, assumptions, validation |
| SIMPLE/Toolchain | Plugin, package, template và compatibility | Versioned package, setup steps, compatibility evidence |
| Platform | WebPlatform, session/player lifecycle, config, Admin UI | Config example, logs, API behavior |
| Unity/XR | Scene, prefab, rendering, interaction, headset build | Unity project, scene list, build profile, device test |
| Data/GIS | Source, license, CRS, unit, normalization, provenance | Dataset catalog, processing scripts, validation report |
| Domain science | Solver selection, calibration, uncertainty, scientific interpretation | Model card, parameters, validation evidence |
| QA | Test case, regression, failure/recovery, performance | Test report, logs, issue list |

Một người có thể đảm nhiệm nhiều vai trò trong nhóm nhỏ, nhưng trách nhiệm và đầu ra vẫn phải được phân định.

## 11. Rủi ro kiến trúc và kiểm soát

| Rủi ro | Hậu quả | Kiểm soát |
|---|---|---|
| Nhầm menu Editor với runtime socket | Sơ đồ và debug sai tầng | Tách Editor Integration và Runtime Integration |
| Unity kết nối trực tiếp GAMA trong thiết kế chuẩn | Bỏ qua WebPlatform bridge | Xác minh endpoint và network trace |
| Trộn plugin/toolchain khác release | Compile/runtime incompatibility | Version matrix, pin commit/release |
| Sai CRS/unit/axis/origin | Lệch vị trí, tỷ lệ, kết quả khoa học | Schema + conversion tests |
| Dùng dữ liệu nền thay cho solver | Kết luận sai phạm vi vật lý | Ghi rõ observation/reanalysis/forcing/model output |
| Payload lớn trên WebSocket | Nghẽn, latency, mất frame | Artifact storage + reference/metadata |
| Job khoa học khóa vòng lặp tương tác | VR giật hoặc mô phỏng dừng | Async job orchestration nếu cần |
| Hai module cùng ghi một biến | State conflict | Source-of-truth và ownership |
| Coupling tạo feedback không ổn định | Dao động hoặc sai lệch | Causal order, bounded iteration, tests |
| Thiếu provenance/version | Không tái lập được kết quả | Lưu source, revision, model, config, seed |

## 12. Kiểm thử và tiêu chí nghiệm thu

T004 chỉ được xem là **đủ điều kiện review** khi các sơ đồ và hợp đồng trong tài liệu nhất quán. Chỉ đánh dấu **VERIFIED** khi có bằng chứng chạy thực tế.

### 12.1 Release gates

- [ ] **Build:** GAMA/plugin, WebPlatform và Unity build theo version matrix.
- [ ] **Connection:** WebPlatform ↔ GAMA; Unity/headset → WebPlatform; Admin UI ↔ WebPlatform.
- [ ] **Lifecycle:** launch/stop; create/remove player; disconnect/reconnect.
- [ ] **Data contract:** schema, units, CRS, timestamp, missing/stale handling.
- [ ] **Visualization:** geometry/terrain/water/agent update đúng.
- [ ] **Interaction:** một thao tác XR/Unity tạo thay đổi state có thể quan sát trong GAMA và Unity.
- [ ] **Failure:** thử ít nhất lỗi mất kết nối, payload sai schema và dữ liệu CRS/unit sai.
- [ ] **Reproducibility:** lưu commit, version, config, dataset revision, seed và logs.
- [ ] **Performance:** đo latency, dropped messages và frame rate trên thiết bị mục tiêu.

### 12.2 Checklist hồ sơ bàn giao

- [ ] Sơ đồ Draw.io mở và chỉnh sửa được.
- [ ] Markdown là nguồn nội dung chuẩn.
- [ ] DOCX và PDF được sinh từ cùng phiên bản Markdown.
- [ ] Có version matrix và commit/release nguồn SIMPLE thực tế.
- [ ] Có danh sách các mục TBD, người phụ trách và điều kiện đóng.
- [ ] Có test evidence cho mọi mục được gắn TESTED/VERIFIED.
- [ ] README T004 liên kết tới đủ bốn artifact.
- [ ] Thành viên mới có thể xác định đúng nơi bắt đầu debug theo triệu chứng.

## 13. Quyết định còn mở (TBD)

| Quyết định | Vì sao cần chốt | Điều kiện đóng |
|---|---|---|
| SIMPLE toolchain/plugin release được dùng | Tránh trộn API khác phiên bản | Ghi tag/commit và setup đã chạy |
| Unity package: plugin độc lập hay template/toolchain | Tránh cài trùng và khác menu/API | Chốt một workflow, lưu manifest |
| GAMA experiment API/type | Tài liệu có khác biệt tên experiment type | Chạy ví dụ đúng release và ghi commit |
| Deployment một máy hay nhiều máy | Ảnh hưởng host, firewall và latency | Có topology và config môi trường |
| Schema/time-step/CRS chuẩn | Cần cho mọi adapter/coupling | T009/T010/T110 được chốt |
| Solver chuyên ngành từng world | Không phải mọi solver đều cần cho prototype | Domain owner đánh giá và xác nhận |
| Scientific Job Orchestrator | Chỉ cần nếu job nặng/async thực sự phát sinh | Prototype chứng minh nhu cầu |
| XR device/runtime mục tiêu | Ảnh hưởng build, input, performance | Thiết bị và package version được xác nhận |

## 14. Nguồn tham chiếu chính

Tài liệu nền tảng SIMPLE (đối chiếu theo release thực tế trước khi làm theo):

1. SIMPLE Documentation: https://doc.project-simple.eu/
2. Architecture / Development Tools: https://doc.project-simple.eu/overview/architecture
3. Quick Start: https://doc.project-simple.eu/overview/quick-start
4. GAMA Setup: https://doc.project-simple.eu/user/running-sessions/gama-setup
5. WebPlatform Architecture: https://doc.project-simple.eu/advanced/webplatform/architecture
6. WebSocket API: https://doc.project-simple.eu/advanced/webplatform/websocket-api
7. WebPlatform Configuration: https://doc.project-simple.eu/webplatform/configuration
8. SIMPLE Toolchain: https://github.com/project-SIMPLE/simple.toolchain
9. SIMPLE Unity Plugin: https://github.com/project-SIMPLE/SIMPLE-Unity-Plugin

Công cụ/mô hình khoa học ứng viên cần thẩm định riêng:
- QGIS/GDAL: https://qgis.org/ ; https://gdal.org/
- InVEST: https://naturalcapitalproject.stanford.edu/software/invest
- SWAT+: https://swatplus.gitbook.io/
- EPA SWMM: https://www.epa.gov/water-research/storm-water-management-model-swmm
- ENVI-met: https://www.envi-met.com/
- CAMS: https://atmosphere.copernicus.eu/
- ERA5: https://www.ecmwf.int/en/forecasts/dataset/ecmwf-reanalysis-v5
- CMIP6: https://wcrp-cmip.org/cmip6/
- openLCA: https://www.openlca.org/
- PyPSA: https://pypsa.org/

- Delft3D / D-Water Quality / OpenDrift: https://oss.deltares.nl/web/delft3d ; https://www.deltares.nl/en/software-and-data/products/d-water-quality ; https://opendrift.github.io/
- SWAT+ official tools: https://swat.tamu.edu/software/
- Soil erosion tools (RUSLE2, WEPP, RHEM): https://www.nrcs.usda.gov/resources/tech-tools/soil-erosion-tools
- InVEST model catalogue: https://naturalcapitalalliance.stanford.edu/invest/models
- Google Earth Engine: https://developers.google.com/earth-engine/
- EPA SWMM: https://www.epa.gov/water-research/storm-water-management-model-swmm
- HEC-RAS: https://www.hec.usace.army.mil/software/hec-ras/features.aspx
- ENVI-met model architecture: https://model.envi-met.com/hg2e/doku.php?id=intro:modelconept
- EPA AERMOD: https://www.epa.gov/scram/air-quality-dispersion-modeling-preferred-and-recommended-models
- EPA CMAQ: https://www.epa.gov/cmaq
- ERA5: https://www.ecmwf.int/en/forecasts/datasets/complete-era5-global-atmospheric-reanalysis
- CMIP overview / ESGF: https://wcrp-cmip.org/cmip-overview/
- PyPSA features: https://docs.pypsa.org/latest/home/features/
- Open power tools portal: https://opentools.globalpst.org/

---

### Nguồn tham khảo bổ sung cho hệ sinh thái công cụ

- Brightway LCA framework: https://docs.brightway.dev/en/latest/
- GDAL documentation: https://gdal.org/
- QGIS features/documentation: https://qgis.org/features/
- Google Earth Engine guides/data catalog: https://developers.google.com/earth-engine/
- SWAT+ installation and toolchain: https://swat.tamu.edu/software/
- InVEST models: https://naturalcapitalalliance.stanford.edu/invest/models
- OpenDrift documentation: https://opendrift.github.io/
- ENVI-met model architecture: https://model.envi-met.com/hg2e/doku.php?id=intro:modelconept
- HEC-RAS 2D capabilities: https://www.hec.usace.army.mil/confluence/rasdocs/r2dum/latest/introduction/hec-ras-2d-modeling-advantages-capabilities
- EPA SWMM: https://www.epa.gov/water-research/storm-water-management-model-swmm
- EPA AERMOD preferred/recommended models: https://www.epa.gov/scram/air-quality-dispersion-modeling-preferred-and-recommended-models
- EPA CMAQ: https://www.epa.gov/cmaq
- ERA5: https://www.ecmwf.int/en/forecasts/datasets/complete-era5-global-atmospheric-reanalysis
- CMIP / ESGF: https://wcrp-cmip.org/cmip-overview/
- PyPSA: https://docs.pypsa.org/latest/home/features/
- Open power system tools catalogue: https://opentools.globalpst.org/

## 15. Hướng dẫn tiếp nhận T004 cho nhân viên

**Đọc theo thứ tự sau, không nhảy thẳng vào code:**

1. Đọc mục 1–3 để hiểu mục tiêu, trạng thái và ranh giới các lớp.
2. Đọc mục 4 để phân biệt menu/plugin trong editor với kết nối runtime.
3. Đọc mục 5–7 để hiểu dữ liệu, adapter và hợp đồng thông điệp.
4. Đọc mục 6 để nắm nội dung tám world và coupling dự kiến.
5. Đọc mục 8–10 để biết cách triển khai và ai sở hữu thành phần.
6. Dùng mục 9.3 để chẩn đoán lỗi theo tầng.
7. Chỉ sau đó mới sửa model, scene, package hoặc cấu hình. Trước khi thay đổi version, phải ghi lại version cũ và lý do thay đổi.

**Bài kiểm tra tiếp nhận tối thiểu:** nhân viên phải giải thích được vì sao Unity/headset kết nối WebPlatform chứ không mặc định kết nối thẳng GAMA; chỉ ra menu `UnityVR` ở GAMA và `GAMA Panel` ở Unity là hai workflow editor; vẽ được một luồng dữ liệu từ dataset tới GAMA tới Unity; và mô tả được cách kiểm tra một lỗi mất kết nối.

**Quy tắc cập nhật:** mọi thay đổi kiến trúc phải cập nhật Markdown trước, sau đó sinh lại DOCX/PDF; nếu thay đổi thành phần hoặc luồng thì cập nhật Draw.io cùng commit. Không chỉnh riêng PDF/Word làm lệch nguồn chuẩn.


---

**Quản lý phiên bản:** Markdown là nguồn chuẩn; Word/PDF được tự động tái tạo bởi workflow `Build T004 Word and PDF` trên nhánh `main` sau mỗi thay đổi của tài liệu này.
