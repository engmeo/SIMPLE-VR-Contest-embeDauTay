# T022 — AQUA Human-pressure ABM

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | AQUA Human-pressure ABM Specification |

**Mô tả gốc:** Thiết kế agent đại diện cho hộ dân, trang trại, nhà máy và cơ quan quản lý. Xây dựng quyết định về sử dụng nước, xả thải, xử lý nước thải hoặc tuân thủ chính sách. Chỉ triển khai khi hành vi con người thực sự ảnh hưởng đến kết quả.

**Nghiệm thu gốc:** Mỗi agent có trạng thái, mục tiêu, quy tắc quyết định, hành động, tương tác và dữ liệu đầu vào. Quy tắc có cơ sở hoặc được ghi rõ là giả định.

## 2. ABM trong AQUA
Agent-based model là mô hình trong đó các tác nhân có trạng thái và quy tắc hành động riêng; kết quả tổng thể xuất hiện từ nhiều quyết định tương tác. T022 không tạo agent chỉ để có chuyển động trên màn hình. Chỉ dùng ABM nếu quyết định của hộ dân, trang trại, nhà máy hoặc cơ quan quản lý làm thay đổi lượng nước khai thác, tải lượng xả thải hoặc mức tuân thủ.

## 3. Loại agent và trạng thái
- Household: nhu cầu nước, mức tiếp cận, chi phí, lựa chọn tiêu thụ/tiết kiệm.
- Farm: diện tích/cây trồng, nhu cầu tưới, lịch tưới, lựa chọn phân bón/biện pháp giảm rửa trôi.
- Factory: nhu cầu nước, sản lượng, chi phí xử lý, mức xả thải.
- Regulator: ngân sách/nguồn lực kiểm tra, chính sách, mức phạt/khuyến khích.
Chỉ chọn agent phù hợp dữ liệu và câu hỏi; không mặc định phải có đủ bốn nhóm.

## 4. Đặc tả mỗi agent
Agent type; attributes/state; objective; constraints; information available; decision rule; action; interaction; spatial location; update frequency; calibration data; assumptions; outputs. Quy tắc quyết định phải nêu điều kiện, không viết chung chung “agent chọn phương án tốt nhất”.

## 5. Cách xây dựng
1. Xác định biến môi trường mà hành vi sẽ tác động tới từ T014/T017/T018.
2. Chọn nhóm tác nhân có vai trò thực sự trong causal chain.
3. Định nghĩa state, objective và constraints; tránh gán hành vi phi thực tế.
4. Viết rule đơn giản có thể kiểm thử, ví dụ quyết định giảm lượng xả khi chi phí phạt kỳ vọng vượt chi phí xử lý.
5. Xác định tương tác giữa agent: cạnh tranh nguồn nước, tuân thủ kiểm tra, chia sẻ hạ tầng.
6. Ánh xạ hành động thành biến đầu ra có đơn vị: abstraction volume, discharge load, treatment fraction…
7. Phân biệt tham số có dữ liệu với giả định.
8. Kiểm tra hành vi ở trường hợp biên và chạy kịch bản baseline/intervention.

## 6. Tiêu chí nghiệm thu
- [ ] Có lý do cần ABM thay vì một hàm tổng hợp.
- [ ] Mỗi agent có state, objective, rule, action và interaction.
- [ ] Có spatial location và update timestep.
- [ ] Đầu ra gắn với biến AQUA và đơn vị.
- [ ] Rule có nguồn hoặc nhãn giả định.
- [ ] Có test hành vi và trường hợp biên.
- [ ] Không tạo agent/hành vi không liên quan câu hỏi mô phỏng.

## 7. Phụ thuộc
T017 xác định nguồn áp lực; T021 phân vai mô hình; T024 dùng ABM trong scenario. Interface qua T009/T010 và adapter T113 khi cần.
