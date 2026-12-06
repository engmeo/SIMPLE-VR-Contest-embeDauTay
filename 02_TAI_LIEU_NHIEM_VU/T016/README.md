# T016 — Water Quality Indicators

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Water Quality Indicator Dictionary |

**Mô tả gốc:** Chọn các chỉ số chất lượng nước phù hợp với vấn đề đang nghiên cứu: DO, BOD, COD, pH, nhiệt độ, độ đục, TSS, nitrate, phosphate, chlorophyll-a. Không nhất thiết phải mô hình hóa toàn bộ nếu prototype chỉ tập trung vào một vấn đề.

**Nghiệm thu gốc:** Mỗi chỉ số có định nghĩa, đơn vị, ý nghĩa, nguồn dữ liệu và giới hạn diễn giải. Không sử dụng ngưỡng tự đặt như tiêu chuẩn khoa học.

## 2. Ý nghĩa
Water quality indicators (chỉ số chất lượng nước) là các đại lượng dùng để mô tả trạng thái vật lý, hóa học hoặc sinh học của nước. Chọn chỉ số theo câu hỏi mô phỏng; không đưa tất cả vào chỉ để làm dashboard phong phú. Một chỉ số có thể phản ánh áp lực hoặc phản ứng hệ sinh thái, nhưng không nhất thiết là nguyên nhân duy nhất.

## 3. Nhóm chỉ số
- DO (dissolved oxygen — oxy hòa tan): lượng oxy hòa tan; đơn vị thường mg/L.
- BOD (biochemical oxygen demand — nhu cầu oxy sinh hóa): lượng oxy vi sinh vật cần để phân hủy chất hữu cơ theo phương pháp/thời gian xác định.
- COD (chemical oxygen demand — nhu cầu oxy hóa học): chỉ báo lượng chất có thể bị oxy hóa theo phép thử quy định.
- pH: thước đo hoạt độ ion hydro, không có đơn vị.
- Temperature: nhiệt độ nước, °C.
- Turbidity: độ đục, đơn vị tùy thiết bị/phương pháp (ví dụ NTU).
- TSS: tổng chất rắn lơ lửng, thường mg/L.
- Nitrate/phosphate: dạng dinh dưỡng cụ thể; phải ghi rõ ion hay tính theo N/P.
- Chlorophyll-a: sắc tố dùng làm chỉ báo sinh khối tảo/phytoplankton, thường µg/L.

## 4. Cách xây dictionary
1. Chốt vấn đề AQUA đang nghiên cứu và chỉ số cần thiết.
2. Với mỗi chỉ số, ghi định nghĩa đo lường, phương pháp, đơn vị và dạng hóa học.
3. Ghi nguồn dữ liệu, trạm, thời điểm, tần suất và giới hạn phát hiện nếu có.
4. Phân biệt giá trị đo, giá trị mô hình và giá trị minh họa.
5. Ghi ngưỡng chỉ khi có tiêu chuẩn/nguồn phù hợp với mục đích, khu vực và loại thủy vực.
6. Nêu giới hạn: chỉ số nào không thể dùng riêng lẻ để kết luận an toàn hay độc tính.
7. Chọn subset phù hợp prototype và giải thích vì sao loại các chỉ số khác.

## 5. Tiêu chí nghiệm thu
- [ ] Mỗi chỉ số có định nghĩa, đơn vị và ý nghĩa.
- [ ] Nguồn/phương pháp đo và phạm vi áp dụng được ghi.
- [ ] Nitrate/phosphate và các đại lượng tương tự có quy ước biểu diễn rõ.
- [ ] Ngưỡng có nguồn tiêu chuẩn; không tự đặt.
- [ ] Có giới hạn diễn giải và dữ liệu thiếu.
- [ ] Có danh sách chỉ số prototype và lý do chọn.

## 6. Phụ thuộc
T016 dùng boundary T013, dữ liệu T007 và cơ chế T018/T020; cung cấp biến cho T021, T023 và T024.
