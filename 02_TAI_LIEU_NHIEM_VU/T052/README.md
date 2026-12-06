# T052 — Meteorological Forcing

## 1. Thông tin và yêu cầu gốc
| Nhóm | ATMOS – Khí quyển & ô nhiễm |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Meteorological Forcing Dataset |

**Mô tả gốc:** Thu thập gió, nhiệt độ, độ ổn định khí quyển, độ ẩm và các biến cần thiết cho mô hình phát tán. Kiểm tra timestep, độ phân giải và nguồn dữ liệu.

**Nghiệm thu gốc:** Có nguồn, đơn vị, thời gian, độ phân giải và báo cáo dữ liệu thiếu. Không sử dụng dữ liệu khí tượng ngoài phạm vi như thể là đo đạc tại điểm nghiên cứu.

## 2. Mục tiêu
Meteorological forcing là dữ liệu khí tượng điều khiển điều kiện vận chuyển và pha loãng chất ô nhiễm. Wind speed/direction ảnh hưởng hướng và tốc độ vận chuyển; atmospheric stability mô tả mức độ khuấy trộn theo phương đứng; nhiệt độ và độ ẩm có thể ảnh hưởng một số quá trình hóa lý. Dữ liệu lưới hoặc trạm lân cận không đồng nghĩa quan trắc tại đúng nguồn phát thải.

## 3. Biến và metadata
Wind speed/direction; air temperature; pressure; relative humidity; precipitation; mixing height/stability class nếu mô hình yêu cầu. Ghi unit, timestamp/timezone, height, station/grid location, temporal/spatial resolution, source, missing flag, processing, uncertainty và provenance.

## 4. Quy trình
1. Dựa trên domain T051 và mô hình ứng viên T055 để xác định biến cần.
2. Thu thập dữ liệu trạm, reanalysis hoặc model output; phân loại rõ.
3. Kiểm tra độ cao đo, vị trí, timestep, CRS và độ phân giải.
4. Chuẩn hóa đơn vị và hướng gió; ghi quy ước hướng gió.
5. Kiểm tra missing, outlier, thời gian không liên tục và chênh lệch nguồn.
6. Không gán dữ liệu trạm xa thành dữ liệu tại nguồn nếu chưa đánh giá đại diện.
7. Tạo file forcing và missing-data report.
8. Kiểm tra định dạng bằng một lần đọc thử trong workflow mô hình.

## 5. Tiêu chí nghiệm thu
- [ ] Có đủ biến theo yêu cầu mô hình.
- [ ] Có nguồn, đơn vị, thời gian, độ cao và độ phân giải.
- [ ] Phân biệt station/reanalysis/model data.
- [ ] Có missing-data và QA report.
- [ ] Không tuyên bố dữ liệu đại diện điểm nếu chưa có căn cứ.
- [ ] Định dạng có thể nạp hoặc chuyển đổi được.

## 6. Phụ thuộc
T051 xác định domain; T055 xác định forcing cần; T058 dùng forcing cho scenario comparison.
