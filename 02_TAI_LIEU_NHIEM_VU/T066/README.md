# T066 — INFERNO Scenario Package

## 1. Thông tin và yêu cầu gốc
| Nhóm | INFERNO – Khí hậu & rủi ro |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | INFERNO Scenario Package |

**Mô tả gốc:** So sánh baseline và các kịch bản SSP. Trình bày dải kết quả hoặc ensemble, mức bất định và tác động đến các thế giới nhận dữ liệu.

**Nghiệm thu gốc:** Có baseline, kịch bản, chỉ số và uncertainty note. Không khẳng định một đường dự báo duy nhất là tương lai chắc chắn.

## 2. Mục tiêu
T066 đóng gói các kịch bản khí hậu để người dùng hiểu khác biệt giữa baseline và các đường phát triển tương lai, đồng thời thấy bất định giữa mô hình. SSP là kịch bản có điều kiện, không phải lời tiên tri. Kết quả phải giữ nguồn GCM/ensemble, giai đoạn và phương pháp xử lý.

## 3. Nội dung package
Baseline; SSP scenarios; model/member list; variable/index; time slices; spatial coverage; processed data; uncertainty range; assumptions; climate forcing links; limitations; reproducibility metadata.

## 4. Quy trình
1. Chốt baseline và SSP từ T060.
2. Chốt downscaling/bias correction decision T061.
3. Tính indicators T062.
4. Tạo bảng/đồ thị so sánh cùng biến, unit, vùng và thời kỳ.
5. Trình bày median/range/ensemble spread nếu có; không chỉ một đường.
6. Gắn tác động sang các thế giới qua T065.
7. Ghi rõ phần nào là scenario output, phần nào là risk assessment.
8. Lưu dataset, script, model/member metadata và run ID.
9. Kiểm tra người khác có thể tái lập chỉ số từ input.

## 5. Tiêu chí nghiệm thu
- [ ] Có baseline và SSP scenario.
- [ ] Có chỉ số, unit, thời kỳ và vùng.
- [ ] Có ensemble/range hoặc giải thích vì sao không có.
- [ ] Có uncertainty note và limitations.
- [ ] Có mapping tới các world nhận forcing.
- [ ] Không trình bày một mô hình như tương lai chắc chắn.
- [ ] Có dữ liệu/script/version tái lập.

## 6. Phụ thuộc
T060–T065 cung cấp dữ liệu, hiệu chỉnh, chỉ số, risk, ABM và interface. Kết quả dùng trong T124/T125/T128.
