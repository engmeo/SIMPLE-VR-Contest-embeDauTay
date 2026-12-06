# T024 — AQUA Intervention Scenarios

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | AQUA Intervention Scenarios |

**Mô tả gốc:** Xây dựng các kịch bản giảm tải dinh dưỡng, xử lý nước thải hoặc phục hồi vùng đệm. Chạy baseline và intervention để so sánh chất lượng nước, hệ sinh thái và chi phí. Nhận tác động từ các thế giới khác khi có liên kết.

**Nghiệm thu gốc:** Có baseline, biện pháp can thiệp, đầu vào, đầu ra và giới hạn. Có thể so sánh trước/sau; không tuyên bố là dự báo thực tế nếu mô hình chưa được hiệu chuẩn và xác thực.

## 2. Mục tiêu
Intervention scenario (kịch bản can thiệp) là phép thử có kiểm soát: giữ điều kiện nền như nhau, thay đổi một biện pháp và so sánh kết quả. AQUA cần cho thấy biện pháp cải thiện nước có thể tốn nguồn lực hoặc chuyển tác động sang thế giới khác như thế nào.

## 3. Nhóm kịch bản
- Nutrient reduction: giảm tải nitrate/phosphate từ nguồn đã xác định.
- Wastewater treatment: tăng mức thu gom/xử lý hoặc thay đổi hiệu suất giả định có căn cứ.
- Riparian buffer restoration: phục hồi vùng đệm ven sông để giảm runoff/erosion theo cơ chế phù hợp.
Chỉ chọn biện pháp gắn với T017/T018 và có thể biểu diễn bằng mô hình hiện có.

## 4. Thiết kế thí nghiệm
1. Định nghĩa baseline: trạng thái, dữ liệu, tham số, thời đoạn và điều kiện biên.
2. Chọn một intervention và mô tả cơ chế tác động.
3. Xác định biến điều khiển, mức thay đổi và nguồn tham số.
4. Giữ các điều kiện khác cố định để tách ảnh hưởng của can thiệp.
5. Định nghĩa output: tải lượng, nồng độ, chỉ số nước, phản ứng sinh thái, chi phí/nguồn lực.
6. Nếu có nhiều can thiệp, chạy riêng từng phương án trước khi thử kết hợp.
7. Khi phù hợp, chạy lặp/độ nhạy để xem kết quả phụ thuộc tham số đến đâu.
8. Ghi tác động nhận từ TERRA/NOVA/ATMOS và điều kiện ghép nối.
9. Nêu rõ kết quả là mô phỏng, minh họa hay đã được kiểm chứng.

## 5. Bảng kết quả
Scenario ID; baseline/intervention; parameter changed; fixed assumptions; input dataset/version; output indicator/unit; result; cost/resource; cross-world impact; uncertainty; model version; run ID.

## 6. Tiêu chí nghiệm thu
- [ ] Có baseline xác định rõ.
- [ ] Có ít nhất một intervention mô tả được cơ chế.
- [ ] Đầu vào/đầu ra, đơn vị và tham số thay đổi rõ.
- [ ] Có so sánh trước/sau trong cùng điều kiện.
- [ ] Có chi phí/nguồn lực và ảnh hưởng liên thế giới nếu áp dụng.
- [ ] Có giới hạn, uncertainty và trạng thái validation.
- [ ] Không trình bày output chưa hiệu chuẩn/xác thực như dự báo thực tế.

## 7. Phụ thuộc và bàn giao
Dựa trên T013–T023; kết nối TERRA/NOVA/ATMOS qua T010/T113; kết quả có thể dùng trong T124/T125. Bàn giao scenario package, cấu hình chạy, dữ liệu, kết quả và hướng dẫn tái lập.
