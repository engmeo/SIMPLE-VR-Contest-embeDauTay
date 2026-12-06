# T012 — Team Workflow

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đã hoàn thành |
| Đầu ra | Team Workflow Guide |

**Mô tả gốc:** Thiết lập quy trình nhóm 5 người tự nhận task, bàn giao, review và quản lý tiến độ. Mỗi task phải có điều kiện bắt đầu (Definition of Ready) và điều kiện hoàn thành (Definition of Done).

**Nghiệm thu gốc:** Mỗi task có người nhận, người review, đầu ra, tiêu chí nghiệm thu, phụ thuộc và trạng thái. Không coi task hoàn thành chỉ vì đã nghiên cứu hoặc viết tài liệu.

## 2. Mục tiêu
T012 quy định cách nhóm nhận việc, phối hợp, review và bàn giao để không thất lạc đầu ra. Definition of Ready (DoR — điều kiện sẵn sàng) là các điều kiện tối thiểu trước khi bắt đầu. Definition of Done (DoD — điều kiện hoàn thành) là bằng chứng phải có trước khi đóng task.

## 3. Vai trò
- Owner: chịu trách nhiệm đầu ra và cập nhật tiến độ.
- Reviewer: kiểm tra độc lập theo acceptance criteria.
- Integrator: kiểm tra ảnh hưởng tới module khác và tích hợp.
- Coordinator: theo dõi phụ thuộc, ưu tiên, deadline và blocker.
Một người có thể kiêm nhiệm, nhưng từng task phải ghi rõ ai làm và ai kiểm tra. Không tự gán owner khi bảng nguồn để trống.

## 4. Definition of Ready
Task chỉ sẵn sàng khi:
1. Mục tiêu, phạm vi và phần ngoài phạm vi rõ.
2. Có deliverable và acceptance criteria.
3. Có đủ đầu vào, tài liệu, công cụ và quyền truy cập.
4. Đã xác định phụ thuộc và người cần phối hợp.
5. Có owner và reviewer/người xác nhận.
6. Câu hỏi chặn đã giải quyết hoặc được ghi thành blocker có người xử lý.

## 5. Definition of Done
Task chỉ được đóng khi:
1. Đầu ra nằm đúng vị trí, đúng định dạng và mở được.
2. Từng tiêu chí nghiệm thu đã được kiểm tra.
3. Có test/review/bằng chứng tương ứng.
4. Nguồn dữ liệu, phiên bản công cụ, giả định và giới hạn được ghi khi liên quan.
5. Lỗi nghiêm trọng đã sửa hoặc được chấp nhận có lý do và người xác nhận.
6. Tài liệu/interface liên quan đã cập nhật.
7. Reviewer xác nhận; trạng thái và link bằng chứng được ghi.

“Đã đọc”, “đã nghiên cứu”, “đã code” hoặc “đã tạo file” không tự động đồng nghĩa Done.

## 6. Luồng trạng thái
BACKLOG → READY → IN_PROGRESS → REVIEW → VERIFIED/DONE. Nếu review yêu cầu sửa, chuyển CHANGES_REQUESTED rồi quay lại REVIEW. Nếu bị chặn, dùng BLOCKED và ghi nguyên nhân, người gỡ, task ảnh hưởng và ngày cập nhật. Hoãn/hủy phải có lý do và người quyết định.

## 7. Quy tắc bàn giao
Bàn giao gồm đường dẫn file, cách mở/chạy, phiên bản, dữ liệu cần, kết quả mong đợi, known issues và việc tiếp theo. Commit có Task ID; không đưa token/password vào repo. Khi đổi schema/biến/interface phải thông báo consumer và cập nhật mapping. Khi trễ, nêu ảnh hưởng lên task phụ thuộc và phương án giảm phạm vi.

## 8. Tiêu chí nghiệm thu
- [ ] Có quy trình nhận, làm, review, sửa và đóng task.
- [ ] DoR/DoD đủ cụ thể để áp dụng.
- [ ] Mỗi task có owner, reviewer, output, acceptance và dependencies hoặc ghi chưa phân công.
- [ ] Trạng thái dựa trên bằng chứng.
- [ ] Có quy tắc blocker, bàn giao, commit và thay đổi interface.
- [ ] Thành viên mới có thể làm theo mà không cần hỏi quy trình cơ bản.

## 9. Bằng chứng và bàn giao
Bảng nguồn ghi Đã hoàn thành. Cần liên kết Team Workflow Guide thực tế và xác nhận quy trình đã được nhóm thống nhất/áp dụng:
- File hướng dẫn:
- Nơi quản lý task:
- Người xác nhận:
- Ngày áp dụng:
- Ngoại lệ chưa thống nhất:
