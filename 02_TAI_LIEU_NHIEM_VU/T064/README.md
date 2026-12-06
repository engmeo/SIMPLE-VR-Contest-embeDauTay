# T064 — INFERNO Adaptation ABM

## 1. Thông tin và yêu cầu gốc
| Nhóm | INFERNO – Khí hậu & rủi ro |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | INFERNO Adaptation ABM |

**Mô tả gốc:** Thiết kế agent hộ gia đình, cộng đồng hoặc chính quyền để mô phỏng quyết định thích ứng với nắng nóng, hạn hoặc mưa cực đoan. Chỉ dùng ABM khi hành vi và khả năng tiếp cận nguồn lực ảnh hưởng đến kết quả.

**Nghiệm thu gốc:** Có quy tắc thích ứng, tài nguyên, điều kiện ra quyết định và nguồn giả định. Nêu rõ khác biệt giữa nhóm có và không có khả năng thích ứng nếu mô hình hóa.

## 2. Mục tiêu
Adaptation ABM mô tả cách tác nhân lựa chọn hành động để giảm phơi nhiễm hoặc thiệt hại trước hazard. Hành vi khác nhau vì nguồn lực, thông tin, vị trí, chi phí và khả năng tiếp cận giải pháp không giống nhau. ABM không thay thế mô hình khí hậu; nó mô tả phản ứng xã hội trước forcing/risk.

## 3. Agent và trạng thái
Household/community/government tùy câu hỏi. Mỗi agent cần location, resource/budget, vulnerability, information access, adaptation options, constraints, objective, decision rule và action. Hành động có thể là thay đổi lịch hoạt động, sử dụng nơi trú mát, tưới/đổi cây trồng, bảo vệ tài sản hoặc vận hành hạ tầng.

## 4. Quy trình
1. Chọn hazard và đối tượng từ T063.
2. Xác định nhóm có khả năng thích ứng khác nhau.
3. Định nghĩa nguồn lực, chi phí, thông tin và ràng buộc.
4. Viết rule lựa chọn minh bạch; không giả định mọi agent tối ưu hoàn hảo.
5. Ánh xạ action sang exposure/vulnerability/outcome.
6. Ghi nguồn hoặc assumption cho hành vi và tham số.
7. Test nhóm có/không có nguồn lực, thông tin thiếu và hazard tăng.
8. Đánh giá phân phối kết quả, không chỉ trung bình toàn dân.

## 5. Tiêu chí nghiệm thu
- [ ] Có agent, state, resources và constraints.
- [ ] Có decision rule/action rõ.
- [ ] Có khác biệt khả năng thích ứng nếu liên quan.
- [ ] Action làm thay đổi exposure/vulnerability/outcome.
- [ ] Có nguồn hoặc giả định được công khai.
- [ ] Có test và giới hạn.

## 6. Phụ thuộc
T063 định nghĩa risk; T062 cung cấp hazard indicators; T066 dùng ABM trong scenario comparison.
