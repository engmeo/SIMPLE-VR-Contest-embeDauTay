# T077 — Renewable Generation Profiles

## 1. Thông tin và yêu cầu gốc
| Nhóm | ENERGIA – Hệ thống năng lượng |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Renewable Generation Profiles |

**Mô tả gốc:** Xây dựng profile tiềm năng solar/wind/hydro theo thời gian và vị trí. Xác định capacity factor, điều kiện khí tượng và giới hạn nguồn phát.

**Nghiệm thu gốc:** Có capacity factor, timestep, nguồn khí tượng và giả định. Không coi tiềm năng lý thuyết là sản lượng điện chắc chắn.

## 2. Khái niệm
Capacity factor (hệ số công suất) là tỷ lệ giữa điện năng thực tế/ước tính tạo ra trong khoảng thời gian với điện năng tối đa nếu chạy liên tục ở công suất định mức. Renewable generation profile phụ thuộc vị trí, thời tiết, công nghệ, giới hạn vận hành và curtailment (cắt giảm công suất).

## 3. Nguồn phát và biến
Solar: irradiance, temperature, installed capacity, orientation/technology. Wind: wind speed/height, turbine power curve, cut-in/rated/cut-out. Hydro: inflow, head, reservoir/flow constraints và environmental release nếu áp dụng. Ghi unit, timestep, source và spatial location.

## 4. Quy trình
1. Chọn vùng/nguồn phát từ T075.
2. Thu thập dữ liệu khí tượng/thuỷ văn phù hợp.
3. Chọn công nghệ và công suất định mức; ghi nguồn.
4. Chuyển forcing thành availability/generation theo phương pháp.
5. Tính capacity factor theo cùng period.
6. Tách tiềm năng tài nguyên, công suất lắp đặt và sản lượng có thể phát.
7. Ghi giới hạn lưới, downtime và curtailment nếu mô hình có.
8. Kiểm tra profile và so sánh với dữ liệu thực nếu có.

## 5. Tiêu chí nghiệm thu
- [ ] Có profile theo vị trí và timestep.
- [ ] Có capacity factor và định nghĩa.
- [ ] Có forcing/source và technology assumptions.
- [ ] Phân biệt resource potential với generation thực tế.
- [ ] Có giới hạn và uncertainty.
- [ ] Có kiểm tra unit/range.

## 6. Phụ thuộc
T075 xác định hệ thống; T080 dùng profile để dispatch; T082 đánh giá tỷ trọng renewable và curtailment.
