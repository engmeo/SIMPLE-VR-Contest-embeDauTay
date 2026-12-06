# T039 — SWAT+ Feasibility & Setup

## 1. Thông tin và yêu cầu gốc
| Nhóm | TERRA – Đất & lưu vực |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | SWAT+ Feasibility Note & Model Setup |

**Mô tả gốc:** Đánh giá có nên sử dụng SWAT+ cho mô phỏng thủy văn/lưu vực hay không. Nếu phù hợp, cấu hình land use, soil, slope, climate và watershed. Nếu không đủ dữ liệu hoặc thời gian, ghi nhận phương án đơn giản hơn.

**Nghiệm thu gốc:** Có kết luận phù hợp/không phù hợp kèm lý do. Nếu triển khai, mô hình chạy được và cấu hình được lưu. Không tuyên bố độ chính xác khi chưa calibration/validation.

## 2. SWAT+ là gì?
SWAT+ (Soil and Water Assessment Tool Plus) là mô hình mô phỏng quá trình thủy văn, xói mòn và vận chuyển chất trong lưu vực theo cấu trúc không gian/thời gian của mô hình. Nó cần dữ liệu địa hình, đất, sử dụng đất, khí tượng và cấu hình phù hợp. Cài được phần mềm không đồng nghĩa có mô hình đáng tin cậy.

## 3. Đánh giá khả thi
Kiểm tra: mục tiêu có đúng phạm vi SWAT+ không; có DEM/watershed, soil, land use, weather đủ không; có thời gian chuẩn bị và chạy không; có dữ liệu quan trắc để calibration/validation không; kết quả có thể truyền sang AQUA không. Nếu thiếu dữ liệu cốt lõi, ghi rõ và đề xuất phương án đơn giản hơn.

## 4. Nếu triển khai
1. Chuẩn hóa watershed/sub-basin từ T036/T037.
2. Chuẩn bị land use, soil từ T034 và slope.
3. Chuẩn bị climate forcing từ T038.
4. Cấu hình project và phiên bản SWAT+; ghi toolchain.
5. Kiểm tra mapping land use/soil/slope và đơn vị.
6. Chạy thử, đọc log và xử lý lỗi input.
7. Lưu cấu hình, project database, parameter files và output.
8. Nếu có quan trắc, xây kế hoạch calibration/validation; ghi metric và giai đoạn.
9. Nếu không có dữ liệu đối chiếu, chỉ báo cáo run/logic, không tuyên bố accuracy.

## 5. Tiêu chí nghiệm thu
- [ ] Có feasibility decision và lý do.
- [ ] Có inventory dữ liệu/thiếu hụt.
- [ ] Nếu chạy: project/config được lưu và model chạy thành công.
- [ ] Có log và phiên bản phần mềm.
- [ ] Phân biệt chạy được với calibrated/validated.
- [ ] Có phương án thay thế khi không khả thi.

## 6. Phụ thuộc
T034/T036/T037/T038 là các đầu vào chính; T040 dùng output sediment/runoff. T003 quyết định mức triển khai trong prototype.
