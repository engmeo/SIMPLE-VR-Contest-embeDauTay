# T110 — World JSON Schema

## 1. Thông tin và yêu cầu gốc
| Nhóm | Data/Backend – Dữ liệu & kết nối |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | JSON Schema Repository |

**Mô tả gốc:** Xây JSON schema cho state, event, intervention và cross-world variables. Định nghĩa required fields, types, units và version.

**Nghiệm thu gốc:** Có version, required fields, units và validation rules. Payload sai cấu trúc có thể bị phát hiện.

## 2. JSON Schema là gì?
JSON là định dạng trao đổi dữ liệu dạng key/value và array. JSON Schema là bộ quy tắc mô tả cấu trúc hợp lệ của một JSON payload: trường nào bắt buộc, kiểu dữ liệu, miền giá trị, enum và cấu trúc lồng nhau. Nó giúp producer và consumer hiểu cùng một hợp đồng.

## 3. Nhóm schema cần có
World state; event; player action; intervention request/result; cross-world message; error response; handshake/session status. Không cần một schema khổng lồ cho mọi loại message nếu cấu trúc và vòng đời khác nhau.

## 4. Trường cần quy định
schema_version; message_id; session_id; world_id; message_type; simulation_time/tick; variable_id; value; unit; spatial reference/location; provenance class; uncertainty; payload; error code. Required fields và optional fields phải rõ; null khác missing.

## 5. Quy trình
1. Lấy canonical variables từ T009 và interface T010.
2. Liệt kê message types và consumer.
3. Định nghĩa required fields, data types, enums, formats và units.
4. Định nghĩa constraints: min/max, pattern, array length, nested object.
5. Thiết kế versioning; breaking changes tăng major version và có migration note.
6. Tạo valid/invalid example payload.
7. Chạy validator và test lỗi thiếu field, sai type, sai unit metadata và version không hỗ trợ.
8. Gắn schema version vào message; không validate bằng cách chỉ parse JSON.
9. Tài liệu hóa compatibility matrix.

## 6. Tiêu chí nghiệm thu
- [ ] Có schema cho state/event/intervention/cross-world message.
- [ ] Có required fields, types, units và version.
- [ ] Có validation rules.
- [ ] Có valid/invalid test payload.
- [ ] Payload sai cấu trúc bị phát hiện có lỗi rõ.
- [ ] Có versioning/compatibility policy.

## 7. Phụ thuộc
T009 data dictionary và T010 protocol; được dùng bởi T111–T113, GAMA, WebPlatform và Unity.
