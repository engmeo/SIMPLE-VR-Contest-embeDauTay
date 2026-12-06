# T001 — Scope & Requirements

## 1. Thông tin nhiệm vụ
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner theo bảng nguồn | Nguyễn Anh Tuấn |
| Trạng thái theo bảng nguồn | Đã hoàn thành |
| Deadline | Không ghi |
| Deliverable | Requirements Traceability Matrix |

## 2. Yêu cầu gốc
**Mô tả:** Đọc thể lệ cuộc thi, xác định yêu cầu bắt buộc, nền tảng được phép dùng, giới hạn thời gian, sản phẩm phải nộp và tiêu chí chấm điểm. Chuyển từng yêu cầu thành một đầu việc có thể kiểm tra.

**Đầu ra:** Requirements Traceability Matrix

**Nghiệm thu:** Mỗi yêu cầu có mã, nguồn tham chiếu, cách đáp ứng, task liên quan và trạng thái thực hiện. Không bỏ sót yêu cầu bắt buộc.

## 3. Ý nghĩa và phạm vi
T001 chuyển thể lệ và yêu cầu cuộc thi thành một danh sách nghĩa vụ có thể theo dõi đến tận sản phẩm và bằng chứng. Đây là “hợp đồng phạm vi” giữa nhóm với cuộc thi: nhóm phải biết điều gì bắt buộc, điều gì được phép, sản phẩm nào phải nộp và cách ban tổ chức đánh giá. Không được dựa vào trí nhớ hoặc diễn giải truyền miệng.

Requirements Traceability Matrix (RTM — ma trận truy vết yêu cầu) là bảng nối từng yêu cầu gốc với cách dự án đáp ứng, task chịu trách nhiệm và bằng chứng kiểm tra. Truy vết nghĩa là có thể đi từ một dòng thể lệ đến chức năng/file cụ thể, và đi ngược từ chức năng trong sản phẩm về yêu cầu đã tạo ra nó.

## 4. Đầu vào
- Thể lệ chính thức, phụ lục, FAQ, email/thông báo cập nhật của ban tổ chức.
- Danh sách sản phẩm phải nộp, định dạng, thời hạn, giới hạn dung lượng/thời lượng và yêu cầu trình diễn.
- Danh sách công nghệ được phép/bị hạn chế; quy định về dữ liệu, bản quyền, AI, VR/XR hoặc dịch vụ bên ngoài nếu có.
- Rubric (thang/tiêu chí chấm điểm), trọng số và điều kiện loại trực tiếp nếu được công bố.
- Danh sách task của dự án để ánh xạ yêu cầu.

Mỗi nguồn phải có tên, URL hoặc vị trí file, phiên bản/ngày ban hành và ngày nhóm truy cập. Nếu nguồn không nói rõ, ghi “cần xác nhận”; không tự biến suy đoán thành quy định.

## 5. Cách thực hiện
1. Đọc toàn bộ nguồn chính thức; chia các câu dài thành các yêu cầu nguyên tử. Một câu có nhiều nghĩa vụ thì tách thành nhiều dòng.
2. Gán mã ổn định, ví dụ COMP-001 (thể lệ), SUB-001 (sản phẩm nộp), TECH-001 (công nghệ), SCORE-001 (chấm điểm).
3. Phân loại: bắt buộc, khuyến nghị, tiêu chí chấm điểm, giới hạn kỹ thuật, sản phẩm nộp, trình diễn.
4. Giữ nguyên nội dung gốc hoặc trích đoạn đủ nhận diện; thêm diễn giải bằng ngôn ngữ có thể kiểm tra.
5. Với mỗi yêu cầu, xác định cách xác minh: kiểm tra file, chạy build, kiểm tra scene, xem video, đối chiếu rubric hoặc xin xác nhận.
6. Ánh xạ sang Task ID; nếu chưa có task thì ghi “chưa phân công”, không bỏ yêu cầu.
7. Chỉ định owner, reviewer, trạng thái và đường dẫn bằng chứng.
8. Đối chiếu ngược toàn bộ nguồn để phát hiện yêu cầu bị bỏ sót.
9. Khi thể lệ đổi, tạo change log: nội dung đổi, ngày, nguồn, task ảnh hưởng và người xác nhận.

## 6. Cấu trúc RTM
| Trường | Ý nghĩa |
|---|---|
| Requirement ID | Mã không đổi |
| Source reference | Tài liệu, mục/trang/URL |
| Original requirement | Yêu cầu gốc |
| Type / priority | Loại và mức ưu tiên |
| Verification method | Cách kiểm tra |
| Project response | Cách dự án đáp ứng |
| Related Task IDs | Task liên quan |
| Owner / reviewer | Người chịu trách nhiệm và người kiểm tra |
| Status | NOT_STARTED / IN_PROGRESS / BLOCKED / VERIFIED |
| Evidence / notes | File, log, ảnh, video, điểm chưa rõ |

## 7. Tiêu chí nghiệm thu chi tiết
- [ ] Mọi nguồn chính thức hiện có được liệt kê và định phiên bản.
- [ ] Mỗi yêu cầu có mã và tham chiếu đến nguồn.
- [ ] Yêu cầu bắt buộc đều được ánh xạ tới task hoặc người xử lý việc phân công.
- [ ] Cách đáp ứng và cách kiểm tra đủ cụ thể để người khác thực hiện.
- [ ] Điều kiện nộp, giới hạn công nghệ, thời gian và rubric đều được kiểm tra.
- [ ] Điểm chưa rõ được ghi là câu hỏi cần xác nhận.
- [ ] Có rà soát độc lập để tránh bỏ sót.
- [ ] VERIFIED chỉ được dùng khi có bằng chứng, không phải vì đã đọc hoặc đã thảo luận.

## 8. Phụ thuộc và bàn giao
T001 là đầu vào cho T003 (phạm vi), T004 (kiến trúc), T005 (repository), T011 (ưu tiên prototype), T012 (workflow) và T117 (bàn giao kỹ thuật). Khi một yêu cầu đổi, phải rà lại các task phụ thuộc.

Bảng nguồn ghi trạng thái Đã hoàn thành, nhưng trang task không tự chứng minh RTM đã được lưu. Bổ sung đường dẫn RTM, phiên bản thể lệ, người rà soát và commit thực tế:
- File RTM:
- Phiên bản/ngày nguồn:
- Reviewer:
- Commit/bằng chứng:
- Yêu cầu còn mở:
