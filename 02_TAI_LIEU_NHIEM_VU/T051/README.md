# T051 — Meteorological Domain

## 1. Thông tin và yêu cầu gốc
| Nhóm | ATMOS – Khí quyển & ô nhiễm |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Meteorological Domain Specification |

**Mô tả gốc:** Xác định miền không gian và thời gian nghiên cứu khí quyển. Chọn khu vực, độ cao, thời đoạn và phạm vi cần mô phỏng.

**Nghiệm thu gốc:** Có phạm vi không gian, thời gian, độ cao và lý do lựa chọn. Phù hợp với dữ liệu khí tượng sẵn có.

## 2. Ý nghĩa
Meteorological domain (miền khí tượng) là vùng không gian và thời gian mà dữ liệu khí tượng/mô hình được xem xét. Với phát tán chất ô nhiễm, miền phải đủ lớn để bao quát nguồn phát thải và vùng nhận, đồng thời phải xác định độ cao/lớp khí quyển phù hợp. Không chọn miền chỉ theo ranh giới hành chính nếu luồng khí vượt qua ranh giới đó.

## 3. Thông số cần chốt
Boundary/coordinates; CRS; horizontal extent; vertical levels/height; time period; temporal resolution; terrain/land-use context; source locations; receptor area; prevailing wind considerations; data availability; limitations.

## 4. Quy trình
1. Chốt câu hỏi: phát tán nguồn điểm, nguồn diện hay so sánh phơi nhiễm.
2. Xác định nguồn và vùng nhận từ T054/T056.
3. Chọn extent có thể bao trùm vùng ảnh hưởng cần nghiên cứu.
4. Chọn độ cao/lớp dữ liệu theo mô hình và nguồn forcing.
5. Chọn thời đoạn có dữ liệu tương thích; tránh ghép các chuỗi không cùng thời gian.
6. Ghi lý do chọn, vùng ngoài miền và nguy cơ biên.
7. Kiểm tra miền có phù hợp độ phân giải khí tượng và địa hình không.

## 5. Tiêu chí nghiệm thu
- [ ] Có boundary/coordinates và CRS.
- [ ] Có thời đoạn, timestep và độ cao.
- [ ] Có lý do chọn miền gắn với nguồn và vùng nhận.
- [ ] Có kiểm tra tương thích với dữ liệu khí tượng.
- [ ] Ghi rõ giới hạn và vùng nằm ngoài miền.

## 6. Phụ thuộc
T051 định hướng T052–T058; dùng chung với emission inventory T054 và exposure T056.
