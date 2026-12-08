# T007 — Từ điển metadata và quy tắc điền trường

Tài liệu này định nghĩa các cột trong hai biểu mẫu CSV. Tên cột dùng tiếng Anh dạng `snake_case` để dễ xử lý bằng Python/GIS; phần giải thích dùng tiếng Việt.

## 1. Data Register

| Trường | Bắt buộc | Ý nghĩa / quy tắc |
|---|---|---|
| data_id | Có | ID ổn định, duy nhất; ví dụ DATA-AQUA-0001 |
| title | Có | Tên dataset/biến dễ hiểu |
| description | Có | Dataset nói về gì, dùng để trả lời câu hỏi nào |
| evidence_class | Có | OBSERVED, MODEL_OUTPUT, DERIVED, ASSUMPTION hoặc ILLUSTRATIVE |
| variable_id | Khi là biến chuẩn | ID khớp T009; nếu chưa có, ghi PENDING_T009 |
| variable_name | Có | Tên biến/machine name |
| unit | Có nếu định lượng | Đơn vị rõ ràng |
| publisher_or_author | Có | Tổ chức/tác giả; nếu không rõ ghi NOT_REPORTED |
| data_year | Có nếu có | Năm dữ liệu được thu thập/tạo |
| publication_year | Có nếu có | Năm phát hành/công bố |
| source_url_or_doi | Có trừ ILLUSTRATIVE | URL/DOI nguồn gốc; không tạo URL giả |
| accessed_date | Có với nguồn ngoài | Ngày tải/truy cập dạng YYYY-MM-DD |
| license | Có | Tên license/điều khoản chính xác hoặc PENDING_REVIEW |
| license_url | Nếu có | URL điều khoản license |
| geographic_coverage | Có nếu dữ liệu không gian | Khu vực/đối tượng địa lý đại diện |
| crs | Có nếu dữ liệu không gian | CRS/EPSG hoặc NOT_REPORTED |
| spatial_support | Có nếu dữ liệu không gian | Điểm, tuyến, polygon, raster cell, lưới, vùng |
| spatial_resolution | Có nếu raster/lưới | Độ phân giải theo nguồn; không suy diễn độ chính xác |
| temporal_coverage | Có nếu dữ liệu theo thời gian | Khoảng bắt đầu/kết thúc |
| temporal_resolution | Có nếu dữ liệu theo thời gian | Tức thời, hourly, daily, monthly... |
| collection_method | Có với OBSERVED | Thiết bị/phương pháp/lấy mẫu |
| processing_steps | Có | Các bước xử lý hoặc NONE nếu không xử lý |
| parent_data_ids | Với DERIVED | Danh sách Data ID đầu vào, phân tách bằng dấu chấm phẩy |
| transformation_method | Với DERIVED | Công thức/thuật toán và phiên bản |
| model_id | Với MODEL_OUTPUT | Tên/ID mô hình |
| model_version | Với MODEL_OUTPUT | Phiên bản code/model |
| run_id | Với MODEL_OUTPUT | ID lần chạy; nếu không có ghi NOT_RECORDED |
| missing_data_policy | Có | Cách nhận biết/xử lý missing/nodata |
| uncertainty_status | Có | REPORTED, NOT_REPORTED hoặc NOT_ASSESSED |
| uncertainty_description | Có | Giá trị/phương pháp hoặc lý do chưa có |
| file_version | Có | Version nguồn hoặc version nội bộ |
| checksum_sha256 | Nếu có file | SHA-256 của file cụ thể |
| canonical_path | Nếu lưu nội bộ | Đường dẫn theo T005 |
| used_by | Có | Task/world/model/dossier đang sử dụng |
| owner | Có | Người/nhóm chịu trách nhiệm |
| record_status | Có | DRAFT, UNVERIFIED, IN_REVIEW, APPROVED, REJECTED, SUPERSEDED |
| review_date | Khi review | YYYY-MM-DD |
| notes | Không | Giới hạn, cảnh báo hoặc ghi chú khác |

Với ILLUSTRATIVE, source_url_or_doi có thể để trống nếu giá trị do nhóm tạo; phải mô tả cách tạo và ghi rõ không phải quan trắc. Với các class còn lại, nguồn gốc phải truy xuất được hoặc bản ghi ở trạng thái UNVERIFIED và không được dùng làm bằng chứng.

## 2. Assumption Register

| Trường | Bắt buộc | Ý nghĩa / quy tắc |
|---|---|---|
| assumption_id | Có | ID ổn định, duy nhất; ví dụ ASM-AQUA-0001 |
| statement | Có | Phát biểu cụ thể, có thể kiểm tra |
| rationale | Có | Vì sao phải dùng giả định; bằng chứng hiện có |
| affected_variable_ids | Có | Variable ID bị ảnh hưởng |
| affected_models_or_tasks | Có | Mô hình/task/kết luận chịu ảnh hưởng |
| assumed_value_or_range | Có | Giá trị/khoảng hoặc mô tả định tính; nếu chưa xác định ghi UNKNOWN |
| unit | Khi định lượng | Đơn vị |
| scope | Có | Không gian, thời gian và điều kiện áp dụng |
| impact_if_wrong | Có | LOW, MEDIUM, HIGH hoặc UNKNOWN |
| impact_rationale | Có | Vì sao đánh giá mức ảnh hưởng như vậy |
| verification_method | Có | Cách kiểm tra hoặc dữ liệu cần thu thập |
| sensitivity_test | Có | Phép thử độ nhạy hoặc NOT_PLANNED kèm lý do |
| evidence_data_ids | Khi có | Data ID hỗ trợ/giới hạn giả định |
| owner | Có | Người chịu trách nhiệm |
| approver | Khi được chấp thuận | Người chấp thuận; không tự điền người chưa review |
| status | Có | OPEN, ACCEPTED, REJECTED, REPLACED |
| created_date | Có | YYYY-MM-DD |
| review_date | Có | Ngày xem xét lại; có thể ghi TBD nếu chưa lên lịch |
| replaced_by | Khi REPLACED | Assumption ID hoặc Data ID thay thế |
| change_log | Có | Lịch sử thay đổi ngắn gọn |

## 3. Quy ước giá trị

- Ngày: `YYYY-MM-DD`; thời điểm có timezone: ISO 8601.
- Boolean: `TRUE`/`FALSE`.
- Danh sách ID: dùng dấu chấm phẩy trong một ô CSV.
- Không biết: để trống nếu chưa nhập, hoặc dùng trạng thái quy định như NOT_REPORTED/NOT_ASSESSED/UNKNOWN.
- Không áp dụng: `NOT_APPLICABLE`.
- Không có xử lý: `NONE`; phân biệt với chưa biết.
- Không có license xác định: `PENDING_REVIEW`, không tự suy đoán.
- Dùng dấu thập phân theo định dạng máy (ví dụ 1.25), không chèn dấu phân tách hàng nghìn.

## 4. Quan hệ giữa các bản ghi

- Một Data ID có thể hỗ trợ nhiều Variable ID.
- Một biến có thể dùng nhiều Data ID theo vùng/thời gian.
- Một bản ghi DERIVED có thể phụ thuộc nhiều Data ID.
- Một Assumption ID có thể ảnh hưởng nhiều biến/mô hình.
- MODEL_OUTPUT cần trỏ về model version/run và input IDs khi có thể.
- T009 quản lý semantics của biến; T007 quản lý nguồn và lịch sử tạo dữ liệu.
- T010 quản lý hợp đồng trao đổi; cần giữ Data ID/provenance khi dữ liệu truyền giữa các world.

## 5. Cảnh báo

Metadata đầy đủ không tự chứng minh dữ liệu chính xác. Script kiểm tra cấu trúc không thể thay thế kiểm tra nguồn, license, phép đo, đơn vị, mô hình hoặc review khoa học.
