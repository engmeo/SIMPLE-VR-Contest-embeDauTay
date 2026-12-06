# T057 — ATMOS Emissions-policy ABM

## 1. Thông tin và yêu cầu gốc
| Nhóm | ATMOS – Khí quyển & ô nhiễm |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | ATMOS Emissions-policy ABM |

**Mô tả gốc:** Thiết kế agent doanh nghiệp, phương tiện, cơ quan quản lý hoặc hộ dân nếu cần mô phỏng phản ứng trước chính sách giảm phát thải.

**Nghiệm thu gốc:** Agent có hành động làm thay đổi đầu vào phát thải theo quy tắc rõ ràng. Có thể kiểm tra tác động của hành động lên emission input.

## 2. Mục tiêu
ABM chính sách phát thải mô tả phản ứng của tác nhân trước thuế, tiêu chuẩn, kiểm tra, khuyến khích hoặc thay đổi công nghệ. Mô hình chỉ cần khi hành vi thay đổi emission inventory; không dùng ABM để thay mô hình phát tán khí quyển.

## 3. Agent và quyết định
Doanh nghiệp: sản lượng, công nghệ, chi phí kiểm soát, tuân thủ. Phương tiện/người đi lại: lựa chọn mode/route/fuel nếu có dữ liệu. Cơ quan quản lý: chính sách, ngân sách kiểm tra, mức thực thi. Hộ dân: lựa chọn hành vi nếu ảnh hưởng phát thải. Mỗi agent cần state, objective, constraints, information, rule, action và output.

## 4. Quy trình
1. Chọn chính sách và nguồn phát thải T054 cần tác động.
2. Chọn nhóm agent có quyền thay đổi hoạt động.
3. Định nghĩa lựa chọn, chi phí, lợi ích và ràng buộc.
4. Viết decision rule; ghi thông tin agent có và mức tuân thủ.
5. Chuyển action thành activity data hoặc emission factor input.
6. Giữ riêng hành vi agent và tính toán phát tán ở T055.
7. Ghi nguồn/assumption cho elasticity, compliance và response.
8. Test trường hợp không có chính sách, chính sách mạnh/yếu và dữ liệu thiếu.

## 5. Tiêu chí nghiệm thu
- [ ] Có lý do dùng ABM.
- [ ] Agent có state, rule, action và interaction.
- [ ] Action làm thay đổi emission input có thể đo.
- [ ] Có nguồn hoặc giả định công khai.
- [ ] Không nhầm ABM hành vi với mô hình phát tán.
- [ ] Có test và giới hạn.

## 6. Phụ thuộc
T053/T054 cung cấp pollutant và inventory; T055 tính phát tán; T058 so sánh kịch bản chính sách.
