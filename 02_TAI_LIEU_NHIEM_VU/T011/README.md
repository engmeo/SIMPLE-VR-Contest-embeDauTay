# T011 — Prototype Selection

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Prototype Prioritization Matrix |

**Mô tả gốc:** Đánh giá 8 thế giới theo mức độ quan trọng đối với thông điệp dự án, khả năng có dữ liệu, độ khó mô hình hóa, thời gian, năng lực nhóm và khả năng trình diễn. Ưu tiên những liên kết thể hiện rõ quyết định ở một thế giới gây hậu quả ở thế giới khác.

**Nghiệm thu gốc:** Có lý do chọn hoặc chưa chọn từng thế giới; nêu rõ rủi ro, dữ liệu thiếu và giá trị của từng phần đối với trải nghiệm tổng thể.

## 2. Mục tiêu
T011 quyết định phần nào cần làm sâu trong prototype với nguồn lực hữu hạn. Không phải tám thế giới đều cần có mô hình phức tạp trong bản demo đầu tiên. Prototype tốt nên chứng minh được một chuỗi nhân quả xuyên thế giới: người chơi ra quyết định, trạng thái thay đổi, tác động truyền đi và hậu quả hiển thị được.

## 3. Tiêu chí chấm ưu tiên
Đánh giá từng thế giới và từng liên kết theo thang 1–5, kèm giải thích:
- Learning value: giá trị học tập và khả năng làm rõ trade-off.
- Strategic relevance: mức liên quan đến thông điệp dự án.
- Data readiness: dữ liệu có nguồn, đơn vị, độ phân giải, license.
- Modeling feasibility: độ khó khoa học và khả năng mô phỏng.
- Integration effort: số interface và rủi ro đồng bộ.
- Demonstrability: người chơi có quan sát được trước/sau.
- Validation potential: có dữ liệu/chuyên gia để đối chiếu.
- Dependencies/risk: phụ thuộc và blocker.

Không cộng thành điểm tổng nếu chưa giải thích trọng số. Có thể trình bày từng tiêu chí riêng khi trọng số chưa có căn cứ.

## 4. Cách thực hiện
1. Lấy phạm vi T003 và learning objectives T002.
2. Tạo một hàng cho mỗi thế giới và mỗi chuỗi liên kết ứng viên.
3. Kiểm tra nguồn dữ liệu thực tế, không đồng nhất “tìm thấy file” với “dữ liệu đủ dùng”.
4. Ước lượng công sức theo model, adapter, UI, kiểm thử và review.
5. Đánh giá mức người chơi có thể nhìn thấy hậu quả và hiểu bên chịu tác động.
6. So sánh ít nhất hai phương án prototype; ghi phần được và mất.
7. Chọn lát cắt end-to-end; ghi lý do hoãn các thế giới khác.
8. Đặt điều kiện mở lại khi có dữ liệu, người thực hiện hoặc thời gian mới.

## 5. Ma trận cần có
World/link; learning value; data readiness; model complexity; integration effort; demo visibility; validation; dependencies; missing data/risk; SELECT/DEFER/REJECT; rationale; decision owner; review date.

## 6. Tiêu chí nghiệm thu
- [ ] Đánh giá đủ tám thế giới.
- [ ] Đánh giá các liên kết liên thế giới, không chỉ từng thế giới độc lập.
- [ ] Thang điểm và trọng số được giải thích.
- [ ] Lựa chọn có lý do và căn cứ về dữ liệu/công sức.
- [ ] Phần hoãn có rủi ro, dữ liệu thiếu và điều kiện mở lại.
- [ ] Có một chuỗi prototype end-to-end có thể kiểm thử.
- [ ] Không đánh đồng mức ưu tiên với tầm quan trọng khoa học.
- [ ] Có người xác nhận và phiên bản quyết định.

## 7. Phụ thuộc và bàn giao
Dựa trên T001–T003, T006–T010; quyết định ảnh hưởng T013–T113 và T118–T128. Bàn giao ma trận, quyết định đã chốt, phần hoãn và tiêu chí xem xét lại.
