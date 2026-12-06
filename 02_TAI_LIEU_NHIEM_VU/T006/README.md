# T006 — World Scientific Dossier

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner | Chưa ghi trong bảng nguồn |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | World Scientific Dossier Template |

**Mô tả gốc:** Tạo một mẫu hồ sơ khoa học thống nhất cho cả 8 thế giới. Mỗi hồ sơ phải có vấn đề môi trường, ranh giới hệ thống, cơ chế nhân quả, biến trạng thái, dữ liệu, mô hình, giải pháp can thiệp, đối tượng chịu ảnh hưởng và giới hạn.

**Nghiệm thu gốc:** Có đủ cấu trúc để mô tả một thế giới từ nguyên nhân → quá trình → trạng thái → tác động → giải pháp. Có mục riêng cho liên kết với các thế giới khác.

## 2. Mục đích
World Scientific Dossier (hồ sơ khoa học thế giới) là tài liệu mô tả một thế giới dựa trên cơ chế, dữ liệu và giới hạn khoa học. Nó giúp nhóm không biến thế giới thành một cảnh 3D thuần trang trí. T006 tạo mẫu dùng chung, không thay thế việc viết tám hồ sơ riêng.

## 3. Cấu trúc mẫu bắt buộc
1. Tóm tắt: vấn đề, khu vực đại diện, câu hỏi cần trả lời.
2. Problem definition: vấn đề môi trường/xã hội và nhóm chịu tác động.
3. System boundary: ranh giới địa lý, thời gian, thành phần trong/ngoài hệ.
4. Causal mechanism: nguyên nhân → quá trình → biến trạng thái → tác động.
5. State variables: tên, định nghĩa, đơn vị, kiểu, miền giá trị, không gian, timestep.
6. Data inventory: nguồn, năm, độ phân giải, license, xử lý và uncertainty.
7. Model specification: loại mô hình, phương trình/quy tắc, agent, điều kiện biên và giả định.
8. Intervention catalogue: quyết định có thể thay đổi, cơ chế tác động và nguồn lực.
9. Impact distribution: lợi ích, chi phí, rủi ro và nhóm chịu ảnh hưởng.
10. Cross-world links: thế giới nguồn/nhận, biến truyền, cơ chế, đơn vị, vị trí, độ trễ.
11. Validation/review: dữ liệu đối chiếu, chuyên gia, test logic và kết quả.
12. Limitations/open questions: giới hạn và vấn đề chưa xác minh.
13. References/change log: nguồn tham khảo, phiên bản và lịch sử thay đổi.

## 4. Cách điền
- Chọn câu hỏi hẹp, có thể kiểm tra; không dùng câu hỏi bao trùm như “mô phỏng môi trường”.
- Xác định boundary trước khi chọn biến và lập cân bằng.
- Vẽ causal chain; mỗi mũi tên phải có cơ chế và điều kiện áp dụng.
- Chỉ chọn biến cần để trả lời câu hỏi; ghi định nghĩa và đơn vị.
- Gắn từng biến với nguồn T007 hoặc nhãn giả định/minh họa.
- Chọn mức mô hình phù hợp phạm vi T003: định lượng, agent rule, input/output hoặc minh họa.
- Mô tả intervention, bên hưởng lợi và bên chịu chi phí/rủi ro.
- Phân biệt verification (kiểm tra mô hình làm đúng đặc tả) với validation (đánh giá mức phù hợp với thế giới thực).
- Ghi phần chưa biết, không lấp bằng số liệu tự tạo.

## 5. Phân loại bằng chứng
OBSERVED là dữ liệu quan trắc; MODEL_OUTPUT là đầu ra mô hình; DERIVED là dữ liệu suy diễn từ nguồn khác; ASSUMPTION là giả định; ILLUSTRATIVE là giá trị minh họa cho demo. Các nhãn phải được giữ nhất quán trong hồ sơ, model và giao diện.

## 6. Tiêu chí nghiệm thu
- [ ] Mẫu có đủ 13 mục.
- [ ] Có chuỗi nguyên nhân → quá trình → trạng thái → tác động → giải pháp.
- [ ] Có mục riêng cho liên kết giữa các thế giới.
- [ ] Mỗi biến có đơn vị, không gian và thời gian.
- [ ] Dữ liệu có nguồn/license/uncertainty hoặc ghi rõ chưa biết.
- [ ] Giả định và minh họa không bị trình bày như quan trắc.
- [ ] Có mục validation, review và limitations.
- [ ] Mẫu dùng được cho cả tám thế giới mà không ép chung một phương trình.

## 7. Phụ thuộc và bàn giao
Dựa trên T001–T003; phối hợp T007 (provenance), T008 (review), T009 (dictionary), T010 (cross-world protocol). Bàn giao mẫu có hướng dẫn điền từng mục và một ví dụ minh họa được gắn nhãn rõ là ví dụ, không phải kết quả đã xác minh.
