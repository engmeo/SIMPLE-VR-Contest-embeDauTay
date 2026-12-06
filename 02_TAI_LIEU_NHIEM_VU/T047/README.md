# T047 — Urban Microclimate Variables

## 1. Thông tin và yêu cầu gốc
| Nhóm | NOVA – Thế giới đô thị |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Urban Microclimate Variables |

**Mô tả gốc:** Xác định nhiệt độ không khí/bề mặt, gió, bức xạ, độ ẩm, bóng râm và hiệu ứng đảo nhiệt. Chọn các biến cần thiết cho câu hỏi về nhiệt đô thị.

**Nghiệm thu gốc:** Biến, đơn vị, vị trí đo/mô phỏng và nguồn dữ liệu rõ ràng. Không trộn nhiệt độ không khí với nhiệt độ bề mặt.

## 2. Mục tiêu
Urban microclimate (vi khí hậu đô thị) mô tả điều kiện khí hậu ở quy mô khu phố/công trình, chịu ảnh hưởng bởi hình thái đô thị, vật liệu, cây xanh, bóng râm và thông gió. Urban heat island (đảo nhiệt đô thị) là hiện tượng khu đô thị có nhiệt độ cao hơn khu vực tham chiếu; cần xác định cách so sánh, không suy ra chỉ từ một bản đồ nhiệt.

## 3. Biến cần phân biệt
Air temperature (°C); land/surface temperature (°C); wind speed/direction (m/s, direction); relative humidity (%); shortwave/longwave radiation (W/m²); shade fraction/time; sky-view factor nếu dùng; thermal comfort index nếu có phương pháp. Nhiệt độ bề mặt từ ảnh vệ tinh không đồng nhất nhiệt độ không khí người đi bộ cảm nhận.

## 4. Quy trình
1. Chốt câu hỏi: nhiệt độ không khí, bề mặt hay tiện nghi nhiệt.
2. Xác định không gian/độ cao và thời gian đo.
3. Thu thập trạm đo, sensor, remote sensing hoặc model output.
4. Ghi đơn vị, vị trí, thời điểm, height/depth, sensor và source.
5. Phân biệt quan trắc với proxy/ước tính.
6. Chọn biến thật sự cần thiết cho prototype.
7. Ghi ảnh hưởng hình thái, cây xanh, vật liệu và gió.
8. Nếu tính chỉ số tiện nghi, ghi công thức và điều kiện áp dụng.

## 5. Tiêu chí nghiệm thu
- [ ] Mỗi biến có definition, unit, spatial/temporal scale.
- [ ] Có nguồn và phương pháp đo/mô phỏng.
- [ ] Phân biệt air temperature và surface temperature.
- [ ] Có giới hạn đại diện và uncertainty.
- [ ] Không kết luận heat island nếu thiếu baseline so sánh.

## 6. Phụ thuộc
T043 cung cấp hình thái; T048 đánh giá xanh; T050 dùng chỉ số trong intervention.
