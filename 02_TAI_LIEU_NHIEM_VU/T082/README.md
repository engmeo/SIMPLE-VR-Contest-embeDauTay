# T082 — ENERGIA Scenario Package

## 1. Thông tin và yêu cầu gốc
| Nhóm | ENERGIA – Hệ thống năng lượng |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | ENERGIA Scenario Package |

**Mô tả gốc:** So sánh tỷ trọng renewable, storage, demand response và giới hạn lưới. Đánh giá chi phí, unmet demand, curtailment, phát thải và độ tin cậy.

**Nghiệm thu gốc:** Có baseline và kịch bản; báo cáo cost, unmet demand, curtailment, emissions và assumptions. Các kết quả tuân thủ ràng buộc kỹ thuật của mô hình.

## 2. Mục tiêu
T082 so sánh cấu hình hệ thống điện theo cùng phụ tải, boundary và quy tắc vận hành. Renewable share tăng không đảm bảo hệ thống tốt hơn nếu thiếu storage, lưới hoặc khả năng điều chỉnh phụ tải. Cần báo cáo cả chi phí, độ tin cậy và phát thải.

## 3. Kịch bản
Baseline; higher renewable share; storage expansion; demand response; grid constraint/upgrade; combined package. Ghi rõ công suất, thời điểm, vùng và giả định từng phương án.

## 4. Quy trình
1. Chốt baseline T075–T079.
2. Chọn thay đổi và mục tiêu của từng scenario.
3. Giữ load/weather/time horizon giống nhau nếu muốn so sánh trực tiếp.
4. Chạy optimization T080; nếu hành vi thay đổi, dùng output T081 làm input.
5. Kiểm tra solver status và constraints.
6. Báo cáo total cost, unmet demand, curtailment, emissions, storage cycling và reliability proxy.
7. Phân tích sensitivity theo load, renewable availability, fuel/cost assumptions.
8. Ghi uncertainty và giới hạn của mô hình lưới.
9. Lưu run ID, model/data version và cấu hình.

## 5. Tiêu chí nghiệm thu
- [ ] Có baseline và các scenario xác định.
- [ ] Có cost, unmet demand, curtailment, emissions và reliability metric.
- [ ] Kết quả tuân thủ constraints hoặc nêu rõ violation.
- [ ] Các phương án dùng cùng cơ sở so sánh.
- [ ] Có assumptions, sensitivity và limitations.
- [ ] Có dữ liệu/cấu hình tái lập.

## 6. Phụ thuộc
Dựa trên T075–T081; liên kết ATMOS qua emissions và INFERNO qua climate forcing; tổng hợp đánh đổi ở T121–T124.
