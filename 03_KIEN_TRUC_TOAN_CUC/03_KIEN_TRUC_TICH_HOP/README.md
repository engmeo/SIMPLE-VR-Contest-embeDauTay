# Kiến trúc tích hợp

Ghi lại interface contract giữa GAMA, integration layer và Unity/SIMPLE.

Các nội dung bắt buộc:
- Producer/consumer và ownership của state.
- Message schema và version.
- Transport/protocol sau khi prototype xác nhận.
- Frequency, latency và đồng bộ thời gian.
- Retry, timeout, reconnect và stale-data policy.
- Logging, tracing và test cases.

Không giả định JSON/API/WebSocket đã được sử dụng nếu chưa có bằng chứng triển khai.
