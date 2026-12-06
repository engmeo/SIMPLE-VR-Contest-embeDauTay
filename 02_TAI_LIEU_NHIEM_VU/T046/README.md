# T046 — Rainfall Scenario Dataset

## 1. Thông tin và yêu cầu gốc
| Nhóm | NOVA – Thế giới đô thị |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Rainfall Scenario Dataset |

**Mô tả gốc:** Chọn chuỗi mưa quan trắc hoặc kịch bản mưa thiết kế. Xác định thời đoạn, phân bố mưa và tần suất nếu có phân tích thống kê.

**Nghiệm thu gốc:** Có nguồn, đơn vị, thời gian và cách tạo kịch bản. Không gán chu kỳ lặp cho trận mưa nếu chưa có phân tích thống kê phù hợp.

## 2. Mục tiêu
Rainfall scenario là chuỗi mưa dùng để kích hoạt mô hình thoát nước/ngập. Có thể là mưa quan trắc, design storm (mưa thiết kế) hoặc kịch bản giả định. Return period (chu kỳ lặp) là khái niệm xác suất thống kê, không phải lời hứa rằng trận mưa chỉ xảy ra đúng mỗi N năm.

## 3. Metadata cần có
Station/grid ID; location; timestamp/timezone; rainfall depth/intensity; unit; temporal resolution; source; observation/reanalysis/design/illustrative class; missing flag; duration; spatial distribution; method; uncertainty.

## 4. Quy trình
1. Chọn khu vực và thời đoạn cần mô phỏng.
2. Tìm chuỗi quan trắc trạm hoặc dữ liệu lưới; ghi nguồn và phương pháp.
3. Kiểm tra timestep, timezone, đơn vị và missing values.
4. Nếu dùng design storm, ghi phương pháp xây dựng, IDF source (intensity-duration-frequency) và giả định phân bố thời gian/không gian.
5. Chỉ ghi return period khi có phân tích tần suất phù hợp và nguồn.
6. Tạo scenario file có định dạng mô hình đọc được.
7. Kiểm tra tổng lượng mưa, peak intensity và tính liên tục.
8. Gắn nhãn rõ nếu là illustrative.

## 5. Tiêu chí nghiệm thu
- [ ] Có nguồn và loại dữ liệu.
- [ ] Có unit, timestep, timestamp và duration.
- [ ] Có spatial distribution nếu mô hình cần.
- [ ] Missing-data được báo cáo.
- [ ] Design storm có phương pháp và nguồn.
- [ ] Không gán return period khi thiếu phân tích thống kê.

## 6. Phụ thuộc
T046 cung cấp forcing cho T045/T044 và scenario T050; provenance theo T007.
