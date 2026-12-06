# T049 — NOVA Urban ABM

## 1. Thông tin và yêu cầu gốc
| Nhóm | NOVA – Thế giới đô thị |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | NOVA Urban ABM |

**Mô tả gốc:** Thiết kế agent cư dân, phương tiện, đơn vị vận hành hoặc cơ quan quy hoạch nếu quyết định của họ ảnh hưởng đến giao thông, sử dụng đất, tiêu thụ năng lượng hoặc lựa chọn giải pháp chống ngập.

**Nghiệm thu gốc:** Agent có state, decision rule, action và tương tác. Chỉ triển khai khi hành vi agent tạo ra khác biệt có thể quan sát trong kết quả.

## 2. Mục tiêu
Urban ABM (mô hình tác tử đô thị) mô phỏng quyết định của cư dân, phương tiện, đơn vị vận hành hoặc cơ quan quy hoạch. ABM chỉ cần thiết khi hành vi cá nhân/tổ chức làm thay đổi kết quả đô thị; nếu chỉ cần mô phỏng dòng nước hoặc nhiệt, dùng mô hình chuyên ngành phù hợp.

## 3. Agent candidates
Resident/household: vị trí, mức phơi nhiễm, khả năng di chuyển, lựa chọn ứng phó. Vehicle/traveler: origin-destination, route choice, mode. Operator: năng lực vận hành cống/bơm/cảnh báo. Planner: ngân sách, mục tiêu và ràng buộc quy hoạch. Chọn subset theo câu hỏi, không bắt buộc tất cả.

## 4. Quy trình
1. Chốt vấn đề đô thị và outcome cần quan sát.
2. Chọn agent có quyết định tác động tới outcome.
3. Định nghĩa state, objective, resources, constraints và information.
4. Viết decision rule minh bạch; ví dụ lựa chọn route dựa trên travel time hoặc phản ứng cảnh báo dựa trên mức rủi ro.
5. Xác định action và tương tác.
6. Ánh xạ action sang biến mô hình: demand, land use, exposure, drainage operation…
7. Ghi nguồn/tham số và assumption.
8. Test hành vi ở các tình huống; kiểm tra agent không hành động ngoài constraint.

## 5. Tiêu chí nghiệm thu
- [ ] Có lý do dùng ABM.
- [ ] Agent có state, objective/constraint, decision rule và action.
- [ ] Có interaction và spatial context.
- [ ] Hành vi tạo khác biệt đo được.
- [ ] Có nguồn hoặc nhãn giả định.
- [ ] Có test và giới hạn.

## 6. Phụ thuộc
T043–T048 cung cấp môi trường và chỉ số; T050 sử dụng agent trong kịch bản can thiệp.
