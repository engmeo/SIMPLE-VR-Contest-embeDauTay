# T015 — Water Transport & Residence Time

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | Hydraulic/Hydrological Process Specification |

**Mô tả gốc:** Xác định cơ chế nước di chuyển trong sông/hồ/cửa sông: lưu lượng, mực nước, vận tốc, hướng dòng chảy và thời gian lưu. Làm rõ thời gian nước hoặc chất ô nhiễm ở lại trong hệ thống.

**Nghiệm thu gốc:** Phân biệt rõ discharge, water level, velocity và residence time; có đơn vị, timestep và phạm vi áp dụng.

## 2. Các đại lượng không được nhầm
- Discharge (lưu lượng Q): thể tích nước qua mặt cắt mỗi đơn vị thời gian, thường m³/s.
- Water level (mực nước): cao độ mặt nước so với mốc tham chiếu, thường m.
- Velocity (vận tốc): tốc độ và hướng chuyển động, thường m/s.
- Residence time (thời gian lưu): khoảng thời gian đặc trưng nước/chất ở lại trong vùng, thường giờ/ngày.
Lưu lượng lớn không tự động có nghĩa vận tốc lớn; phụ thuộc tiết diện và hình học dòng chảy. Thời gian lưu không phải một biến đo trực tiếp giống mực nước.

## 3. Cơ chế cần mô tả
Nước di chuyển do chênh cao thế năng và điều kiện biên; trong sông có dòng dọc tuyến, trong hồ có thể có phân tầng/trộn, ở cửa sông có thể có ảnh hưởng thủy triều và độ mặn. Chất ô nhiễm có thể được vận chuyển theo dòng nước nhưng còn chịu khuếch tán, lắng, phân hủy và trao đổi với trầm tích.

## 4. Cách thực hiện
1. Chọn loại thủy vực và phạm vi từ T013.
2. Vẽ mạng dòng chảy, mặt cắt/đoạn sông hoặc các compartment của hồ.
3. Liệt kê biến Q, water level, velocity, direction và residence time; ghi đơn vị, vị trí và timestep.
4. Xác định dữ liệu đo hoặc nguồn mô hình; không suy ra vận tốc nếu không biết tiết diện.
5. Chọn cách mô tả phù hợp: quan hệ đơn giản, routing, mô hình thủy lực chuyên ngành hoặc input/output.
6. Xác định thời gian lưu theo định nghĩa phù hợp với vùng và phương pháp; ghi giả định trộn hoàn toàn nếu dùng.
7. Ghi điều kiện biên thượng lưu/hạ lưu, mưa, thủy triều hoặc vận hành công trình nếu liên quan.
8. Đề xuất test kiểm tra hướng dòng, đơn vị, bảo toàn nước và thời gian lưu.

## 5. Đầu ra
Bản đặc tả quá trình; sơ đồ mạng dòng; từ điển biến; phương pháp xác định residence time; dữ liệu/giả định; timestep; điều kiện biên; giới hạn áp dụng.

## 6. Tiêu chí nghiệm thu
- [ ] Phân biệt Q, water level, velocity, direction và residence time.
- [ ] Mỗi biến có đơn vị, không gian và thời gian.
- [ ] Nêu rõ loại thủy vực và phạm vi.
- [ ] Mô tả điều kiện biên và cơ chế vận chuyển.
- [ ] Không suy ra biến thiếu dữ liệu mà không ghi giả định.
- [ ] Có test logic về hướng dòng, đơn vị và thời gian lưu.

## 7. Phụ thuộc
T013/T014 là đầu vào; T018 dùng cơ chế này cho vận chuyển chất ô nhiễm; T021 quyết định có cần mô hình thủy lực định lượng hay không.
