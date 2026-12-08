# T007 — Acceptance Checklist & Self-Review

| Trường | Giá trị |
|---|---|
| Task | T007 — Data Provenance & Assumption Register |
| Package version | 1.0.0 |
| Review type | Internal documentation and tooling QA |
| Disposition | Pending final self-review |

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
- [ ] Script đã được chạy thành công trên hai biểu mẫu trong branch/PR.
- [ ] Self-review cuối cùng và kiểm tra file sau merge vào main.

## 2. Kiểm tra chất lượng nội dung

- [ ] Không trộn OBSERVED với MODEL_OUTPUT/DERIVED.
- [ ] ILLUSTRATIVE luôn có cảnh báo khi hiển thị.
- [ ] ASSUMPTION có phạm vi, lý do, ảnh hưởng và cách kiểm tra.
- [ ] Provenance chain giữ được parent IDs và bước xử lý.
- [ ] License chưa rõ không bị mặc định thành license mở.
- [ ] Missing data, NOT_REPORTED, NOT_ASSESSED và NOT_APPLICABLE phân biệt rõ.
- [ ] Unit, CRS, spatial/temporal support không bị bỏ qua khi áp dụng.
- [ ] Không có URL, DOI, quan trắc, sai số hoặc phê duyệt giả.
- [ ] T006/T009/T010 được liên kết đúng vai trò.

## 3. Kiểm tra script

Chạy từ root repository:

```bash
python3 02_TAI_LIEU_NHIEM_VU/T007/scripts/validate_t007_registers.py \
  --data 02_TAI_LIEU_NHIEM_VU/T007/T007_Data_Register_Template.csv \
  --assumptions 02_TAI_LIEU_NHIEM_VU/T007/T007_Assumption_Register_Template.csv
```

- [ ] Header của Data Register đúng.
- [ ] Header của Assumption Register đúng.
- [ ] Không có ID trùng.
- [ ] Class/status thuộc danh sách cho phép.
- [ ] Các trường điều kiện theo evidence class được kiểm tra.
- [ ] Script trả exit code 0 cho template hợp lệ.
- [ ] Có ghi rõ script không kiểm tra sự thật của nguồn hoặc license.

## 4. Giới hạn nghiệm thu

T007 hoàn thành ở cấp tài liệu/công cụ khi policy, schema, biểu mẫu, hướng dẫn và validator đạt. Việc nhập toàn bộ dữ liệu của tám thế giới, xác minh từng nguồn, kiểm tra license, đánh giá uncertainty và chuyên gia phê duyệt từng giả định là công việc vận hành tiếp theo; không được đánh dấu hoàn tất nếu chưa có bằng chứng tương ứng.

## 5. Final self-review

Ghi tại đây:
- Commit/PR:
- Số file đã kiểm tra:
- Kết quả script:
- Lỗi phát hiện và cách sửa:
- Những việc chưa thực hiện:
- Người review và vai trò:
- Quyết định: PASS / FAIL / PASS WITH LIMITATIONS

Self-review nội bộ không phải independent scientific review.
