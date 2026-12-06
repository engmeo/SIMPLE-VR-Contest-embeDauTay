# T004 — System Architecture

## 1. Thông tin nhiệm vụ
| Trường | Giá trị |
|---|---|
| Nhóm công việc | Nền tảng toàn dự án |
| Công việc | System Architecture |
| Người thực hiện | Nguyên Đình Khôi |
| Tiến độ theo bảng nguồn | Đang làm |
| Deadline | Không ghi trong bảng nguồn |
| Đầu ra | System Architecture Diagram |

## 2. Yêu cầu gốc từ bảng phân công
**Giải thích ngắn và cách thực hiện:** Vẽ kiến trúc toàn hệ thống gồm GAMA, WebPlatform, Unity, XR, dữ liệu khoa học, GIS, asset 3D và các module bổ sung. Xác định vị trí của từng thành phần trong hệ thống và cách chúng trao đổi dữ liệu.

**Đầu ra:** System Architecture Diagram

**Tiêu chí nghiệm thu:** Thể hiện đầy đủ thành phần, chức năng, kết nối, luồng dữ liệu, luồng tương tác và xử lý lỗi. Không có module quan trọng nào bị bỏ quên.

## 3. T004 phải giải quyết vấn đề gì?
T004 không phải nhiệm vụ “vẽ các ô công nghệ rồi nối mũi tên”. Nó phải mô tả cách THE INFINITE EARTH: THE NEXUS vận hành như một hệ thống thống nhất: người chơi tương tác ở đâu; mô hình môi trường chạy ở đâu; dữ liệu khoa học và GIS được nạp như thế nào; kết quả mô phỏng đi đến Unity ra sao; XR nhận thao tác người chơi như thế nào; khi một thành phần lỗi thì hệ thống phát hiện, báo lỗi và phục hồi ra sao.

**System architecture (kiến trúc hệ thống)** là bản mô tả cấu trúc và quan hệ giữa các thành phần phần mềm, dữ liệu và thiết bị. Nó giúp xác định trách nhiệm của từng module, ranh giới giữa chúng và hợp đồng trao đổi dữ liệu. Kiến trúc phải trả lời được “ai làm việc gì, nhận gì, trả gì, nói chuyện với ai, qua giao thức nào”.

Điểm quan trọng: phải phân biệt **hiện trạng đã có**, **đang cấu hình**, **dự kiến triển khai** và **ý tưởng dài hạn**. Không đưa WebPlatform, AI backend, XR hoặc module nào lên sơ đồ với nhãn “đã tích hợp” nếu chưa kiểm tra repository/môi trường chạy.

## 4. Danh mục thành phần cần kiểm kê

| Thành phần | Trách nhiệm cần mô tả | Đầu vào | Đầu ra cần xác định |
|---|---|---|---|
| GAMA / GAML | Chạy mô hình agent-based, quy tắc môi trường và cập nhật trạng thái thế giới | Dataset, tham số, cấu hình experiment, hành động/intervention | World state, agent state, event, chỉ số mô phỏng |
| WebPlatform | Lớp web/điều phối nếu nằm trong phạm vi prototype | Yêu cầu phiên, cấu hình, dữ liệu hoặc lệnh | Trạng thái phiên, lệnh điều phối, dữ liệu/API |
| Unity | Ứng dụng 3D, scene, UI, hiển thị trạng thái và gửi thao tác người chơi | Scene/config, asset, state/event từ mô phỏng, input XR | Player action, yêu cầu điều khiển, phản hồi trực quan |
| SIMPLE Plugin | Cầu nối/tích hợp GAMA–Unity theo chức năng thực tế của plugin | Lệnh, cấu hình, dữ liệu theo API plugin | Trạng thái kết nối, dữ liệu hoặc callback |
| XR runtime/device | Theo dõi đầu/tay/controller và cung cấp tương tác VR/XR | Tracking, nút bấm, gesture, trạng thái thiết bị | Pose, input event, trạng thái thiết bị |
| Scientific data | Cung cấp dữ liệu quan trắc, tham số, chuỗi thời gian và dữ liệu mô hình | Nguồn dữ liệu, metadata, license | Dataset đã kiểm tra, metadata, giá trị đầu vào |
| GIS | Quản lý dữ liệu không gian: raster, vector, địa hình, mạng sông/đường, vùng mô phỏng | GeoTIFF, shapefile, GeoJSON, DEM hoặc định dạng khác | Lớp không gian đã chuẩn hóa, geometry/grid, CRS |
| 3D assets | Cung cấp terrain, công trình, cây, nước, vật thể, vật liệu và collider | Blender/source model, texture, quy cách | FBX/GLB hoặc asset Unity đã tối ưu |
| Data adapters | Đọc, kiểm tra, chuẩn hóa và chuyển đổi dữ liệu giữa các module | CSV/GeoJSON/NetCDF/model output/message | Payload theo schema và mapping thống nhất |
| QA/logging | Ghi log, theo dõi lỗi, kiểm thử và lưu bằng chứng | Log/event/test run từ các thành phần | Bug report, test report, trace/debug evidence |

Bảng này là danh mục kiểm kê kiến trúc. Nó không khẳng định tất cả thành phần đã được triển khai. Với từng dòng, sơ đồ phải gắn một trạng thái: PLANNED (dự kiến), PRESENT (đã có trong repo), CONFIGURED (đã cấu hình), TESTED (đã kiểm tra chạy), BLOCKED (đang bị chặn).

## 5. Các sơ đồ cần có trong đầu ra

### 5.1. Context diagram — sơ đồ ngữ cảnh
Cho thấy hệ thống tương tác với ai và với hệ thống bên ngoài nào:
- Người chơi và người vận hành.
- Máy tính chạy Unity/GAMA và thiết bị XR.
- Nguồn dữ liệu khoa học/GIS.
- Dịch vụ hoặc backend bên ngoài nếu prototype thực sự sử dụng.

Mục tiêu là xác định ranh giới dự án, không mô tả chi tiết từng class hoặc script.

### 5.2. Component/container diagram — sơ đồ thành phần
Vẽ các khối GAMA, Unity, WebPlatform, SIMPLE Plugin, adapter, kho dữ liệu, GIS pipeline, XR runtime và logging. Mỗi khối phải có:
- Trách nhiệm chính.
- Nơi chạy (process/máy/ứng dụng).
- Đầu vào và đầu ra.
- Module gọi nó và module nó gọi.
- Trạng thái triển khai.

### 5.3. Data-flow diagram — sơ đồ luồng dữ liệu
Thể hiện ít nhất các tuyến:
1. Dữ liệu khoa học/GIS → bước kiểm tra/chuẩn hóa → GAMA.
2. Cấu hình experiment → GAMA → world state/event.
3. World state/event → adapter/protocol → Unity.
4. Thao tác người chơi trong Unity/XR → action message → GAMA hoặc lớp điều phối.
5. Log và kết quả test → nơi lưu bằng chứng.

Mỗi mũi tên phải ghi tên dữ liệu hoặc lệnh. Không dùng mũi tên không nhãn.

### 5.4. Sequence diagram — sơ đồ trình tự
Mô tả một phiên điển hình theo thứ tự thời gian:
1. Người chơi mở ứng dụng.
2. Unity khởi tạo scene và kiểm tra XR runtime.
3. Lớp điều phối yêu cầu khởi chạy đúng GAMA experiment/model.
4. GAMA nạp cấu hình và dữ liệu, trả trạng thái khởi tạo.
5. Unity gửi một hành động/intervention có định danh.
6. GAMA cập nhật mô hình và phát state/event.
7. Adapter chuyển dữ liệu về định dạng Unity hiểu.
8. Unity cập nhật cảnh/UI để người chơi thấy kết quả.
9. Phiên kết thúc, dữ liệu/log được lưu theo quy định.

Nếu hiện tại chưa chạy được toàn bộ chuỗi, ghi rõ bước nào đã test, bước nào mới là thiết kế.

### 5.5. Failure and recovery diagram — sơ đồ lỗi và phục hồi
Phải mô tả tối thiểu:
- GAMA không khởi động hoặc experiment không tồn tại.
- Unity không tải được scene.
- SIMPLE Plugin không kết nối.
- WebSocket/transport bị ngắt (nếu dùng).
- Payload thiếu trường, sai kiểu hoặc sai schema.
- Dữ liệu sai đơn vị/CRS/timestep.
- XR runtime không sẵn sàng hoặc thiết bị mất tracking.
- Một module phản hồi chậm hoặc timeout.

Với mỗi lỗi: phát hiện ở đâu, log gì, thông báo gì, có retry không, có thể tiếp tục ở chế độ giới hạn không, khi nào phải dừng phiên.

## 6. Quy trình xây dựng kiến trúc từng bước

1. **Kiểm kê hiện trạng:** mở repository; xác định model GAMA, experiment, project Unity, scene, script tích hợp, cấu hình SIMPLE Plugin, dữ liệu GIS, asset 3D và file cấu hình đang tồn tại. Ghi chính xác đường dẫn và phiên bản.
2. **Đánh dấu trạng thái:** mỗi thành phần là đã có, đã cấu hình, đã test, đang làm hay chỉ dự kiến. Nếu chưa tìm thấy bằng chứng thì ghi “chưa xác minh”.
3. **Xác định actor và ranh giới:** phân biệt người chơi, người vận hành, ứng dụng Unity, mô hình GAMA, dịch vụ điều phối, kho dữ liệu và thiết bị XR.
4. **Chốt trách nhiệm:** một thành phần có trách nhiệm chính rõ ràng. Ví dụ, nếu GAMA là nơi tính trạng thái mô phỏng thì Unity không được âm thầm tự tính lại cùng biến bằng một công thức khác.
5. **Mô tả luồng khởi động:** ai khởi tạo session, ai nạp model, ai kiểm tra dữ liệu và điều kiện nào được xem là sẵn sàng.
6. **Mô tả luồng runtime:** người chơi tạo action gì, action đi qua module nào, GAMA cập nhật tick nào, Unity nhận kết quả bằng cách nào.
7. **Định nghĩa interface:** mỗi kết nối phải có producer (bên phát), consumer (bên nhận), trigger, protocol, schema, đơn vị, CRS, timestep, timeout và phản hồi lỗi.
8. **Thiết kế failure handling:** phân biệt lỗi có thể retry, lỗi dữ liệu phải từ chối, lỗi cần khởi động lại và lỗi buộc kết thúc phiên.
9. **Đối chiếu phạm vi:** dùng T003 để phân biệt phần thuộc prototype với full vision; không đưa module ngoài prototype vào đường chạy bắt buộc.
10. **Rà soát end-to-end:** lần theo ít nhất một hành động người chơi từ input đến thay đổi state trong GAMA rồi quay lại UI Unity.
11. **Phát hành sơ đồ:** ghi version, ngày cập nhật, người vẽ, người review, các giả định và quyết định còn mở.

## 7. Hợp đồng giao tiếp tối thiểu

| Interface | Producer → Consumer | Nội dung phải quy định |
|---|---|---|
| Model control | Orchestrator → GAMA | start/stop/pause, model/experiment ID, config, success/failure |
| Player action | Unity → adapter/GAMA | action ID, session ID, loại hành động, tham số, timestamp |
| World state | GAMA → adapter → Unity | world ID, variable ID, value, unit, location, simulation time |
| Event | GAMA/adapter → Unity | event type, source, entity/vùng bị ảnh hưởng, severity, time |
| Spatial data | GIS/data adapter → GAMA/Unity | geometry/raster, CRS, resolution, nodata, unit |
| Asset reference | Asset package → Unity | file path, format, scale, origin, material, license |
| Diagnostics | Mỗi module → logging | component, severity, correlation ID, error code, context |

T009 định nghĩa biến chuẩn; T010 định nghĩa liên kết liên thế giới; T110 định nghĩa JSON Schema; T111–T113 xử lý adapter. T004 phải thể hiện vị trí các interface này trong kiến trúc.

## 8. Nguyên tắc xử lý lỗi và đồng bộ
- **Timeout:** mọi request có thời gian chờ tối đa; hết hạn phải trả trạng thái lỗi rõ ràng, không chờ vô hạn.
- **Reconnect:** nếu kết nối được thiết kế để khôi phục, phải xác định cách đồng bộ lại state sau khi kết nối lại.
- **Message identity:** message cần ID/session hoặc sequence number để log và phát hiện message lặp/mất/thứ tự sai.
- **Schema validation:** payload sai cấu trúc phải bị từ chối có thông báo; không tự điền giá trị mặc định có thể làm sai kết quả khoa học.
- **Unit/CRS validation:** không nhận dữ liệu chỉ vì parse thành công; phải kiểm tra đơn vị và hệ tọa độ.
- **State ownership:** xác định module nào là nguồn chuẩn của mỗi biến để tránh Unity và GAMA ghi đè lẫn nhau.
- **Graceful degradation:** nếu một tính năng không thiết yếu lỗi, xác định có thể tiếp tục phần nào và phải thông báo gì cho người chơi.

## 9. Tiêu chí nghiệm thu chi tiết
- [ ] Có sơ đồ ngữ cảnh, sơ đồ thành phần, luồng dữ liệu, trình tự tương tác và xử lý lỗi.
- [ ] Đã xét đủ GAMA, WebPlatform, Unity, XR, dữ liệu khoa học, GIS, asset 3D và module bổ sung.
- [ ] Mỗi component có trách nhiệm, nơi chạy, đầu vào, đầu ra và trạng thái triển khai.
- [ ] Mỗi kết nối có chiều truyền và tên dữ liệu/lệnh cụ thể.
- [ ] Có ít nhất một luồng từ thao tác người chơi → GAMA → cập nhật Unity.
- [ ] Có xử lý các lỗi khởi động, kết nối, timeout, payload và dữ liệu không hợp lệ.
- [ ] Có ranh giới giữa prototype và full vision.
- [ ] Sơ đồ phản ánh code/config thực tế hoặc ghi rõ phần chưa xác minh.
- [ ] Thành viên khác có thể dùng sơ đồ để xác định module cần kiểm tra khi một luồng bị lỗi.

## 10. Phụ thuộc và liên kết
- T001: ràng buộc cuộc thi và yêu cầu phải đáp ứng.
- T003: phạm vi prototype và phần chưa triển khai.
- T005: nơi lưu source, sơ đồ và quy ước phiên bản.
- T006–T009: dossier khoa học, provenance và từ điển biến.
- T010: hợp đồng liên kết giữa các thế giới.
- T089–T093: GAMA/SIMPLE và tương tác.
- T101–T106: Unity, scene, XR và tối ưu.
- T110–T113: schema, ingestion, transport và adapter.
Các đầu vào chưa hoàn tất phải được ghi thành giả định/decision pending, không tự xem là đã chốt.

## 11. Hồ sơ bàn giao và bằng chứng
- File sơ đồ có thể chỉnh sửa: [T004_Architecture_v3.drawio](deliverables/T004_Architecture_v3.drawio)
- Bản đọc PDF: [T004_Architecture_v3.pdf](deliverables/T004_Architecture_v3.pdf) — đã được sinh và commit.
- Bản Word DOCX: [T004_Architecture_v3.docx](deliverables/T004_Architecture_v3.docx) — đã được sinh và commit.
- Nguồn nội dung: [T004_Architecture_v3.md](deliverables/T004_Architecture_v3.md)
- Commit sơ đồ: `7be462385d5a4f8baea67f8ece699768f0bc7696`
- Phiên bản GAMA thực tế trong môi trường dự án: TBD / cần xác minh
- Phiên bản Unity thực tế trong môi trường dự án: TBD / cần xác minh
- Phiên bản SIMPLE Plugin thực tế trong môi trường dự án: TBD / cần xác minh
- XR runtime/thiết bị mục tiêu: TBD / cần xác minh
- Kịch bản end-to-end đã chạy: chưa có bằng chứng trong hồ sơ T004 này
- Log/test evidence: cần bổ sung sau khi chạy kiểm thử
- Module còn ở trạng thái PROPOSED/TBD: xem mục 13 trong tài liệu kiến trúc
- Quyết định kiến trúc còn mở: xem mục 13 trong tài liệu kiến trúc

**Lưu ý trạng thái:** Bảng nguồn ghi T004 là “Đang làm”. Trang này mô tả yêu cầu và cách hoàn thành; không tự chuyển thành “Đã hoàn thành”. Chỉ cập nhật trạng thái khi sơ đồ thực tế và bằng chứng kiểm tra đã được bổ sung.


## 12. Bộ hồ sơ bàn giao đã xuất bản

Bộ hồ sơ kiến trúc tiếng Việt được lưu tại thư mục `deliverables/`:

- [Trang hướng dẫn tiếp nhận bộ hồ sơ](deliverables/README.md)
- [T004 Architecture v3 — Markdown (nguồn nội dung chuẩn)](deliverables/T004_Architecture_v3.md)
- [T004 Architecture v3 — sơ đồ Draw.io 5 trang](deliverables/T004_Architecture_v3.drawio)
- [T004 Architecture v3 — Word](deliverables/T004_Architecture_v3.docx)
- [T004 Architecture v3 — PDF](deliverables/T004_Architecture_v3.pdf)

**Cách cập nhật:** sửa Markdown trước; cập nhật Draw.io khi thay đổi cấu trúc/luồng; DOCX và PDF được GitHub Actions sinh lại từ Markdown. Không chỉnh riêng bản Word/PDF khiến nội dung lệch nguồn chuẩn.

**Phạm vi trạng thái:** bộ hồ sơ mô tả kiến trúc tham chiếu và hướng dẫn triển khai. Những phần chưa được xác minh trong môi trường dự án vẫn mang nhãn TBD/PROPOSED. Việc xuất bản tài liệu không đồng nghĩa nhiệm vụ T004 đã được nghiệm thu; giữ trạng thái công việc theo bảng phân công cho đến khi có đủ bằng chứng kiểm thử.


**Bổ sung phiên bản 3.1:** Tài liệu đã mở rộng hệ sinh thái công cụ chuyên ngành cho đủ 8 world (nguồn dữ liệu, GIS/tiền xử lý, solver, phân tích/hiệu chỉnh, adapter, validation và roadmap). Sơ đồ Draw.io hiện có 6 trang; trang 6 tổng hợp tool ecosystem. Công cụ domain đều được ghi PROPOSED/CANDIDATE cho tới khi có bằng chứng cài đặt, adapter và kiểm thử. Xem mục 6.3–6.8 trong Markdown.
