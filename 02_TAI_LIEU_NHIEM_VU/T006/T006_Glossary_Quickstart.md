# T006 — Bảng thuật ngữ và hướng dẫn đọc nhanh

Tài liệu dành cho thành viên mới. Mục tiêu là hiểu ý nghĩa trước khi dùng thuật ngữ chuyên ngành. Tiếng Anh được giữ trong ngoặc để tra cứu paper, tài liệu phần mềm và trao đổi quốc tế.

## 1. Hồ sơ khoa học dùng để làm gì?

Hồ sơ khoa học (World Scientific Dossier) mô tả có hệ thống một vấn đề trong một thế giới của dự án. Nó trả lời: vấn đề gì; nghiên cứu phần nào; nguyên nhân tác động qua quá trình nào; cần đo đại lượng nào; dữ liệu từ đâu; mô hình làm gì; giải pháp có đánh đổi gì; và kết luận đã được kiểm tra đến đâu.

Đây không phải kịch bản, danh sách asset hay bằng chứng rằng mô phỏng đã chạy.

## 2. Thuật ngữ quan trọng

| Thuật ngữ | Hiểu đơn giản | Ví dụ |
|---|---|---|
| System (hệ thống) | Phần sự vật/quá trình đang nghiên cứu | Một hồ nhận nước từ lưu vực |
| System Boundary (ranh giới hệ thống) | Giới hạn phần được đưa vào nghiên cứu | Một hồ và các nguồn nước chảy vào |
| Driver (tác nhân thúc đẩy) | Yếu tố làm hệ thống thay đổi | Mưa, nhiệt độ, hoạt động nông nghiệp |
| Pressure (áp lực) | Tác động gây sức ép lên hệ thống | Dinh dưỡng chảy vào hồ |
| Receptor (đối tượng tiếp nhận tác động) | Thành phần bị ảnh hưởng | Cá, sinh cảnh, cộng đồng dùng nước |
| Causal Mechanism (cơ chế nhân quả) | Các bước giải thích vì sao nguyên nhân dẫn đến kết quả | Dinh dưỡng tăng → tảo tăng → phân hủy tiêu thụ oxy |
| Correlation (tương quan) | Hai đại lượng thay đổi cùng nhau; chưa chứng minh quan hệ nhân quả | Nhiệt độ và tảo cùng tăng |
| Hypothesis (giả thuyết) | Lời giải thích đang chờ kiểm tra | Nhiệt độ cao góp phần làm tảo tăng |
| Variable (biến) | Đại lượng mô tả/đo hệ thống | Nhiệt độ nước, lưu lượng |
| State Variable (biến trạng thái) | Đại lượng mô tả trạng thái hiện tại, có thể đổi theo thời gian | Nồng độ oxy hòa tan |
| Parameter (tham số) | Giá trị quy định cách mô hình hoạt động | Tốc độ phân hủy |
| Unit (đơn vị) | Cách biểu diễn độ lớn | mg/L, m³/s, °C |
| Spatial Support (phạm vi không gian) | Giá trị đại diện cho điểm, đoạn, vùng hay ô lưới nào | Một trạm đo hoặc ô raster |
| Temporal Support (phạm vi thời gian) | Giá trị đại diện cho thời điểm/khoảng thời gian nào | Mẫu tức thời, trung bình ngày |
| Provenance (nguồn gốc dữ liệu) | Dữ liệu đến từ đâu và đã xử lý gì | Trạm đo → làm sạch → trung bình ngày |
| Uncertainty (độ không chắc chắn) | Mức độ chưa biết chính xác giá trị/kết quả | Sai số thiết bị, thiếu mẫu |
| Assumption (giả định) | Điều tạm chấp nhận vì thiếu bằng chứng | Tạm coi nguồn thải ổn định |
| Baseline (tình huống tham chiếu) | Mốc dùng để so sánh | Tình trạng hồ trước giải pháp |
| Scenario (kịch bản) | Bộ điều kiện giả định để xem điều gì có thể xảy ra | Mưa tăng trong mô phỏng |
| Intervention (can thiệp) | Hành động chủ động làm thay đổi hệ thống | Giảm thất thoát phân bón |
| Calibration (hiệu chỉnh) | Điều chỉnh tham số bằng dữ liệu hiệu chỉnh | Tìm hệ số phân hủy phù hợp |
| Verification (kiểm tra triển khai) | Kiểm tra chương trình có làm đúng đặc tả không | Kiểm tra đơn vị và phương trình trong code |
| Validation (đối chiếu thực tế) | Kiểm tra mô hình có phù hợp dữ liệu/hiện tượng thực tế không | So đầu ra với số đo độc lập |
| Cross-world Link (liên kết liên thế giới) | Thông tin chuyển từ thế giới này sang thế giới khác | TERRA gửi dữ liệu dòng chảy sang AQUA |
| KPI (chỉ số đánh giá) | Con số dùng để đánh giá kết quả | Số ngày DO dưới ngưỡng |

## 3. Năm nhãn bằng chứng

| Nhãn | Nghĩa | Ví dụ |
|---|---|---|
| OBSERVED | Đã đo/quan sát thực tế | Số đo DO từ trạm quan trắc |
| MODEL_OUTPUT | Do mô hình tạo ra | DO từ một lần chạy mô hình |
| DERIVED | Tính ra từ dữ liệu khác | Tải lượng tính từ nồng độ và lưu lượng |
| ASSUMPTION | Giả định chưa xác minh | Giả sử nguồn thải không đổi |
| ILLUSTRATIVE | Số liệu dựng để minh họa/demo | Giá trị giả lập để thử giao diện |

Không đổi nhãn để làm kết quả trông thuyết phục hơn. Số demo không được trình bày như số đo thực tế.

## 4. Phân biệt bốn đại lượng thường bị nhầm

Ví dụ với chất dinh dưỡng trong nước:

- **Concentration (nồng độ):** trong mỗi lít nước có bao nhiêu chất, ví dụ mg/L.
- **Load (tải lượng):** khối lượng chất đi qua một mặt cắt trong một khoảng thời gian, ví dụ kg/day.
- **Stock (lượng tích trữ):** tổng khối lượng chất đang nằm trong hồ, ví dụ kg.
- **Rate/Flux (tốc độ/dòng truyền):** lượng thay đổi hoặc truyền đi trên một đơn vị thời gian (đôi khi cả diện tích).

Không thể lấy số mg/L rồi gọi là kg/day. Muốn tính tải lượng cần lưu lượng nước và phép đổi đơn vị phù hợp.

## 5. Đọc hồ sơ theo thứ tự nào?

- **Người mới:** đọc tài liệu này → xem ví dụ AQUA → đọc template.
- **Người viết hồ sơ:** làm mục 01–13; chưa biết thì ghi CHƯA XÁC ĐỊNH, không bịa dữ liệu.
- **Người làm dữ liệu/GIS:** tập trung mục 03, 05, 06 và 10.
- **Người làm GAMA:** tập trung mục 04, 05, 07, 08 và 11.
- **Người làm Unity/VR:** dùng hồ sơ để trình bày; không tự tạo lại logic khoa học đã thuộc mô hình.
- **Người rà soát:** kiểm tra mục 11–13 và checklist.

## 6. Ví dụ đọc một chuỗi nhân quả

**Dinh dưỡng chảy vào hồ → tảo phát triển → sinh khối chết và phân hủy → oxy hòa tan giảm → sinh vật thủy sinh chịu stress.**

- Dinh dưỡng chảy vào hồ: áp lực/đầu vào.
- Tảo phát triển: phản ứng của hệ thống.
- Phân hủy tiêu thụ oxy: cơ chế trung gian.
- Oxy hòa tan giảm: thay đổi trạng thái có thể đo.
- Sinh vật chịu stress: tác động lên đối tượng tiếp nhận.

Đây là cơ chế tổng quát có tài liệu hỗ trợ. Muốn kết luận nó xảy ra tại địa điểm dự án, nhóm vẫn cần dữ liệu và kiểm tra tại địa điểm đó.

## 7. Quy tắc viết để người khác không phải đoán

1. Viết câu ngắn, mỗi câu một ý chính.
2. Viết tiếng Việt trước; giữ thuật ngữ tiếng Anh trong ngoặc ở lần đầu xuất hiện.
3. Không dùng “tốt”, “xấu”, “mạnh”, “nhiều” nếu không nêu chỉ số hoặc mốc so sánh.
4. Mọi con số phải có đơn vị và nguồn, hoặc nhãn ASSUMPTION/ILLUSTRATIVE.
5. Viết rõ “chưa biết” thay vì để trống.
6. Tách điều đã quan sát, điều suy ra, điều giả định và điều mô hình dự đoán.
7. Không viết “đã kiểm định” nếu chỉ mới chạy thử hoặc thấy kết quả có vẻ hợp lý.
