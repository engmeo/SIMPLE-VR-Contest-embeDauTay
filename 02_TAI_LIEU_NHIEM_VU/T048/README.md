# T048 — Green Infrastructure Assessment

## 1. Thông tin và yêu cầu gốc
| Nhóm | NOVA – Thế giới đô thị |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Green Infrastructure Assessment |

**Mô tả gốc:** Đánh giá phân bố cây xanh, canopy, khoảng cách tiếp cận và vai trò giữ nước/giảm nhiệt của hạ tầng xanh. Xác định khu vực thiếu cây xanh hoặc dễ chịu tác động nhiệt.

**Nghiệm thu gốc:** Chỉ số có phương pháp tính và dữ liệu. Kết quả có thể so sánh giữa các khu vực và kịch bản; không chỉ dùng cây 3D trang trí.

## 2. Mục tiêu
Green infrastructure (hạ tầng xanh) là mạng lưới không gian xanh/nước và giải pháp dựa vào tự nhiên có chức năng sinh thái hoặc dịch vụ đô thị. T048 đánh giá phân bố và chức năng, không chỉ đếm asset cây trong Unity. Cần tách diện tích xanh, độ che phủ tán, khả năng tiếp cận, thấm nước và làm mát.

## 3. Chỉ số
Green-space area; canopy cover; distance/accessibility to public green space; permeable area; potential runoff retention; shade availability; heat exposure reduction proxy. Mỗi chỉ số phải có định nghĩa, đơn vị và phương pháp. Không coi khoảng cách đường chim bay là khả năng tiếp cận thực tế nếu mạng đường/đi bộ không được xét.

## 4. Quy trình
1. Dùng boundary và land cover T043.
2. Thu thập park/green polygons, canopy, street trees, water-sensitive infrastructure.
3. Chuẩn hóa CRS, năm và độ phân giải.
4. Tính chỉ số theo zone/grid hoặc nhóm dân cư nếu dữ liệu phù hợp.
5. Đánh giá chức năng giữ nước bằng diện tích thấm/loại giải pháp và giả định thủy văn.
6. Đánh giá làm mát theo biến T047, không tự gán mức giảm nhiệt.
7. Xác định khu vực thiếu tiếp cận hoặc phơi nhiễm cao.
8. So sánh các khu vực bằng cùng phương pháp.

## 5. Tiêu chí nghiệm thu
- [ ] Có lớp hạ tầng xanh thực tế hoặc nguồn rõ.
- [ ] Mỗi metric có công thức, unit và data source.
- [ ] Có phân tích phân bố/khả năng tiếp cận.
- [ ] Có phân biệt chức năng giữ nước và giảm nhiệt.
- [ ] Có giới hạn và uncertainty.
- [ ] Có thể so sánh giữa khu vực/kịch bản.

## 6. Phụ thuộc
T043/T047 cung cấp hình thái và vi khí hậu; T050 dùng assessment để đánh giá phương án.
