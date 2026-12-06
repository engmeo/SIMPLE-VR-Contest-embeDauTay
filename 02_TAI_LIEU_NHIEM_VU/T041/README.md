# T041 — TERRA Land-use ABM

## 1. Thông tin và yêu cầu gốc
| Nhóm | TERRA – Đất & lưu vực |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | TERRA Land-use ABM |

**Mô tả gốc:** Thiết kế agent sử dụng đất như nông hộ, chủ đất và cơ quan quản lý. Mô tả quyết định thay đổi cây trồng, lớp phủ, phương thức canh tác hoặc chuyển đổi đất.

**Nghiệm thu gốc:** Quy tắc thay đổi sử dụng đất có căn cứ từ yếu tố kinh tế, chính sách, địa hình hoặc giả định được công bố. Có state, decision rule và action rõ ràng.

## 2. Mục tiêu
Land-use ABM mô phỏng quyết định sử dụng đất của các tác nhân theo mục tiêu, nguồn lực, ràng buộc và thông tin họ có. Mô hình có ý nghĩa khi quyết định làm thay đổi lớp phủ, canh tác, runoff hoặc xói mòn; không tạo agent chỉ để di chuyển trên bản đồ.

## 3. Agent và trạng thái
Nông hộ, chủ đất, đơn vị sản xuất hoặc cơ quan quản lý tùy câu hỏi. Mỗi agent có parcel/location, land-use type, income/cost nếu có căn cứ, soil/slope constraints, policy exposure, available options, objective và decision rule.

## 4. Quy trình
1. Chọn câu hỏi và vùng nghiên cứu.
2. Xác định loại agent có quyền quyết định sử dụng đất.
3. Gán mỗi agent với parcel/ô không gian; không để agent sở hữu diện tích không xác định.
4. Định nghĩa lựa chọn, mục tiêu, ràng buộc địa hình/đất/chính sách/thị trường.
5. Viết decision rule có thể kiểm tra; nêu thông tin agent biết và không biết.
6. Ánh xạ action thành thay đổi land-use/cover class.
7. Liên kết thay đổi lớp phủ với C/P factor hoặc runoff theo T035/T042.
8. Ghi tham số có nguồn và giả định.
9. Test tính hợp lệ không gian, giới hạn chuyển đổi và hành vi ở điều kiện biên.

## 5. Tiêu chí nghiệm thu
- [ ] Có lý do chọn từng agent.
- [ ] Có state, objective, resource/constraint, decision rule và action.
- [ ] Có liên kết không gian/parcel.
- [ ] Quy tắc có nguồn hoặc ghi rõ giả định.
- [ ] Thay đổi land use tác động đến biến TERRA có định nghĩa.
- [ ] Có test logic và giới hạn.

## 6. Phụ thuộc
T034–T038 cung cấp đất, địa hình và khí tượng; T035 mô tả xói mòn; T042 dùng ABM trong kịch bản. Liên kết liên thế giới qua T040/T113.
