# T086 — Agent Interactions

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/GAML – Mô phỏng Agent |
| Owner | Nguyễn Ngọc Kim Ngân |
| Trạng thái | Đang làm |
| Đầu ra | Interaction Model |

**Mô tả gốc:** Mô hình hóa tương tác agent-agent, agent-environment, cạnh tranh tài nguyên và ảnh hưởng lân cận.

**Nghiệm thu gốc:** Có ít nhất hai species tương tác và quan sát được kết quả. Quy tắc tương tác có ý nghĩa đối với câu hỏi mô phỏng.

## 2. Mục tiêu
T086 kiểm tra cách nhiều loại agent ảnh hưởng lẫn nhau hoặc ảnh hưởng môi trường. Interaction có thể là trao đổi, cạnh tranh tài nguyên, tránh nhau, lây lan, hợp tác hoặc thay đổi môi trường. Hai species cùng xuất hiện trên bản đồ nhưng không tác động nhau thì chưa phải mô hình tương tác.

## 3. Quy trình
1. Chọn câu hỏi và ít nhất hai species.
2. Định nghĩa state mỗi species và biến môi trường liên quan.
3. Chọn interaction type: direct contact, neighborhood, resource competition, message/decision hoặc environmental feedback.
4. Định nghĩa điều kiện tương tác, phạm vi không gian và tần suất.
5. Xác định thứ tự cập nhật để tránh kết quả phụ thuộc ngẫu nhiên vào thứ tự duyệt agent.
6. Viết rule và output quan sát được.
7. Tạo test không tương tác và có tương tác để đối chiếu.
8. Kiểm tra trường hợp nhiều agent cùng tranh chấp hoặc ranh giới không gian.
9. Ghi giả định, random seed và giới hạn.

## 4. Tiêu chí nghiệm thu
- [ ] Có ít nhất hai species.
- [ ] Có cơ chế tương tác cụ thể và có ý nghĩa.
- [ ] Có phạm vi không gian/thời gian.
- [ ] Có output thể hiện tương tác.
- [ ] Có test đối chứng và test trường hợp biên.
- [ ] Có ghi seed/assumption khi dùng ngẫu nhiên.

## 5. Phụ thuộc
T083–T085 cung cấp species và behavior; T087 xử lý scheduling; T088 đánh giá model.
