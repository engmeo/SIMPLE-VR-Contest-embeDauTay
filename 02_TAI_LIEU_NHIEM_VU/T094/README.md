# T094 — Coordinate Reference Systems

## 1. Thông tin và yêu cầu gốc
| Nhóm | GIS & Remote Sensing – Dữ liệu không gian |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | CRS Register |

**Mô tả gốc:** Chọn CRS phù hợp; kiểm tra datum, projection, units và reprojection cho các lớp dữ liệu.

**Nghiệm thu gốc:** Tất cả lớp dữ liệu được kiểm tra và có CRS rõ ràng. Các lớp chồng lên nhau đúng vị trí và đơn vị.

## 2. CRS là gì?
CRS (Coordinate Reference System — hệ quy chiếu tọa độ) định nghĩa cách tọa độ gắn với vị trí trên Trái Đất. Geographic CRS thường dùng kinh/vĩ độ; projected CRS chiếu bề mặt Trái Đất lên mặt phẳng và có đơn vị như mét. Datum xác định mô hình tham chiếu; projection là phép chiếu. Hai lớp cùng hiển thị gần nhau không chứng minh chúng cùng CRS.

## 3. Quy trình
1. Kiểm kê mọi vector/raster/table có tọa độ.
2. Đọc CRS metadata từ file; không gán CRS mới chỉ để lớp chồng lên nhau.
3. Kiểm tra datum, projection, axis order, units và extent.
4. Chọn CRS đích theo vùng nghiên cứu và phép đo cần thực hiện.
5. Phân biệt define/set CRS (gán metadata khi biết tọa độ đang thuộc CRS nào) với reproject (tính lại tọa độ sang CRS khác).
6. Reproject bằng transformation phù hợp; ghi source/destination CRS và datum transformation.
7. Kiểm tra overlay với lớp tham chiếu và kiểm tra khoảng cách/diện tích.
8. Lưu CRS register và lịch sử chuyển đổi.

## 4. CRS Register
Dataset ID; file; source CRS; target CRS; datum; projection; units; axis order; transformation; software/version; output path; QA result; limitations.

## 5. Tiêu chí nghiệm thu
- [ ] Mọi lớp có CRS rõ.
- [ ] Không tự gán CRS sai.
- [ ] Reprojection có source/target và transformation.
- [ ] Unit và axis order được kiểm tra.
- [ ] Các lớp chồng đúng vị trí trong khu vực.
- [ ] Có register và log xử lý.

## 6. Phụ thuộc
T094 là bước nền cho T095–T100 và import dữ liệu vào GAMA/Unity.
