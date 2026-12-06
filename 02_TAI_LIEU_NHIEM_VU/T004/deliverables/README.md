# T004 — Bộ hồ sơ bàn giao

Đây là thư mục deliverables (sản phẩm bàn giao) của nhiệm vụ T004.

## Đọc theo thứ tự

1. **[T004_Architecture_v3.md](T004_Architecture_v3.md)** — nguồn nội dung chuẩn; mọi sửa đổi kiến trúc phải cập nhật file này trước.
2. **PDF** — đang chờ workflow tạo thành công; chưa phát hành file để tránh liên kết hỏng.
3. **DOCX** — đang chờ workflow tạo thành công; chưa phát hành file để tránh liên kết hỏng.
4. **[T004_Architecture_v3.drawio](T004_Architecture_v3.drawio)** — sơ đồ nhiều trang có thể chỉnh sửa bằng diagrams.net / draw.io.

## Đồng bộ phiên bản

- Markdown là nguồn sự thật của nội dung.
- Draw.io là nguồn sự thật của sơ đồ.
- Word/PDF được sinh bởi GitHub Actions từ Markdown. Workflow đã được thêm; lần chạy đầu tạo DOCX thành công nhưng PDF lỗi do gói ngôn ngữ Babel tiếng Việt. Cấu hình đã được sửa; cần một lần chạy mới để xác nhận và commit đủ hai file.
- Nếu chỉnh sửa sơ đồ, commit file Draw.io cùng thay đổi Markdown có liên quan.
- Không sửa Word/PDF thủ công rồi để nội dung lệch khỏi Markdown.
- Không gắn nhãn VERIFIED cho hạng mục nếu thiếu log, commit hoặc test evidence.

## Trạng thái

**Bản kiến trúc tham chiếu để review/triển khai.** Các phần chưa được xác minh ở môi trường dự án được ghi TBD/NEEDS CONFIRMATION. Bộ hồ sơ này không khẳng định hệ thống đã được tích hợp hoặc nghiệm thu.
