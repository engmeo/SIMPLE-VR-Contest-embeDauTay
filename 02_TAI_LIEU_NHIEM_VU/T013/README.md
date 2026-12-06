# T013 — AQUA System Boundary

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đã hoàn thành |
| Đầu ra | AQUA System Boundary Map & Note |

**Mô tả gốc:** Xác định hệ thống nước mà dự án mô phỏng: lưu vực, sông, hồ, cửa sông hoặc vùng ven biển. Xác định nguồn nước đi vào, dòng nước đi ra, vùng nhận ô nhiễm và phạm vi không gian/thời gian. Chọn một khu vực có dữ liệu thay vì dựng một đại dương chung chung.

**Nghiệm thu gốc:** Ranh giới không gian, nguồn vào/ra, đối tượng nghiên cứu và quy mô thời gian rõ ràng. Có căn cứ chọn khu vực và xác định được các thế giới liên quan.

## 2. Bản chất công việc
System boundary (ranh giới hệ thống) xác định phần nào của thế giới nước được tính trong mô hình, phần nào nằm ngoài nhưng có thể tác động vào/ra. Nếu ranh giới không rõ, nhóm không thể xác định cân bằng nước, tải lượng ô nhiễm hoặc trách nhiệm của các mô hình khác. AQUA phải là một hệ thống địa lý cụ thể, không phải “đại dương chung chung”.

## 3. Cách chọn khu vực
1. Xác định câu hỏi chính: thiếu nước, ô nhiễm, phú dưỡng, suy giảm sinh thái hay ngập.
2. Chọn loại hệ thống phù hợp: lưu vực, đoạn sông, hồ, cửa sông hoặc vùng ven biển.
3. Kiểm tra có dữ liệu địa hình, mạng sông, mưa, dòng chảy và chất lượng nước hay không.
4. Chọn phạm vi đủ nhỏ để có thể mô tả nguồn vào/ra, nhưng đủ lớn để thấy cơ chế cần nghiên cứu.
5. Ghi lý do chọn và những gì không thể đại diện cho khu vực này.

## 4. Thành phần bản đồ
- Polygon ranh giới lưu vực/vùng nghiên cứu và CRS.
- Sông, hồ, cửa sông, trạm đo và vùng habitat quan trọng.
- Inflow: mưa, dòng chảy từ thượng lưu, nước ngầm, nguồn bổ sung.
- Outflow: dòng ra hạ lưu, thấm, bốc hơi hoặc trao đổi với biển tùy hệ.
- Nguồn ô nhiễm điểm/phi điểm và vị trí nhận.
- Vùng đô thị/nông nghiệp/công nghiệp liên quan.
- Các liên kết ngoài: TERRA, NOVA, ATMOS, INFERNO, OMEGA.

## 5. Hồ sơ ranh giới phải ghi
Tên khu vực; tọa độ/CRS; diện tích; thời gian nghiên cứu; đơn vị không gian; nguồn dữ liệu; vị trí inflow/outflow; điều kiện biên; quá trình được tính/loại; lý do chọn; hạn chế dữ liệu; thế giới liên quan.

## 6. Tiêu chí nghiệm thu
- [ ] Ranh giới vẽ được trên bản đồ và có CRS.
- [ ] Có nguồn vào/ra nước và vùng nhận ô nhiễm.
- [ ] Có quy mô không gian và thời gian.
- [ ] Có căn cứ chọn khu vực dựa trên câu hỏi và dữ liệu.
- [ ] Phân biệt vùng nghiên cứu với vùng đệm/nguồn tác động ngoài ranh giới.
- [ ] Nêu rõ dữ liệu thiếu và quá trình chưa mô phỏng.
- [ ] Xác định được interface liên quan đến thế giới khác.

## 7. Phụ thuộc và bàn giao
Đầu vào cho T014–T024 và liên kết T010/T119. Bảng nguồn ghi Đã hoàn thành; bổ sung file bản đồ, CRS, nguồn dataset và phiên bản ranh giới thực tế trước khi coi hồ sơ bằng chứng là đầy đủ.
