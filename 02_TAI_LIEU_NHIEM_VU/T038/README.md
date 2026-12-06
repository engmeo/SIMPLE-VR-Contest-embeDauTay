# T038 — Meteorological Forcing Dataset

## 1. Thông tin và yêu cầu gốc
| Nhóm | TERRA – Đất & lưu vực |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Meteorological Forcing Dataset |

**Mô tả gốc:** Thu thập chuỗi mưa, nhiệt độ, gió, bức xạ và các biến khí tượng cần thiết cho khu vực nghiên cứu. Kiểm tra dữ liệu thiếu và sự khác nhau về timestep giữa các nguồn.

**Nghiệm thu gốc:** Có nguồn, thời gian, đơn vị, missing-data report và định dạng. Phân biệt dữ liệu trạm với dữ liệu tái phân tích.

## 2. Forcing là gì?
Meteorological forcing (dữ liệu khí tượng điều khiển) là chuỗi đầu vào khí tượng mà mô hình dùng để tính quá trình thủy văn/đất. Ví dụ mưa, nhiệt độ, gió, bức xạ, độ ẩm. Dữ liệu trạm là quan trắc tại điểm; reanalysis (tái phân tích) là sản phẩm kết hợp quan trắc và mô hình trên lưới, không phải phép đo trực tiếp tại mọi ô.

## 3. Quy trình thu thập
1. Chốt vùng và thời đoạn cần mô phỏng.
2. Xác định biến bắt buộc của mô hình dự kiến T039.
3. Tìm nguồn trạm/lưới/reanalysis; ghi nguồn, version, license và độ phân giải.
4. Kiểm tra timestamp, timezone, timestep và lịch thiếu.
5. Chuẩn hóa đơn vị; ghi rõ phép đổi.
6. Kiểm tra outlier, giá trị âm không hợp lý, khoảng trống và trùng thời gian.
7. Không nội suy thiếu mà không lưu phương pháp và cờ chất lượng.
8. Nếu kết hợp nguồn, đánh giá sai khác và ưu tiên nguồn có căn cứ.
9. Xuất định dạng thống nhất và metadata.

## 4. Tiêu chí nghiệm thu
- [ ] Có chuỗi thời gian đủ vùng và thời đoạn.
- [ ] Phân biệt station observations với reanalysis/grid product.
- [ ] Có đơn vị, timezone, timestep, CRS và nguồn.
- [ ] Có missing-data report và xử lý minh bạch.
- [ ] Có kiểm tra outlier và tính liên tục.
- [ ] Định dạng tương thích mô hình hoặc có hướng dẫn chuyển đổi.

## 5. Phụ thuộc
T038 cung cấp input cho T035 (rainfall erosivity), T039 (SWAT+) và các kịch bản T042. Ghi provenance theo T007.
