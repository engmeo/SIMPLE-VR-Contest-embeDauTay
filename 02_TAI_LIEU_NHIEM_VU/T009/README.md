# T009 — World State Data Dictionary

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | World State Data Dictionary |

**Mô tả gốc:** Xây dựng từ điển biến trạng thái dùng chung. Với mỗi biến phải có tên, định nghĩa, đơn vị, kiểu dữ liệu, phạm vi giá trị, vị trí không gian và thời điểm cập nhật. Ví dụ: water_discharge, soil_moisture, PM2.5, energy_demand.

**Nghiệm thu gốc:** Không có biến trùng tên nhưng khác ý nghĩa; đơn vị và kiểu dữ liệu rõ ràng; các biến trao đổi giữa thế giới có thể ánh xạ được.

## 2. Mục tiêu
Data dictionary (từ điển dữ liệu) là định nghĩa chính thức của từng trường dữ liệu. Nó ngăn hai module dùng cùng tên nhưng khác ý nghĩa, hoặc cùng đại lượng nhưng khác đơn vị. Ví dụ water_level là mực nước, water_discharge là lưu lượng; power là công suất, energy là năng lượng.

## 3. Trường bắt buộc mỗi biến
- Canonical name: tên chuẩn duy nhất, dùng snake_case.
- Display name: tên hiển thị.
- Definition: đại lượng thực sự biểu diễn.
- World/domain: thế giới sở hữu.
- Data type: float, integer, boolean, string, enum, geometry…
- Unit: đơn vị rõ ràng.
- Valid range: miền giá trị hoặc điều kiện kiểm tra.
- Spatial semantics: điểm, tuyến, polygon, raster cell, lưu vực hay toàn vùng.
- Temporal semantics: timestep, timestamp, interval, timezone.
- Aggregation: mean/sum/min/max/last nếu có.
- Provenance: Data ID hoặc assumption ID từ T007.
- Status/owner/version: trạng thái phê duyệt, người phụ trách và phiên bản.
- Null/nodata rules: phân biệt thiếu dữ liệu với giá trị 0.

## 4. Quy trình
1. Thu thập biến từ hồ sơ khoa học, model GAMA, GIS, UI và interface.
2. Chọn tên chuẩn; tránh tên mơ hồ như value, level, rate.
3. Viết định nghĩa vật lý/nghiệp vụ, không chỉ dịch tên.
4. Chốt kiểu dữ liệu, đơn vị, quy ước dấu và miền hợp lệ.
5. Xác định không gian và thời gian của giá trị.
6. Quy định phép tổng hợp/chuyển đổi; không cộng biến khác đơn vị.
7. Gắn nguồn/giả định và owner.
8. Rà trùng tên/trùng nghĩa, lập mapping tên cũ sang tên chuẩn.
9. Phát hành version; thay đổi phá vỡ tương thích phải tăng major version và thông báo consumer.

## 5. Ví dụ định nghĩa minh họa
| Tên | Định nghĩa | Type | Unit | Không gian/thời gian |
|---|---|---|---|---|
| water_discharge | Thể tích nước qua mặt cắt trong một đơn vị thời gian | float | m³/s | river reach / timestep |
| soil_moisture | Hàm lượng nước trong đất theo định nghĩa dataset | float | m³/m³ hoặc % (phải chọn rõ) | soil cell / timestep |
| pm25_concentration | Nồng độ khối lượng PM2.5 trong không khí | float | µg/m³ | grid cell / timestep |
| energy_demand | Nhu cầu năng lượng trong khoảng xác định | float | kWh/interval hoặc kW (không trộn) | zone / interval |

Đây là ví dụ cấu trúc, không phải khẳng định dữ liệu dự án đã có.

## 6. Tiêu chí nghiệm thu
- [ ] Có danh mục biến cho tám thế giới.
- [ ] Mỗi biến có definition, type, unit, range, spatial và temporal semantics.
- [ ] Phân biệt đại lượng dễ nhầm.
- [ ] Không có tên trùng nghĩa mơ hồ hoặc cùng tên khác ý nghĩa.
- [ ] Null, nodata, missing và zero được định nghĩa.
- [ ] Biến liên thế giới có producer/consumer và mapping.
- [ ] Có versioning và deprecation policy.
- [ ] Có thể dùng từ điển để validate payload ở T110.

## 7. Phụ thuộc và bàn giao
Nhận biến từ T006/T013–T082, phối hợp T007 và T010; cung cấp đầu vào cho T110–T113, T114 và T126. Bàn giao file dễ tra cứu và quy trình đề xuất/duyệt biến mới.
