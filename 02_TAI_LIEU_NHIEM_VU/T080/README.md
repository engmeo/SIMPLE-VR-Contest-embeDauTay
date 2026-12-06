# T080 — Energy Optimization Model

## 1. Thông tin và yêu cầu gốc
| Nhóm | ENERGIA – Hệ thống năng lượng |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Energy Optimization Model |

**Mô tả gốc:** Xây dựng bài toán dispatch hoặc expansion để tối thiểu hóa chi phí/phát thải dưới các ràng buộc kỹ thuật. Xác định objective, decision variables, constraints và solver.

**Nghiệm thu gốc:** Bài toán có hàm mục tiêu, biến quyết định, ràng buộc và kết quả kiểm tra được. Không chỉ vẽ biểu đồ nguồn điện mà không có cân bằng cung cầu.

## 2. Mục tiêu
Optimization model (mô hình tối ưu hóa) tìm bộ quyết định tốt nhất theo một objective và các constraints. Dispatch quyết định nguồn nào phát bao nhiêu theo thời gian; expansion quyết định đầu tư công suất dài hạn. T080 phải định nghĩa toán học bài toán, không chỉ hiển thị nguồn phát.

## 3. Thành phần toán học
Decision variables: generator dispatch, storage charge/discharge, curtailment, unmet demand hoặc investment capacity. Objective: minimize cost, emissions hoặc weighted objective có giải thích. Constraints: supply-demand balance, generator capacity/ramp, grid transfer limits, storage SoC, renewable availability, reserve/operating limits.

## 4. Quy trình
1. Chọn dispatch hay expansion và thời horizon.
2. Thu thập load T076, renewable T077, grid T078, storage T079.
3. Định nghĩa decision variables và units.
4. Viết objective function và giải thích hệ số/giá.
5. Viết constraints vật lý/vận hành.
6. Chọn solver và ghi version/tolerance.
7. Tạo test nhỏ có nghiệm kiểm tra được.
8. Kiểm tra feasibility, optimality gap/status và constraint violations.
9. Phân tích sensitivity và giới hạn dữ liệu.
10. Ghi rõ nếu mô hình tuyến tính hóa hoặc bỏ qua lưới chi tiết.

## 5. Tiêu chí nghiệm thu
- [ ] Có objective, decision variables và constraints.
- [ ] Có cân bằng cung-cầu theo timestep.
- [ ] Có unit consistency.
- [ ] Có solver/version và status.
- [ ] Có test case và kiểm tra constraint.
- [ ] Không tuyên bố tối ưu nếu solver không trả nghiệm hợp lệ.

## 6. Phụ thuộc
T076–T079 cung cấp load, generation, topology và storage; T081 có thể tạo thay đổi hành vi; T082 so sánh scenario.
