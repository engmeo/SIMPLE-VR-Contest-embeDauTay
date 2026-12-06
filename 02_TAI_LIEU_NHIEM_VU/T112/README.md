# T112 — WebSocket Protocol

## 1. Thông tin và yêu cầu gốc
| Nhóm | Data/Backend – Dữ liệu & kết nối |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Integration Test Harness |

**Mô tả gốc:** Kiểm tra payload, connection lifecycle, reconnect, timeout và error messages giữa GAMA, WebPlatform và Unity.

**Nghiệm thu gốc:** Có log và test cho message success/failure. Kết nối mất có thể phát hiện và xử lý; không làm treo toàn bộ trải nghiệm.

## 2. WebSocket là gì?
WebSocket là giao thức giữ một kết nối hai chiều lâu dài giữa client/server để gửi message mà không phải mở request mới cho từng lần cập nhật. Connection lifecycle gồm connect, handshake, open, message, close và error. T112 kiểm tra giao tiếp thực tế giữa các thành phần, không chỉ kiểm tra socket có mở.

## 3. Hợp đồng message
Mỗi message cần type, message ID, session ID, schema version, timestamp/tick và payload. Quy định message nào request/response/event; ai là client/server; thứ tự xử lý; acknowledgement; timeout; retry; duplicate handling; error codes.

## 4. Quy trình kiểm thử
1. Xác định endpoints và vai trò GAMA/WebPlatform/Unity.
2. Chốt schema T110 và message types.
3. Test handshake/connect và trạng thái ready.
4. Gửi message hợp lệ; kiểm tra response và correlation ID.
5. Gửi payload sai schema; xác nhận error message.
6. Ngắt mạng/đóng socket; đo phát hiện disconnect.
7. Test reconnect và resync state; tránh message cũ ghi đè state mới.
8. Test timeout, retry, duplicate và message out-of-order.
9. Đảm bảo UI không treo khi server không phản hồi.
10. Thu log hai đầu và test report.

## 5. Tiêu chí nghiệm thu
- [ ] Có test connect/disconnect/message success/failure.
- [ ] Có timeout/reconnect/error handling.
- [ ] Có correlation/session IDs.
- [ ] Payload được validate.
- [ ] Mất kết nối được phát hiện; trải nghiệm không treo vô hạn.
- [ ] Có log hai đầu và cách tái hiện test.

## 6. Phụ thuộc
T004 kiến trúc; T090 linker; T110 schema; T091/T093 player lifecycle/interaction; T115 functional QA.
