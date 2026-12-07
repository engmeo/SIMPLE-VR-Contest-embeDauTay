# T005 — Acceptance Checklist & Validation Record

## Thông tin nghiệm thu

| Trường | Giá trị |
|---|---|
| Task | T005 — Repository & Folder Convention |
| Owner | Nguyễn Anh Tuấn |
| Repository | engmeo/SIMPLE-VR-Contest-embeDauTay |
| Reviewer | Chưa phân công |
| Ngày kiểm tra | Chưa thực hiện |
| Trạng thái tổng | NOT ACCEPTED — cần chạy kiểm thử và bổ sung evidence |

> Không đánh dấu PASS chỉ dựa trên việc tài liệu đã được viết. Mỗi tiêu chí phải có bằng chứng hoặc ghi rõ NOT TESTED / BLOCKED.

## A. Tiêu chí tài liệu

| ID | Tiêu chí | Bằng chứng cần có | Trạng thái |
|---|---|---|---|
| AC-01 | Có cây thư mục cấp cao thống nhất và giải thích vai trò | README + folder map | DRAFT |
| AC-02 | Có vị trí canonical cho tài liệu, GAMA, Unity/XR, GIS/data, asset, integration, QA/release | Bảng folder ownership | DRAFT |
| AC-03 | Không phá cấu trúc project gốc của Unity/GAMA | Kiểm tra project thực tế và đường dẫn | NOT TESTED |
| AC-04 | Có naming convention cho task, world, dataset, model, asset, test, branch, commit | Naming policy | DRAFT |
| AC-05 | Có quy tắc versioning và Git workflow | Version policy | DRAFT |
| AC-06 | Có phân loại RAW/PROCESSED/DERIVED/ILLUSTRATIVE/EXTERNAL/BUILD | Data policy | DRAFT |
| AC-07 | Có quy tắc file lớn, LFS/external storage và license | Storage policy | DRAFT |
| AC-08 | Có quy trình bàn giao truy vết được | Handover fields | DRAFT |

## B. Kiểm thử vận hành bắt buộc

| ID | Test | Cách kiểm tra | Kết quả hiện tại |
|---|---|---|---|
| VT-01 | Clone test | Clone repository vào thư mục sạch; kiểm tra README và các đường dẫn chính | NOT TESTED |
| VT-02 | Navigation test | Người không tạo file tìm T004 PDF, T005 policy, task register và architecture map theo README | NOT TESTED |
| VT-03 | New task test | Tạo một task folder thử theo template, có README/deliverable/evidence khi cần | NOT TESTED |
| VT-04 | Data immutability test | Tạo bản xử lý từ RAW, xác nhận RAW không bị ghi đè và metadata ghi rõ nguồn | NOT TESTED |
| VT-05 | Naming/version test | Tạo file và branch mẫu; kiểm tra tên, commit message, version, diff | NOT TESTED |
| VT-06 | Unity project test | Nếu project Unity đã nằm trong repository: mở project bằng Unity Hub, xác nhận Assets/Packages/ProjectSettings và .meta; xác nhận cache không bị track | BLOCKED — cần xác định đường dẫn project |
| VT-07 | GAMA reproducibility test | Nếu model GAMA đã nằm trong repository: chạy experiment mẫu với parameter/seed đã ghi và xác nhận output traceable | BLOCKED — cần xác định model path và môi trường |
| VT-08 | Large-file test | Xác nhận file lớn được xử lý theo chính sách LFS/external storage; clone/fetch lấy được binary thật | NOT TESTED |
| VT-09 | Secret/cache scan | Kiểm tra diff và repository để không có secret, cache hoặc build không chủ đích | NOT TESTED |

## C. Bằng chứng cần lưu

Lưu evidence trong `02_TAI_LIEU_NHIEM_VU/T005/evidence/` nếu có:
- Screenshot cây thư mục hoặc output `tree`.
- Log clone sạch và link test.
- Kết quả tạo task folder mẫu.
- Kết quả test data immutability.
- Kết quả kiểm tra .gitignore, Git LFS và secret scan.
- Ảnh/log mở Unity project và chạy GAMA experiment nếu các project đã có mặt trong repository.
- Reviewer, ngày review và commit SHA nghiệm thu.

Không lưu screenshot giả lập hoặc log không phản ánh lần chạy thật.

## D. Điều kiện kết luận

- **PASS:** AC-01 đến AC-08 được đáp ứng; các test áp dụng được chạy và có evidence; các mục BLOCKED/NOT TESTED được giải quyết hoặc được chấp thuận rõ ràng bởi reviewer.
- **CONDITIONAL PASS:** quy chuẩn tài liệu đạt, nhưng một số kiểm thử project chưa thể chạy do project chưa được đưa vào repository; phải ghi rõ phạm vi chưa xác minh và người chấp thuận.
- **FAIL:** có đường dẫn mơ hồ/trùng nguồn, quy tắc xung đột, dữ liệu gốc có nguy cơ bị ghi đè, project gốc bị phá cấu trúc hoặc không thể truy xuất phiên bản.

## E. Validation record

| Date | Commit SHA | Test | Result | Evidence | Reviewer |
|---|---|---|---|---|---|
| Chưa thực hiện | — | — | NOT TESTED | — | — |
