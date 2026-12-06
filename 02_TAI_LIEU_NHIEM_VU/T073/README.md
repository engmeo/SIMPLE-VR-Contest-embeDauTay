# T073 — OMEGA Waste-behavior ABM

## 1. Thông tin và yêu cầu gốc
| Nhóm | OMEGA – Chất thải & tuần hoàn |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | OMEGA Waste-behavior ABM |

**Mô tả gốc:** Thiết kế agent hộ gia đình, doanh nghiệp hoặc đơn vị thu gom để mô phỏng hành vi phân loại, tái sử dụng, tiêu dùng và tuân thủ chính sách. Chỉ triển khai nếu hành vi quyết định đáng kể đến dòng chất thải.

**Nghiệm thu gốc:** Có mục tiêu, trạng thái, quyết định và tương tác. Quy tắc hành vi có căn cứ hoặc ghi rõ giả định.

## 2. Mục tiêu
Waste-behavior ABM mô phỏng cách người phát sinh rác và đơn vị thu gom quyết định phân loại, tái sử dụng, tiêu dùng hoặc tuân thủ quy định. ABM chỉ cần khi thay đổi hành vi làm thay đổi composition, collection rate hoặc material flow.

## 3. Agent candidates
Household: consumption, sorting effort, storage, convenience/cost. Business: packaging, waste generation, sorting/compliance. Collector: route, capacity, pickup frequency. Regulator: policy, incentive, inspection. Chọn agent theo câu hỏi, không cần đủ tất cả.

## 4. Quy trình
1. Xác định hành vi ảnh hưởng đến biến nào trong T068/T069/T071.
2. Chọn agent và state: knowledge, resources, convenience, cost, policy exposure.
3. Định nghĩa options, objective và constraints.
4. Viết decision rule và interaction; ghi agent có thông tin gì.
5. Ánh xạ action thành sorting rate, reuse rate, waste generation hoặc collection.
6. Ghi nguồn cho behavior parameters hoặc đánh dấu assumption.
7. Test mức tuân thủ khác nhau và tình huống có/không có incentive.
8. Kiểm tra output không vượt lượng phát sinh và giữ mass balance.

## 5. Tiêu chí nghiệm thu
- [ ] Có mục tiêu, state, resources và constraints.
- [ ] Có decision rule/action và interaction.
- [ ] Hành vi làm thay đổi dòng vật liệu đo được.
- [ ] Có căn cứ hoặc giả định minh bạch.
- [ ] Có test và mass-balance check.
- [ ] Chỉ dùng ABM khi hành vi ảnh hưởng kết quả.

## 6. Phụ thuộc
T068 composition, T069 collection, T071 MFA và T074 scenario/LCA.
