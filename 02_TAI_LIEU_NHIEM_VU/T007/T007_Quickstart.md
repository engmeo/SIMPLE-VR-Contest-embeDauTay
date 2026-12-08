# T007 — Bắt đầu nhanh cho thành viên mới

## 1. Khi nào cần tạo bản ghi?

Tạo bản ghi khi bạn tải dataset mới, dùng biến từ bảng/raster, tạo dữ liệu bằng phép tính, chạy mô hình để sinh kết quả, đặt giá trị tạm vì thiếu dữ liệu hoặc dùng dữ liệu giả lập để thử giao diện.

Không đợi đến lúc viết báo cáo mới tìm lại nguồn.

## 2. Chọn đúng nhãn

| Bạn đang có gì? | Nhãn |
|---|---|
| Số đo/quan sát thế giới thực, có bằng chứng thu thập | OBSERVED |
| Kết quả do mô hình tạo ra | MODEL_OUTPUT |
| Giá trị tính từ dữ liệu khác | DERIVED |
| Điều đang tạm giả định nhưng chưa xác minh | ASSUMPTION |
| Giá trị dựng để demo, minh họa hoặc test UI | ILLUSTRATIVE |

Ví dụ:
- Có bảng đo lưu lượng từ trạm và thông tin thời gian/phương pháp: có thể là OBSERVED.
- Tính tải lượng từ lưu lượng và nồng độ: DERIVED; ghi cả hai Data ID và công thức.
- Gán tạm nhiệt độ vì chưa tìm được dữ liệu: ASSUMPTION.
- Tạo 12 điểm dữ liệu để xem biểu đồ hoạt động: ILLUSTRATIVE.

## 3. Tạo bản ghi dữ liệu

1. Sao chép `T007_Data_Register_Template.csv`.
2. Tạo Data ID ổn định, ví dụ `DATA-AQUA-0001`; không tái sử dụng ID.
3. Ghi tên biến/dataset, class, tổ chức/tác giả, năm, URL/DOI và ngày truy cập.
4. Ghi đơn vị, CRS, spatial/temporal support và độ phân giải nếu áp dụng.
5. Ghi license; nếu chưa biết, chọn `PENDING_REVIEW`, không đoán.
6. Ghi phương pháp thu thập và từng bước xử lý.
7. Ghi uncertainty hoặc `NOT_REPORTED`/`NOT_ASSESSED`.
8. Ghi nơi sử dụng, owner, version và trạng thái review.

Nếu trường không áp dụng, ghi `NOT_APPLICABLE`. Nếu nguồn không báo cáo, ghi `NOT_REPORTED`. Nếu chưa kiểm tra, ghi `NOT_ASSESSED`. Đừng để trống chỉ để né câu hỏi.

## 4. Tạo bản ghi giả định

1. Sao chép `T007_Assumption_Register_Template.csv`.
2. Tạo Assumption ID, ví dụ `ASM-AQUA-0001`.
3. Viết giả định thành một câu có thể kiểm tra.
4. Ghi lý do, biến/mô hình bị ảnh hưởng, giá trị/khoảng và đơn vị nếu có.
5. Đánh giá ảnh hưởng nếu giả định sai: LOW/MEDIUM/HIGH/UNKNOWN; giải thích vì sao.
6. Ghi cách kiểm tra, dữ liệu cần có, owner và ngày xem xét lại.
7. Để OPEN cho tới khi có quyết định review; ACCEPTED không có nghĩa là đã được chứng minh.

## 5. Ví dụ giả định — không phải dữ liệu dự án

Giả sử nhóm cần kiểm thử biểu đồ DO nhưng chưa có số đo tại địa điểm:
- Tạo bản ghi ILLUSTRATIVE.
- Ghi rõ giá trị được tạo để thử giao diện.
- Không điền tên trạm đo, DOI hoặc tổ chức giả.
- Trên giao diện hiển thị “Dữ liệu minh họa — không phải số đo thực tế”.
- Không dùng giá trị này để kết luận chất lượng nước tại địa điểm.

Nếu nhóm tạm dùng một giá trị vì tin rằng nó gần điều kiện thực tế nhưng chưa có bằng chứng, đó là ASSUMPTION, không phải ILLUSTRATIVE.

## 6. Kiểm tra file trước khi gửi

Từ thư mục gốc repository, chạy:

```bash
python3 02_TAI_LIEU_NHIEM_VU/T007/scripts/validate_t007_registers.py \
  --data 02_TAI_LIEU_NHIEM_VU/T007/T007_Data_Register_Template.csv \
  --assumptions 02_TAI_LIEU_NHIEM_VU/T007/T007_Assumption_Register_Template.csv
```

Trên Windows có thể dùng `py` thay cho `python3`.

Script kiểm tra header, ID trùng, class/status không hợp lệ và một số trường bắt buộc theo loại bản ghi. Script không xác minh URL có thật, license có đúng, dữ liệu có chính xác hay khoa học có hợp lý không.

## 7. Trước khi dùng dữ liệu trong mô hình

- Kiểm tra unit và semantics với T009.
- Kiểm tra CRS, spatial support, timestep và missing-data behavior.
- Gắn Data ID/Assumption ID vào biến hoặc cấu hình mô hình.
- Với dữ liệu DERIVED, lưu công thức và input IDs.
- Với MODEL_OUTPUT, lưu model version, run ID, config và seed nếu có.
- Với T010, truyền provenance/uncertainty cùng dữ liệu khi cần.
- Không bỏ nhãn ILLUSTRATIVE khỏi UI chỉ vì dữ liệu đã được import vào engine.

## 8. Nếu không biết phải ghi gì?

- Nguồn chưa rõ: UNVERIFIED và chưa dùng làm bằng chứng.
- License chưa rõ: PENDING_REVIEW.
- Sai số chưa được đánh giá: NOT_ASSESSED.
- Nguồn không công bố sai số: NOT_REPORTED.
- Chưa biết có áp dụng hay không: hỏi data owner, không tự ghi NOT_APPLICABLE.

Quy tắc quan trọng nhất: **không bịa metadata để làm register trông đầy đủ.**
