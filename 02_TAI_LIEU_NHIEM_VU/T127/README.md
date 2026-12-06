# T127 — Unity Causal Feedback Visualization

## 1. Thông tin và yêu cầu gốc
| Nhóm | Liên kết 8 thế giới & đánh giá đánh đổi |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Cross-world Causal Feedback UI |

**Mô tả gốc:** Xây dựng giao diện cho người chơi nhìn thấy đường truyền tác động: quyết định ban đầu, thế giới nhận tác động, biến thay đổi, chi phí/rủi ro, độ trễ và bên chịu ảnh hưởng. Cho phép truy ngược từ hậu quả về quyết định ban đầu.

**Nghiệm thu gốc:** Người chơi có thể xem chuỗi nguyên nhân → tác động → hậu quả; phân biệt lợi ích và chi phí; xem được trước/sau và thế giới chịu ảnh hưởng. Dữ liệu hiển thị khớp với dữ liệu mô hình.

## 2. Mục tiêu
T127 biến causal network thành feedback có thể hiểu trong Unity. Người chơi phải lần theo được quyết định ban đầu, cơ chế truyền, world nhận, biến thay đổi, độ trễ và nhóm chịu tác động. UI không được chỉ hiện một sơ đồ tĩnh không liên hệ với state đang chạy.

## 3. Thành phần giao diện
Decision summary; source world; causal path; receiving world; changed variable/value/unit; before/after comparison; delay/timestep; positive benefit; negative cost/risk; affected group/location; provenance/uncertainty label; trace-back action.

## 4. Quy trình
1. Lấy causal chain từ T119 và runtime events từ T120.
2. Chọn mission/interaction T125 cần hiển thị.
3. Thiết kế causal path có thể mở rộng từng bước, tránh nhồi tất cả thông tin một lúc.
4. Gắn mỗi node/edge với ID, variable và model event.
5. Hiển thị trước/sau bằng cùng unit/time window.
6. Phân biệt lợi ích và chi phí bằng nhãn/chú giải, không chỉ màu.
7. Cho phép chọn hậu quả để truy ngược về quyết định.
8. Hiển thị delay, world/group nhận tác động và provenance.
9. Đối chiếu mọi giá trị UI với payload/model log.
10. Test người chơi có diễn giải được chuỗi nhân quả không.

## 5. Tiêu chí nghiệm thu
- [ ] Có decision → mechanism → receiving world → consequence.
- [ ] Có biến, unit, before/after và thời điểm.
- [ ] Có lợi ích, chi phí/rủi ro và nhóm chịu tác động.
- [ ] Có truy ngược từ hậu quả về quyết định.
- [ ] Có provenance/uncertainty label.
- [ ] UI khớp dữ liệu mô hình.
- [ ] Người chơi hiểu được luồng theo test T116.

## 6. Phụ thuộc
T119 causal map; T120 propagation; T121 externality; T125 mission; T105 visualization và T104 interaction.
