# T008 — Scientific Review Process

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Expert Review Plan & Review Records |

**Mô tả gốc:** Thiết lập quy trình rà soát khoa học cho từng thế giới. Xác định chuyên môn cần người review, câu hỏi cần kiểm tra và cách ghi nhận phản biện. Nếu chưa có chuyên gia thì phải ghi rõ khoảng trống.

**Nghiệm thu gốc:** Mỗi thế giới có người review phù hợp hoặc ghi rõ chưa có reviewer. Các giả định, lỗi khoa học và điểm chưa xác minh được ghi lại.

## 2. Scientific review là gì?
Scientific review (rà soát khoa học) là việc người có chuyên môn kiểm tra câu hỏi, cơ chế, dữ liệu, giả định và cách diễn giải có hợp lý trong phạm vi áp dụng hay không. Nó không chỉ là sửa câu chữ, cũng không tự động chứng minh mô hình đúng. T008 thiết lập quy trình và hồ sơ review; không được tự điền tên chuyên gia hoặc kết luận chưa xảy ra.

## 3. Năng lực reviewer cần có
| Thế giới | Chuyên môn cần tìm |
|---|---|
| AQUA | Thủy văn, chất lượng nước, sinh thái thủy sinh |
| GAIA | Sinh thái rừng, đa dạng sinh học, phục hồi |
| TERRA | Thổ nhưỡng, xói mòn, thủy văn lưu vực |
| NOVA | Quy hoạch đô thị, thoát nước, vi khí hậu |
| ATMOS | Khí tượng, phát thải, hóa học khí quyển |
| INFERNO | Khí hậu, cực đoan, rủi ro và thích ứng |
| OMEGA | Quản lý chất thải, xử lý, phân tích vòng đời |
| ENERGIA | Hệ thống điện, tái tạo, lưu trữ, vận hành |

Ghi rõ phạm vi chuyên môn và bằng chứng phù hợp; không suy ra chuyên môn chỉ từ chức danh.

## 4. Câu hỏi review
- Ranh giới hệ thống có phù hợp câu hỏi không?
- Cơ chế nhân quả có giải thích được và có điều kiện áp dụng không?
- Biến, đơn vị và quy ước dấu có đúng không?
- Dữ liệu có nguồn, độ phân giải, license và chất lượng phù hợp không?
- Giả định nào ảnh hưởng mạnh đến kết quả?
- Mô hình có bỏ sót hoặc đếm trùng quá trình không?
- Kết luận có vượt quá bằng chứng không?
- Liên kết sang thế giới khác có cơ chế, đơn vị, vị trí và độ trễ không?
- Những lỗi nào phải sửa trước khi đưa vào prototype?

## 5. Quy trình review
1. Tác giả gửi dossier, causal diagram, data register, phiên bản model và câu hỏi review.
2. Điều phối chọn reviewer phù hợp; ghi rõ reviewer chưa được xác nhận nếu chưa có.
3. Reviewer đánh giá theo ACCEPT, MINOR REVISION, MAJOR REVISION, REJECT hoặc OUT OF SCOPE.
4. Mỗi nhận xét trỏ đến mục/biến cụ thể, nêu lý do và mức độ nghiêm trọng.
5. Tác giả trả lời từng nhận xét và liên kết commit/tài liệu sửa.
6. Reviewer xác nhận vòng sửa hoặc để vấn đề mở.
7. Nếu không có chuyên gia, trạng thái là REVIEWER_NOT_ASSIGNED; không được gắn nhãn scientifically validated.

## 6. Biểu mẫu Review Record
Review ID; World; Dossier/model version; reviewer và chuyên môn; ngày; tài liệu đã đọc; câu hỏi review; nhận xét; mức độ nghiêm trọng; phản hồi nhóm; thay đổi/commit; kết quả vòng review; vấn đề còn mở; phạm vi kết luận.

## 7. Phân biệt ba hoạt động
- Review: chuyên gia/đồng nghiệp xem xét phương pháp và giả định.
- Verification: kiểm tra code/mô hình có làm đúng đặc tả không.
- Validation: đánh giá mức độ mô hình phù hợp dữ liệu/hiện tượng thực tế.
Không dùng kết quả của một hoạt động để tuyên bố đã làm hai hoạt động còn lại.

## 8. Tiêu chí nghiệm thu
- [ ] Có kế hoạch reviewer cho tám thế giới.
- [ ] Có tiêu chí chọn người review theo chuyên môn.
- [ ] Có checklist câu hỏi khoa học.
- [ ] Có mẫu ghi nhận phản biện và phản hồi.
- [ ] Reviewer chưa có được ghi rõ là khoảng trống.
- [ ] Giả định/lỗi khoa học có trạng thái theo dõi.
- [ ] Kết luận review ghi phạm vi và giới hạn.

## 9. Phụ thuộc và bàn giao
Áp dụng cho T006 và T013–T082; cung cấp hồ sơ cho T114. Bàn giao kế hoạch, reviewer đã xác nhận (nếu có), review records và backlog điểm chưa xác minh.
