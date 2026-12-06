# T081 — ENERGIA Energy-market ABM

## 1. Thông tin và yêu cầu gốc
| Nhóm | ENERGIA – Hệ thống năng lượng |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | ENERGIA Energy-market ABM |

**Mô tả gốc:** Thiết kế agent hộ tiêu thụ, nhà máy, nhà vận hành hoặc nhà đầu tư nếu cần mô phỏng quyết định phân tán về nhu cầu, đầu tư và vận hành.

**Nghiệm thu gốc:** Agent có quyết định làm thay đổi demand/investment/dispatch theo logic rõ ràng. Không dùng ABM thay thế bài toán tối ưu hệ thống điện.

## 2. Mục tiêu
Energy-market ABM mô phỏng quyết định phân tán của người tiêu thụ, nhà máy, operator hoặc nhà đầu tư. ABM có thể tạo demand response, lựa chọn đầu tư hoặc phản ứng giá. Nó không thay thế bài toán tối ưu dispatch và kiểm tra ràng buộc vật lý của lưới.

## 3. Agent candidates
Consumer: nhu cầu, khả năng dịch chuyển tải, mức nhạy giá. Generator: công suất, chi phí, lựa chọn vận hành. Operator: quyết định điều độ theo quy tắc. Investor: ngân sách, kỳ vọng, thời gian đầu tư. Chỉ chọn nhóm có dữ liệu/câu hỏi phù hợp.

## 4. Quy trình
1. Chốt câu hỏi hành vi và biến đầu ra.
2. Định nghĩa agent state/objective/resources/constraints.
3. Xác định thông tin agent nhận: giá, tín hiệu, policy, forecast.
4. Viết decision rule và action.
5. Chuyển action thành demand profile, investment capacity hoặc offer/dispatch input.
6. Đưa output vào T080 để kiểm tra feasibility kỹ thuật.
7. Ghi nguồn hoặc assumption cho elasticity, price response và behavior.
8. Test phản ứng ở mức giá/tín hiệu khác nhau; tránh tạo hành vi vô hạn/phi thực tế.

## 5. Tiêu chí nghiệm thu
- [ ] Agent có state, objective, constraints và decision rule.
- [ ] Action làm thay đổi demand/investment/dispatch input.
- [ ] Có interaction nếu cần.
- [ ] Có nguồn hoặc giả định.
- [ ] Có interface với optimization model.
- [ ] Không dùng ABM thay thế kiểm tra cân bằng điện.

## 6. Phụ thuộc
T076/T080 cung cấp load/optimization; T077–T079 cung cấp generation/storage; T082 so sánh kịch bản.
