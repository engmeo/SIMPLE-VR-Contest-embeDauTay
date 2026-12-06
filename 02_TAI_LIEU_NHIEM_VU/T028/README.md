# T028 — Habitat Fragmentation Analysis

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAIA – Rừng & đa dạng sinh học |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | Habitat Fragmentation Analysis Plan |

**Mô tả gốc:** Xác định các mảng sinh cảnh (patch), hành lang sinh thái (corridor), vùng rìa (edge), mức cô lập và kết nối. Phân tích tác động của đường giao thông, đô thị hóa hoặc chuyển đổi đất lên tính liên tục của sinh cảnh.

**Nghiệm thu gốc:** Có metric được lựa chọn, phương pháp tính và ý nghĩa sinh thái. Kết quả thể hiện được mức độ kết nối hoặc phân mảnh thay vì chỉ hiển thị bản đồ rừng.

## 2. Khái niệm
Habitat fragmentation (phân mảnh sinh cảnh) là quá trình sinh cảnh liên tục bị chia thành các mảng nhỏ/cô lập. Patch là mảng sinh cảnh; corridor là hành lang kết nối; edge là vùng rìa chịu điều kiện khác phần lõi. Connectivity (tính kết nối) phụ thuộc cấu trúc cảnh quan và khả năng di chuyển của nhóm loài, không chỉ khoảng cách hình học.

## 3. Chỉ số có thể dùng
Patch count/size; largest patch index; edge density; core area; nearest-neighbour distance; cohesion/connectivity index; graph-based connectivity. Chỉ chọn metric có ý nghĩa với nhóm loài T026 và dữ liệu hiện có. Không báo một chỉ số duy nhất như kết luận toàn diện về đa dạng sinh học.

## 4. Quy trình phân tích
1. Chuẩn hóa lớp habitat từ T025; xác định lớp nào được coi là habitat phù hợp.
2. Chọn nhóm loài và khả năng di chuyển từ T026.
3. Xác định patch bằng quy tắc liền kề và kích thước tối thiểu; ghi rõ quy tắc.
4. Xác định corridor hoặc vùng có thể làm cầu nối.
5. Chọn metric và giải thích metric đo điều gì.
6. Đưa đường giao thông, đô thị và chuyển đổi đất vào phân tích barrier/edge.
7. Tính metric theo cùng dữ liệu/phương pháp cho baseline và kịch bản.
8. Kiểm tra độ nhạy theo ngưỡng patch, pixel size và khoảng cách kết nối.
9. Diễn giải kết quả trong giới hạn nhóm loài và khu vực.

## 5. Tiêu chí nghiệm thu
- [ ] Có định nghĩa patch/corridor/edge và quy tắc phân loại.
- [ ] Có metric, công thức/phần mềm và ý nghĩa sinh thái.
- [ ] Có xét barrier và nhóm loài mục tiêu.
- [ ] Có kiểm tra độ nhạy với tham số không gian.
- [ ] Có kết quả định lượng/bản đồ kết nối, không chỉ ảnh lớp phủ.
- [ ] Có giới hạn suy luận và dữ liệu.

## 6. Phụ thuộc
T025/T026 cung cấp habitat và yêu cầu loài; T030/T033 dùng để đánh giá phục hồi và so sánh kịch bản.
