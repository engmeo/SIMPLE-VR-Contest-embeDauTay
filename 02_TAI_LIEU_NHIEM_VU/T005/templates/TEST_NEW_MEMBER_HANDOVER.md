# T005 — Kịch bản kiểm thử tiếp nhận repository cho thành viên mới

> Người thử không nên là người đã viết T005. Không sửa file nguồn hoặc tạo thư mục production trong bài thử này.

## 1. Thông tin lượt thử

| Trường | Giá trị |
|---|---|
| Người thử | [Tên / vai trò] |
| Ngày | [YYYY-MM-DD] |
| OS | [Windows/macOS/Linux + version] |
| Repository commit | [SHA] |
| Thời gian bắt đầu/kết thúc | [HH:MM–HH:MM, timezone] |
| Kết quả | NOT RUN / PASS / FAIL / BLOCKED |

## 2. Chuẩn bị

- [ ] Clone repository vào thư mục mới, không dùng working copy cũ.
- [ ] Checkout branch/commit được chỉ định.
- [ ] Mở root README và không hỏi người viết T005 trong suốt lượt thử đầu tiên.
- [ ] Không tải dữ liệu lớn, không mở project chưa tồn tại, không tạo thư mục trong 07_NOI_DUNG_THUC_THI chỉ để hoàn thành checklist.

## 3. Bài thử điều hướng

| ID | Yêu cầu | Đường dẫn tìm được | Thời gian | Kết quả |
|---|---|---|---|---|
| N01 | Tìm mục tiêu/phạm vi dự án | | | PASS / FAIL |
| N02 | Tìm task T005 và bộ tài liệu quy chuẩn | | | PASS / FAIL |
| N03 | Tìm kiến trúc GAMA–Unity | | | PASS / FAIL |
| N04 | Tìm task register và trạng thái dự án | | | PASS / FAIL |
| N05 | Tìm nơi đặt GAMA model của AQUA | | | PASS / FAIL |
| N06 | Tìm nơi đặt Unity scene của TERRA | | | PASS / FAIL |
| N07 | Tìm nơi đặt dataset RAW và metadata của ATMOS | | | PASS / FAIL |
| N08 | Tìm nơi đặt asset 3D nguồn của GAIA | | | PASS / FAIL |
| N09 | Tìm nơi đặt test case và test result | | | PASS / FAIL |
| N10 | Tìm đúng template task/world/dataset/test | | | PASS / FAIL |

## 4. Bài thử thao tác an toàn

- [ ] Chạy validator theo hướng dẫn trong README.
- [ ] Sao chép README_TASK.md vào thư mục tạm bên ngoài repository và điền thử.
- [ ] Xác định canonical path bằng Folder Ownership Matrix.
- [ ] Xác định đúng quy tắc đặt tên và version.
- [ ] Phân biệt được cấu trúc đích với thư mục/project đã thực sự tồn tại.
- [ ] Không sửa RAW, .meta, project setting hoặc file nguồn trong lượt thử.

## 5. Vướng mắc và usability findings

| ID | Bước | Vướng mắc | Mức độ | Đề xuất |
|---|---|---|---|---|
| U01 | | | BLOCKER / MAJOR / MINOR | |

## 6. Kết luận

- Tổng thời gian tiếp nhận: [phút]
- Số bước PASS / FAIL / BLOCKED: [x/y/z]
- Có thể tự định vị tài nguyên mà không hỏi người viết T005? YES / NO
- Có thể tự tạo hồ sơ mới từ template? YES / NO
- Kết luận: PASS / CONDITIONAL PASS / FAIL
- Người thử xác nhận: [Tên]
- Reviewer xác nhận: [Tên]
