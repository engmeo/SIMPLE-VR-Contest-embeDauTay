# T098 — Spatial Analysis

## 1. Thông tin và yêu cầu gốc
| Nhóm | GIS & Remote Sensing – Dữ liệu không gian |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | World-specific GIS Outputs |

**Mô tả gốc:** Thực hiện watershed, overlay, buffer, zonal statistics, connectivity hoặc network analysis theo yêu cầu từng thế giới.

**Nghiệm thu gốc:** Mỗi phép phân tích gắn với một câu hỏi khoa học; kết quả có phương pháp và có thể kiểm tra. Không tạo bản đồ chỉ để trang trí.

## 2. Mục tiêu
Spatial analysis (phân tích không gian) dùng quan hệ vị trí, khoảng cách, vùng chồng lấp và kết nối để trả lời câu hỏi. Mỗi phép phân tích phải xuất phát từ một câu hỏi cụ thể; không chạy công cụ chỉ vì phần mềm có sẵn.

## 3. Các phép phân tích
Watershed delineation; overlay/intersection; buffer; zonal statistics; proximity/distance; connectivity; network routing; spatial join. Ghi rõ input layer, CRS, parameters, output geometry/statistics và giới hạn.

## 4. Quy trình
1. Viết câu hỏi khoa học và biến cần tạo.
2. Chọn input layers đã QA ở T094–T097.
3. Chọn phép phân tích phù hợp; xác định CRS đo khoảng cách/diện tích.
4. Ghi parameters như buffer distance, raster resolution, threshold, connectivity rule.
5. Chạy analysis và lưu script/model.
6. Kiểm tra output bằng sample feature/zone và đối chiếu trực quan.
7. Ghi missing, edge effects, scale dependence và uncertainty.
8. Liên kết kết quả với world/task tiêu thụ.

## 5. Tiêu chí nghiệm thu
- [ ] Mỗi output có câu hỏi và mục đích.
- [ ] Có input/source/CRS và parameters.
- [ ] Có phương pháp tính có thể tái lập.
- [ ] Có QA và kiểm tra kết quả.
- [ ] Có giới hạn và scale.
- [ ] Không tạo bản đồ trang trí không có chỉ số/diễn giải.

## 6. Phụ thuộc
T094–T097 cung cấp dữ liệu chuẩn hóa; T100 đóng gói kết quả; từng world task dùng output tương ứng.
