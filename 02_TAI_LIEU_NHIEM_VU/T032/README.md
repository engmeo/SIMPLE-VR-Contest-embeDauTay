# T032 — GAIA Ecological Process Model

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAIA – Rừng & đa dạng sinh học |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | GAIA Ecological Process Model |

**Mô tả gốc:** Chọn một quá trình sinh thái hoặc không gian để mô phỏng, ví dụ lan truyền cháy, suy giảm sinh cảnh hoặc thay đổi sử dụng đất. Không triển khai đồng thời nhiều quá trình nếu thiếu dữ liệu và thời gian.

**Nghiệm thu gốc:** Chọn một quá trình có cơ chế rõ ràng, dữ liệu hoặc giả định minh bạch; logic không gian được kiểm tra. Mô hình không bị nhầm với mô hình toàn bộ hệ sinh thái.

## 2. Mục tiêu
T032 triển khai một quá trình có thể quan sát và kiểm thử, không mô phỏng toàn bộ hệ sinh thái rừng. Chọn một lát cắt phù hợp prototype: fire spread, habitat degradation hoặc land-use change. Mỗi quá trình cần biến trạng thái, cơ chế, điều kiện biên và giới hạn riêng.

## 3. Cách chọn quá trình
Đánh giá mức liên quan tới mục tiêu học tập, dữ liệu, khả năng mô hình hóa trong GAMA, độ rõ của kết quả không gian và thời gian triển khai. Chỉ chọn một quá trình chính; các quá trình khác ghi thành future work.

## 4. Quy trình xây mô hình
1. Chọn process và câu hỏi.
2. Xác định spatial unit: cell, patch, polygon hoặc agent.
3. Xác định state variables và nguồn dữ liệu.
4. Vẽ causal mechanism và quy tắc cập nhật.
5. Định nghĩa timestep, neighborhood, boundary và điều kiện khởi tạo.
6. Viết model GAMA tách phần input, state, process rules và output.
7. Kiểm tra logic không gian: adjacency, barrier, boundary, raster/vector alignment.
8. Test trường hợp đơn giản có kết quả dự kiến; chạy sensitivity nếu phù hợp.
9. Ghi rõ quá trình nào không mô hình hóa và vì sao.

Nếu chọn lan truyền cháy, cần xác định fuel, điều kiện cháy, gió/độ dốc nếu có, nguồn ignition và quy tắc lan truyền; không tự tạo xác suất như tham số thực tế. Nếu chọn fragmentation/degradation, phải giữ nhất quán với patch/habitat T028.

## 5. Tiêu chí nghiệm thu
- [ ] Chỉ rõ một quá trình chính.
- [ ] Có cơ chế, biến, spatial logic và timestep.
- [ ] Dữ liệu/giả định được ghi nguồn.
- [ ] Có test logic không gian và trường hợp biên.
- [ ] Output thể hiện được trạng thái/quá trình.
- [ ] Nêu rõ không phải mô hình toàn bộ hệ sinh thái.

## 6. Phụ thuộc
T025–T029 cung cấp baseline, habitat, chỉ số và causal graph; T031 có thể cung cấp hành vi stakeholder; T033 dùng output so sánh kịch bản.
