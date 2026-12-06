# T031 — GAIA Stakeholder ABM

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAIA – Rừng & đa dạng sinh học |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | GAIA Stakeholder ABM |

**Mô tả gốc:** Thiết kế agent đại diện cho hộ khai thác, kiểm lâm, cộng đồng, doanh nghiệp và cơ quan quản lý. Mô tả mục tiêu, tài nguyên, lợi ích và xung đột giữa các nhóm.

**Nghiệm thu gốc:** Mỗi agent có mục tiêu, tài nguyên, quy tắc quyết định và tương tác. Có lý do rõ ràng vì sao hành vi agent ảnh hưởng đến kết quả sinh thái.

## 2. Mục tiêu
Stakeholder ABM (mô hình tác tử các bên liên quan) mô tả quyết định của nhóm người có lợi ích và nguồn lực khác nhau. Nó chỉ có giá trị khi quyết định của họ làm thay đổi áp lực lên rừng, chẳng hạn khai thác, tuần tra, chuyển đổi đất hoặc đầu tư phục hồi.

## 3. Nhóm agent có thể xét
Hộ khai thác/sinh kế; cộng đồng địa phương; kiểm lâm; doanh nghiệp; cơ quan quản lý. Không bắt buộc tạo đủ mọi agent. Chọn nhóm có vai trò trong causal graph T029 và có thể giải thích bằng dữ liệu hoặc giả định minh bạch.

## 4. Đặc tả agent
Mỗi agent cần: attributes/state; objective; resources; constraints; information; decision rule; action; interaction; spatial location; update interval; output variable; evidence/assumption. Ví dụ, kiểm lâm có ngân sách tuần tra và vùng phụ trách; hộ có lựa chọn sinh kế và chi phí cơ hội. Không gán hành vi “tối ưu” nếu chưa mô tả thông tin và ràng buộc họ có.

## 5. Quy trình
1. Chọn câu hỏi chính sách/hành vi.
2. Chọn agent theo causal graph và dữ liệu.
3. Định nghĩa mục tiêu, tài nguyên, ràng buộc và thông tin.
4. Viết quy tắc quyết định có thể kiểm thử.
5. Mô tả tương tác/xung đột: cạnh tranh đất, tuân thủ, giám sát, hợp tác.
6. Ánh xạ hành động thành pressure/state change như khai thác hoặc phục hồi.
7. Ghi tham số có dữ liệu và tham số giả định.
8. Test hành vi ở các điều kiện khác nhau; không để agent có hành động phi thực tế.

## 6. Tiêu chí nghiệm thu
- [ ] Mỗi agent có mục tiêu, tài nguyên và ràng buộc.
- [ ] Có decision rule và action rõ.
- [ ] Có tương tác/xung đột giữa agent.
- [ ] Hành vi ảnh hưởng được đến biến sinh thái.
- [ ] Có nguồn hoặc nhãn giả định.
- [ ] Có test và giới hạn mô hình.

## 7. Phụ thuộc
T029 cung cấp causal drivers; T030 cung cấp intervention; T032 cung cấp quá trình sinh thái; T033 so sánh kịch bản.
