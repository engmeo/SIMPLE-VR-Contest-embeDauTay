# T087 — Time & Scheduling

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/GAML – Mô phỏng Agent |
| Owner | Nguyễn Ngọc Kim Ngân |
| Trạng thái | Đang làm |
| Đầu ra | Time Management Note & Demo |

**Mô tả gốc:** Xác định simulation cycle, timestep và event scheduling. Quy định cách đồng bộ các quá trình có thang thời gian khác nhau.

**Nghiệm thu gốc:** Có quy tắc timestep rõ ràng. Không trộn timestep khí hậu, thủy văn và agent mà không có cơ chế chuyển đổi.

## 2. Khái niệm
Simulation cycle là chu kỳ cập nhật của mô hình; timestep là khoảng thời gian mô phỏng tương ứng với một bước; event scheduling là cơ chế kích hoạt sự kiện theo thời điểm/điều kiện. Một tick không mặc định bằng một giây hoặc một ngày — phải định nghĩa rõ.

## 3. Quy trình
1. Liệt kê các process và thang thời gian tự nhiên: khí tượng, thủy văn, hành vi, sinh thái.
2. Chọn master simulation clock và unit.
3. Ghi timestep từng module.
4. Quy định cập nhật đồng bộ, cập nhật bất đồng bộ hoặc event-based.
5. Khi timestep khác nhau, xác định aggregation/interpolation/hold-last-value và giới hạn.
6. Quy định thứ tự process trong một tick.
7. Kiểm tra không dùng dữ liệu tương lai ngoài chủ đích.
8. Tạo demo có hai process chạy khác tần suất và log thời điểm cập nhật.
9. Ghi quy tắc pause/resume và reset thời gian.

## 4. Tiêu chí nghiệm thu
- [ ] Có unit và độ dài timestep.
- [ ] Có lịch cập nhật từng process.
- [ ] Có quy tắc đồng bộ các thang thời gian.
- [ ] Có thứ tự process/event rõ.
- [ ] Có demo/log chứng minh scheduling.
- [ ] Không trộn timestep thiếu mapping.

## 5. Phụ thuộc
T083–T086 cung cấp model/interaction; T010/T110–T113 cần time semantics; T088 kiểm tra hành vi theo thời gian.
