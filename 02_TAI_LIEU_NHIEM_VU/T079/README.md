# T079 — Storage Model

## 1. Thông tin và yêu cầu gốc
| Nhóm | ENERGIA – Hệ thống năng lượng |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Storage Model Specification |

**Mô tả gốc:** Đặc tả battery/storage, state of charge, round-trip efficiency và giới hạn công suất/năng lượng sạc xả.

**Nghiệm thu gốc:** Phân biệt MW với MWh; có giới hạn sạc/xả, hiệu suất và quy tắc cập nhật state of charge.

## 2. Khái niệm
Storage model mô tả thiết bị lưu trữ năng lượng. Power capacity (MW) là tốc độ sạc/xả tối đa; energy capacity (MWh) là lượng năng lượng có thể chứa. State of charge (SoC — trạng thái nạp) là tỷ lệ năng lượng đang lưu trữ so với dung lượng khả dụng. Round-trip efficiency là tỷ lệ năng lượng lấy ra so với năng lượng nạp vào qua một chu trình.

## 3. Thông số
Energy capacity; charge/discharge power limit; SoC min/max; initial SoC; charge/discharge efficiency; self-discharge; degradation nếu mô hình hóa; timestep; operational constraints; source.

## 4. Quy trình
1. Chọn loại storage và mục đích sử dụng.
2. Thu thập thông số công suất/năng lượng và hiệu suất.
3. Định nghĩa SoC và quy ước dấu.
4. Viết phương trình cập nhật SoC theo timestep, có hiệu suất sạc/xả.
5. Áp dụng giới hạn công suất và SoC.
6. Kiểm tra không sạc/xả vượt giới hạn hoặc tạo năng lượng.
7. Xác định initial SoC và điều kiện cuối kỳ nếu bài toán tối ưu yêu cầu.
8. Ghi giả định về degradation/lifetime nếu bỏ qua.

## 5. Tiêu chí nghiệm thu
- [ ] Phân biệt MW và MWh.
- [ ] Có charge/discharge limits.
- [ ] Có SoC min/max và initial state.
- [ ] Có efficiency và phương trình cập nhật.
- [ ] Có test giới hạn và bảo toàn năng lượng.
- [ ] Có nguồn và giả định.

## 6. Phụ thuộc
T079 nối T077 renewable profiles và T080 optimization; kết quả dùng T082.
