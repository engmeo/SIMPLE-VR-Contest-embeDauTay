# T062 — Climate Extremes Indicators

## 1. Thông tin và yêu cầu gốc
| Nhóm | INFERNO – Khí hậu & rủi ro |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Climate Indicator Set |

**Mô tả gốc:** Tính hoặc lựa chọn các chỉ số nắng nóng, mưa cực đoan, khô hạn và biến động theo mùa. Ghi rõ baseline để so sánh.

**Nghiệm thu gốc:** Có công thức, đơn vị, giai đoạn nền và cách diễn giải. Chỉ số có thể tính lại từ dữ liệu đầu vào.

## 2. Mục tiêu
Climate extremes indicators là các chỉ số mô tả mức độ/tần suất/thời lượng của cực đoan khí hậu. Mỗi chỉ số phải có công thức, đơn vị, thời đoạn và baseline. Không dùng tên chỉ số mà không định nghĩa cách tính.

## 3. Nhóm chỉ số có thể chọn
Heat: số ngày vượt ngưỡng nhiệt, thời lượng đợt nóng, nhiệt độ cực đại. Precipitation: tổng mưa cực đại theo ngày/nhiều ngày, số ngày mưa lớn. Drought: chỉ số dựa trên mưa/nhiệt/cân bằng nước như SPI/SPEI nếu dữ liệu và phương pháp phù hợp. Seasonality: thay đổi mùa mưa/khô. Chọn subset theo T059, không bắt buộc tính tất cả.

## 4. Quy trình
1. Chọn biến và period từ T059/T060.
2. Chốt baseline và future period.
3. Chọn index chuẩn và ghi công thức/phiên bản.
4. Kiểm tra calendar, missing data, unit và timestep.
5. Tính chỉ số theo cùng phương pháp cho baseline và future.
6. Kiểm tra bằng một đoạn dữ liệu nhỏ có thể tính tay.
7. Nếu dùng threshold, ghi nguồn/tiêu chuẩn và cách áp dụng.
8. Trình bày phân bố/ensemble range thay vì một con số đơn nếu bất định đáng kể.

## 5. Tiêu chí nghiệm thu
- [ ] Mỗi chỉ số có công thức, unit và ý nghĩa.
- [ ] Có baseline/future period.
- [ ] Có nguồn và phiên bản dữ liệu.
- [ ] Có kiểm tra missing/time/calendar.
- [ ] Có thể tái tính từ input.
- [ ] Có uncertainty và giới hạn diễn giải.

## 6. Phụ thuộc
T060/T061 cung cấp dữ liệu khí hậu; T063 dùng chỉ số làm hazard; T066 tổng hợp scenario.
