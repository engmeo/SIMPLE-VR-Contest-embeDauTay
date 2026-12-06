# T125 — Cross-world Scenario & Mission Design

## 1. Thông tin và yêu cầu gốc
| Nhóm | Liên kết 8 thế giới & đánh giá đánh đổi |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Cross-world Mission & Scenario Package |

**Mô tả gốc:** Thiết kế các nhiệm vụ có chuỗi nhân quả xuyên thế giới. Người chơi nhận một vấn đề, lựa chọn giải pháp, quan sát tác động lan truyền và phải xử lý hậu quả. Có thể bắt đầu bằng 2–3 chuỗi liên kết đủ sâu thay vì cố làm mọi liên kết.

**Nghiệm thu gốc:** Mỗi mission có vấn đề, quyết định, tác động trực tiếp, tác động lan truyền, độ trễ, nhóm chịu ảnh hưởng và điều kiện hoàn thành. Người chơi phải nhìn thấy hậu quả ở thế giới khác.

## 2. Mục tiêu
Cross-world mission là nhiệm vụ gameplay mà quyết định ở một world tạo hậu quả có thể quan sát ở world khác. Mục tiêu không phải đưa người chơi đi qua tám cảnh; mục tiêu là khiến họ hiểu cơ chế lan truyền, độ trễ, lợi ích và chi phí bị chuyển dịch.

## 3. Cấu trúc mission
Mission ID/title; learning objective; problem context; starting state; decision options; constraints; immediate consequence; propagation chain; delayed effects; affected worlds/groups; indicators; success/failure conditions; feedback; debrief questions; data/model version.

## 4. Quy trình
1. Chọn learning objective T002.
2. Chọn causal chain đã có cơ chế trong T119 và link thực thi T120.
3. Chọn 2–3 chuỗi đủ sâu; không cần phủ mọi link.
4. Viết bối cảnh, vai trò người chơi và vấn đề.
5. Thiết kế lựa chọn có trade-off thật; ghi chi phí/nguồn lực T123.
6. Xác định hậu quả trực tiếp, gián tiếp và độ trễ.
7. Đảm bảo người chơi có thể quan sát tác động tại world nhận.
8. Thiết kế điều kiện hoàn thành và phản hồi/debrief.
9. Test với người chơi T116; kiểm tra họ có giải thích được chuỗi nhân quả.
10. Ghi phần mô phỏng thật và phần minh họa.

## 5. Tiêu chí nghiệm thu
- [ ] Có 2–3 mission/chuỗi liên thế giới đủ sâu hoặc số lượng được nhóm xác nhận.
- [ ] Mỗi mission có vấn đề, quyết định và constraint.
- [ ] Có direct/indirect impact và delay.
- [ ] Có world/group chịu ảnh hưởng.
- [ ] Có điều kiện hoàn thành và phản hồi.
- [ ] Hậu quả ở world khác quan sát được.
- [ ] Có test learning evidence.

## 6. Phụ thuộc
T002, T119–T124, T127 và T116. Bàn giao mission package gồm scenario config, causal chain, data/model version và test script.
