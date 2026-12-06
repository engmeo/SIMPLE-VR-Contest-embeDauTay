# T026 — Species-Habitat Requirements

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAIA – Rừng & đa dạng sinh học |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | Species-Habitat Requirement Matrix |

**Mô tả gốc:** Lập danh mục nhóm loài mục tiêu hoặc loài chỉ thị. Với từng nhóm, xác định yêu cầu về sinh cảnh, thức ăn, diện tích sống và mức nhạy cảm trước nhiễu động.

**Nghiệm thu gốc:** Mỗi loài/nhóm có thông tin habitat, food, disturbance sensitivity và nguồn. Không khẳng định sự hiện diện của loài nếu chưa có dữ liệu xác nhận.

## 2. Mục tiêu
T026 xác định sinh cảnh nào cần thiết cho nhóm loài được chọn và điều kiện nào khiến sinh cảnh đó suy giảm. Habitat (sinh cảnh) không chỉ là vị trí trên bản đồ; nó gồm cấu trúc thực vật, thức ăn, nước, nơi sinh sản/ẩn náu và mức nhiễu động. Ma trận này cung cấp căn cứ cho phân mảnh sinh cảnh và mô hình sinh thái.

## 3. Chọn loài/nhóm
Ưu tiên nhóm có vai trò sinh thái, tình trạng bảo tồn hoặc độ nhạy phù hợp câu hỏi GAIA. Có thể dùng functional group (nhóm chức năng) thay vì liệt kê mọi loài. Phân biệt loài đã ghi nhận tại khu vực, loài có vùng phân bố bao trùm khu vực và loài chỉ được chọn làm ví dụ giả định.

## 4. Trường dữ liệu
Taxon/group; evidence of occurrence; habitat type; canopy/vegetation structure; food resources; water requirement; home-range/area requirement nếu có nguồn; breeding/refuge needs; disturbance sensitivity; barrier sensitivity; ecological role; source; year; uncertainty; applicability.

## 5. Quy trình
1. Dùng baseline T025 để xác định sinh cảnh hiện có.
2. Chọn nhóm loài phù hợp câu hỏi, không chọn quá nhiều.
3. Tra cứu nguồn phân bố và yêu cầu sinh cảnh; ghi tác giả/năm/khu vực.
4. Ghi yêu cầu về thức ăn, nơi sống, diện tích và nhiễu động.
5. Phân biệt dữ liệu có ghi nhận với suy luận từ vùng phân bố.
6. Xác định biến không gian có thể dùng trong GIS, như loại habitat, canopy cover hoặc distance to road.
7. Đánh dấu thông tin chưa có nguồn; không gán hiện diện thực tế.
8. Rà soát tính nhất quán giữa habitat requirement và lớp dữ liệu T025.

## 6. Tiêu chí nghiệm thu
- [ ] Mỗi loài/nhóm có habitat, food, disturbance sensitivity.
- [ ] Có vai trò sinh thái và nguồn tham khảo.
- [ ] Phân biệt hiện diện đã xác nhận với giả định.
- [ ] Có điều kiện áp dụng và uncertainty.
- [ ] Có thể ánh xạ yêu cầu sang dữ liệu không gian.
- [ ] Không khẳng định sự hiện diện nếu thiếu bằng chứng.

## 7. Phụ thuộc
T025 cung cấp lớp sinh cảnh; T028 dùng yêu cầu để diễn giải connectivity; T029/T030 dùng để đánh giá suy thoái và phục hồi; T032/T033 dùng làm đầu vào mô hình/kịch bản.
