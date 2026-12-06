# T088 — Calibration & Validation

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/GAML – Mô phỏng Agent |
| Owner | Nguyễn Ngọc Kim Ngân |
| Trạng thái | Đang làm |
| Đầu ra | Model Evaluation Protocol |

**Mô tả gốc:** Thiết kế parameter sweep, sensitivity analysis, calibration và validation theo loại mô hình. Chọn chỉ số và dữ liệu tham chiếu.

**Nghiệm thu gốc:** Có parameter ranges, metrics, reference observations và limitations. Phân biệt kiểm tra logic với kiểm định bằng dữ liệu thực tế.

## 2. Phân biệt thuật ngữ
Verification (xác minh) kiểm tra model/code có thực hiện đúng đặc tả; calibration (hiệu chỉnh) chọn tham số để cải thiện độ phù hợp với dữ liệu; validation (thẩm định) đánh giá mô hình có đủ phù hợp cho mục đích sử dụng; sensitivity analysis (phân tích độ nhạy) xem output thay đổi thế nào khi tham số thay đổi; parameter sweep chạy nhiều tổ hợp tham số.

## 3. Quy trình
1. Xác định mục đích model và output cần đánh giá.
2. Liệt kê tham số, range và nguồn/assumption.
3. Chọn reference observations độc lập nếu có.
4. Chọn metric phù hợp loại output; giải thích đơn vị và ý nghĩa.
5. Tách dữ liệu calibration và validation nếu dữ liệu cho phép.
6. Thiết kế parameter sweep và random seeds.
7. Chạy lặp, lưu config, output và run ID.
8. Đánh giá sensitivity và xác định tham số chi phối.
9. Ghi lỗi logic, sai số, giới hạn dữ liệu và domain of validity.
10. Nếu không có quan trắc, chỉ báo cáo verification/face validity; không tuyên bố validation thực nghiệm.

## 4. Tiêu chí nghiệm thu
- [ ] Có parameter ranges và nguồn.
- [ ] Có metrics và reference observations hoặc ghi rõ không có.
- [ ] Có protocol sweep/sensitivity.
- [ ] Phân biệt verification, calibration và validation.
- [ ] Có kết quả, run configuration và limitations.
- [ ] Không tuyên bố validated khi chỉ kiểm tra logic.

## 5. Phụ thuộc
T083–T087 cung cấp model và scheduling; T114 dùng protocol này cho scientific QA; các model thế giới áp dụng theo nhu cầu.
