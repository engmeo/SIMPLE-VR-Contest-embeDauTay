# T010 — Cross-world Protocol

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner | Nguyễn Anh Tuấn |
| Trạng thái | Đang làm |
| Đầu ra | Cross-world Interface Specification |

**Mô tả gốc:** Thiết kế quy tắc truyền tác động giữa các thế giới. Mỗi liên kết phải xác định thế giới tạo tác động, thế giới nhận tác động, biến được truyền, cơ chế vật lý/xã hội, đơn vị, vị trí và thời gian. Ví dụ: TERRA truyền sediment load sang AQUA.

**Nghiệm thu gốc:** Mỗi liên kết có producer, consumer, biến truyền, đơn vị, phép chuyển đổi, không gian nhận và timestep. Không ép các ngành khác nhau dùng chung một phương trình.

## 2. Bản chất
Cross-world protocol (giao thức liên thế giới) là hợp đồng quy định cách một thế giới chuyển thông tin/tác động sang thế giới khác mà không làm mất ý nghĩa khoa học. Producer là bên phát; consumer là bên nhận. Protocol không phải một phương trình chung cho mọi ngành; nó quy định tên biến, đơn vị, không gian, thời gian, điều kiện hợp lệ và xử lý lỗi.

Ví dụ TERRA → AQUA: mưa và thay đổi sử dụng đất có thể làm đổi runoff (dòng chảy mặt) và sediment load (tải lượng bùn cát). AQUA phải nhận đúng tải lượng ở đúng vùng và khoảng thời gian. Một con số không có đơn vị/vị trí/timestep là payload chưa đủ nghĩa.

## 3. Mỗi interface phải có
- Link ID; producer world/module; consumer world/module.
- Causal mechanism: cơ chế tạo ra biến truyền.
- Variable canonical name theo T009.
- Unit và sign convention (quy ước dấu).
- Spatial mapping: reach, cell, polygon, station hoặc vùng nhận.
- Temporal mapping: timestep, timestamp, interval, độ trễ.
- Transformation: unit conversion, aggregation, interpolation hoặc mapping.
- Preconditions: điều kiện để link có hiệu lực.
- Provenance/uncertainty.
- Schema version, validation và failure behavior.
- Test input/output và expected result.

## 4. Các hướng liên kết cần đánh giá
TERRA→AQUA (runoff/sediment/nutrient); NOVA→AQUA (urban runoff/pollutant load); ATMOS→AQUA/GAIA/NOVA (deposition hoặc forcing); INFERNO→các thế giới (climate forcing/extremes); ENERGIA→ATMOS/NOVA (emission/energy demand); OMEGA→TERRA/ATMOS/AQUA (material flow/treatment/emission). Đây là danh sách giả thuyết cần kiểm tra, không mặc định tất cả đã được triển khai.

## 5. Quy trình thiết kế
1. Chỉ tạo link khi dossier/causal map giải thích được cơ chế.
2. Chỉ rõ producer và consumer ở cấp module.
3. Chọn biến chuẩn trong T009; nếu chưa có thì đề xuất định nghĩa trước.
4. Kiểm tra thứ nguyên và ghi công thức chuyển đổi.
5. Xác định CRS, spatial mapping và vùng nhận.
6. Xác định cách đồng bộ timestep; không dùng giá trị tương lai nếu không có chủ đích.
7. Truyền kèm provenance và uncertainty.
8. Định nghĩa schema, version, validation, timeout và xử lý dữ liệu thiếu.
9. Viết test để so sánh giá trị trước/sau chuyển đổi.
10. Rà soát chuyên môn; không ép các ngành dùng cùng một phương trình.

## 6. Payload minh họa
    {
      "link_id": "TERRA_AQUA_SEDIMENT",
      "producer_world": "TERRA",
      "consumer_world": "AQUA",
      "variable": "sediment_load",
      "value": 12.5,
      "unit": "kg/s",
      "location_id": "REACH_EXAMPLE",
      "simulation_time": "2030-01-01T00:00:00Z",
      "source_class": "ILLUSTRATIVE",
      "schema_version": "0.1"
    }
Giá trị và location trong ví dụ chỉ minh họa, không phải số liệu dự án.

## 7. Tiêu chí nghiệm thu
- [ ] Mỗi link có producer, consumer và cơ chế.
- [ ] Biến khớp T009, có đơn vị/quy ước dấu.
- [ ] Có unit conversion và kiểm tra thứ nguyên.
- [ ] Có spatial mapping/CRS/vùng nhận.
- [ ] Có timestep/timestamp/độ trễ.
- [ ] Có provenance/uncertainty.
- [ ] Có schema version, validation và xử lý lỗi.
- [ ] Có test đối chiếu giá trị truyền.
- [ ] Không dùng một công thức liên ngành tùy tiện.

## 8. Phụ thuộc và bàn giao
Phụ thuộc T006/T007/T009; thể hiện trong T004; triển khai qua T110–T113; được đánh giá ở T119/T120/T126/T128. Bàn giao interface specification đủ chi tiết để lập trình adapter, không chỉ sơ đồ mũi tên.
