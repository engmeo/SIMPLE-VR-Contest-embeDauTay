# T007 — Acceptance Checklist & Self-Review

| Trường | Giá trị |
|---|---|
| Task | T007 — Data Provenance & Assumption Register |
| Package version | 1.1.0 |
| Review type | Internal documentation and tooling QA |
| Review date | 2026-12-09 |
| Disposition | PASS WITH LIMITATIONS — document/tooling package |

## 1. Đối chiếu yêu cầu gốc

- [x] Có quy tắc phân loại OBSERVED, MODEL_OUTPUT, DERIVED, ASSUMPTION, ILLUSTRATIVE.
- [x] Có metadata về nguồn, tác giả/tổ chức, năm, URL/DOI, ngày truy cập.
- [x] Có trường license và trạng thái pending khi chưa rõ.
- [x] Có metadata đơn vị, CRS, độ phân giải, spatial/temporal support.
- [x] Có quy tắc ghi phương pháp thu thập và mọi bước xử lý.
- [x] Có trường uncertainty; cấm tự bịa sai số.
- [x] Có Assumption Register riêng, có owner, impact, cách kiểm tra và trạng thái.
- [x] Có hướng dẫn beginner-first bằng tiếng Việt.
- [x] Có biểu mẫu CSV có thể mở bằng spreadsheet và xử lý bằng code.
- [x] Có script kiểm tra cấu trúc register.
- [x] Script được chạy với hai template trống: exit code 0; hai cảnh báo đúng vì chưa có bản ghi.
- [x] Script được chạy với fixture tổng hợp: 1 data record + 1 assumption record hợp lệ → PASS.
- [x] Kiểm thử lỗi ID trùng: script trả lỗi và exit code 1 như mong đợi.
- [x] Self-review nội bộ và kiểm tra nội dung deliverables trên branch.

## 2. Kiểm tra chất lượng nội dung

- [x] Không trộn OBSERVED với MODEL_OUTPUT/DERIVED.
- [x] ILLUSTRATIVE phải có cảnh báo khi hiển thị.
- [x] ASSUMPTION có phạm vi, lý do, ảnh hưởng và cách kiểm tra.
- [x] Provenance chain giữ được parent IDs và bước xử lý.
- [x] License chưa rõ không bị mặc định thành license mở.
- [x] Missing data, NOT_REPORTED, NOT_ASSESSED và NOT_APPLICABLE được phân biệt.
- [x] Unit, CRS, spatial/temporal support được ghi khi áp dụng.
- [x] Không tạo URL, DOI, quan trắc, sai số hoặc phê duyệt giả.
- [x] T006/T009/T010 được liên kết đúng vai trò.

## 3. Kiểm tra script

Chạy từ root repository:

```bash
python3 02_TAI_LIEU_NHIEM_VU/T007/scripts/validate_t007_registers.py \
  --data 02_TAI_LIEU_NHIEM_VU/T007/T007_Data_Register_Template.csv \
  --assumptions 02_TAI_LIEU_NHIEM_VU/T007/T007_Assumption_Register_Template.csv
```

Kết quả smoke test:
- Hai template trống: PASS, 0 lỗi, 2 cảnh báo “chưa có bản ghi”.
- Fixture tổng hợp hợp lệ: PASS, 1 data record và 1 assumption record.
- Fixture cố tình lặp Data ID: FAIL đúng kỳ vọng, exit code 1.
- Script được biên dịch bằng Python trước khi chạy.

Script chỉ kiểm tra cấu trúc và một số điều kiện completeness. Nó không kiểm tra URL/DOI có tồn tại, license có tương thích pháp lý, dữ liệu có chính xác hay mô hình có đúng khoa học.

**Lưu ý phiên bản:** các smoke test được ghi ở mục 3 thuộc validator/package 1.0.0 trước khi mở rộng schema. Chúng không phải bằng chứng kiểm thử cho validator 1.1.0. Bản 1.1.0 bổ sung regression tests và GitHub Actions workflow; chỉ đánh dấu đạt sau khi workflow chạy thành công.

## 4. Giới hạn nghiệm thu

T007 hoàn thành ở cấp tài liệu/công cụ. Việc nhập toàn bộ dữ liệu của tám thế giới, xác minh từng nguồn, kiểm tra license, đánh giá uncertainty và chuyên gia phê duyệt từng giả định là công việc vận hành tiếp theo; không được đánh dấu hoàn tất nếu chưa có bằng chứng tương ứng.

Không có GitHub Actions/CI result được dùng làm bằng chứng cho lần review này.

## 5. Final self-review

- Commit merge: `6022e37b7c4cddf7d92dcdff92f771e2dd6a93f7`.
- Pull request: [#4 — T007 toolkit](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/pull/4).
- Deliverables: 8 file tài liệu/biểu mẫu/công cụ trong T007.
- Kết quả script: PASS theo các fixture nêu trên.
- Lỗi phát hiện: không có lỗi trong smoke test; duplicate ID bị phát hiện đúng.
- Chưa thực hiện: nhập dữ liệu thật; independent scientific/legal review; xác minh nguồn và license từng dataset; triển khai tự động tích hợp register vào GAMA/Unity.
- Reviewer: assistant — internal documentation/tooling self-review theo yêu cầu của task owner.
- Quyết định: **PASS WITH LIMITATIONS** cho document/tooling package.

Self-review nội bộ không phải independent scientific review.

**Xác minh sau merge:** cả 9 file thuộc phạm vi T007 đã được fetch lại thành công từ `main` ngày 2026-12-08. Không có GitHub Actions workflow run cho merge commit; kết quả kiểm tra là smoke test cục bộ đã mô tả ở trên.


## 6. Bổ sung phiên bản 1.1.0 — nguồn tham chiếu và cổng duyệt

- [x] Có Standards & References Mapping: phân biệt chuẩn ngoài, nguyên tắc hướng dẫn và quy ước nội bộ.
- [x] Có kiểm tra phiên bản/hiện trạng của DataCite 4.7, ISO 19115-1 (bản xuất bản và draft thế hệ mới), ISO 19157-1:2023 và JCGM GUM.
- [x] Có cảnh báo không dùng FAIR như chứng nhận độ chính xác; không dùng SPDX thay license dữ liệu; không xem PROV/Dublin Core/DataCite là các chuẩn thay thế nhau.
- [x] Có Data Source Discovery Register với candidate portals và giới hạn nguồn đã xác minh ở cấp portal/product family.
- [x] NOVA được gắn một GHSL discovery lead có điều kiện dựa trên ví dụ minh họa trong T002; không xem đó là định nghĩa world đã duyệt. OMEGA vẫn BLOCKED vì chưa có domain/research question được xác định.
- [x] Data Register mở rộng trường quality, representativeness, uncertainty, license evidence và review evidence; validator cập nhật schema tương ứng.
- [x] Có regression test tự động cho template trống, bản ghi DRAFT, duplicate ID, APPROVED thiếu legal review và APPROVED hợp lệ.
- [x] Có GitHub Actions workflow chạy compile, regression tests và validator trên hai template.
- [x] GitHub Actions run #3 (`48231841011`) trên commit `833ac601cabb64c749fddc067c49560a1b3b89a6`: SUCCESS; compile, 5 regression tests và empty-template validation đều hoàn tất thành công.
- [ ] Chưa có dataset cụ thể được chọn, tải, hash, điền và phê duyệt cho tám world.
- [ ] Chưa có independent scientific review hoặc legal review thực tế.

## 7. Kết luận nghiệm thu phiên bản 1.1.0

**PASS WITH LIMITATIONS — source-backed documentation/tooling enhancement.** GitHub Actions run #3 (`48231841011`) passed on commit `833ac601cabb64c749fddc067c49560a1b3b89a6`. Mapping tham chiếu và shortlist nguồn đã được bổ sung. Đây không phải nghiệm thu dataset, không chứng nhận tuân thủ đầy đủ tiêu chuẩn, không phải legal clearance và không thay thế scientific review. Việc hoàn thành data population phải được theo dõi bằng các bản ghi dataset thực tế và review evidence.
