# T076 — Load Profile

## 1. Thông tin và yêu cầu gốc
| Nhóm | ENERGIA – Hệ thống năng lượng |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Demand Time-series Dataset |

**Mô tả gốc:** Xây dựng phụ tải theo giờ/ngày/mùa và nhóm tiêu thụ. Thu thập dữ liệu hoặc xây dựng profile minh họa có ghi rõ giả định.

**Nghiệm thu gốc:** Có đơn vị MW/MWh, timestep, nguồn và xử lý missing data. Không nhầm công suất với điện năng.

## 2. Khái niệm
Load profile (đồ thị phụ tải) mô tả nhu cầu công suất thay đổi theo thời gian. Power (công suất) đo tốc độ sử dụng năng lượng, thường MW; energy (điện năng) là tích lũy theo khoảng thời gian, thường MWh. Giá trị trung bình 10 MW trong một giờ tương ứng 10 MWh trong giờ đó nếu profile được định nghĩa liên tục.

## 3. Dữ liệu cần ghi
Timestamp/timezone; load value; unit; customer/sector class; region/node; timestep; source; measured/estimated/illustrative; missing flag; aggregation; uncertainty.

## 4. Quy trình
1. Chốt boundary T075 và nhóm phụ tải.
2. Thu thập chuỗi theo giờ/ngày/mùa hoặc dữ liệu tổng hợp.
3. Kiểm tra timezone, daylight saving nếu liên quan, timestep và đơn vị.
4. Phân biệt measured load với profile mô phỏng.
5. Xử lý missing/outlier bằng phương pháp được ghi lại.
6. Chuẩn hóa các profile để có thể so sánh theo thời gian.
7. Kiểm tra peak, base load và tổng điện năng tích phân.
8. Nếu tạo profile minh họa, ghi giả định và không gắn nhãn quan trắc.

## 5. Tiêu chí nghiệm thu
- [ ] Có time series và timestep rõ.
- [ ] Có unit MW hoặc MWh đúng bản chất.
- [ ] Có nguồn và loại dữ liệu.
- [ ] Có missing-data report.
- [ ] Có kiểm tra peak/tổng năng lượng.
- [ ] Dữ liệu minh họa được gắn nhãn.

## 6. Phụ thuộc
T075 xác định load zones; T080 dùng demand profile làm input; T082 so sánh unmet demand.
