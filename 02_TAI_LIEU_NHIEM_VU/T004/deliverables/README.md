# T004 — Bộ hồ sơ bàn giao

Đây là thư mục deliverables (sản phẩm bàn giao) của nhiệm vụ T004.

## Đọc theo thứ tự

1. **[T004_Architecture_v3.md](T004_Architecture_v3.md)** — nguồn nội dung chuẩn; mọi sửa đổi kiến trúc phải cập nhật file này trước.
2. **[T004_Architecture_v3.pdf](T004_Architecture_v3.pdf)** — bản đọc/phát hành, đã được sinh từ Markdown.
3. **[T004_Architecture_v3.docx](T004_Architecture_v3.docx)** — bản Word để review/ghi chú, đã được sinh từ Markdown.
4. **[T004_Architecture_v3.drawio](T004_Architecture_v3.drawio)** — sơ đồ nhiều trang có thể chỉnh sửa bằng diagrams.net / draw.io.

## Đồng bộ phiên bản

- Markdown là nguồn sự thật của nội dung.
- Draw.io là nguồn sự thật của sơ đồ.
- Word/PDF được sinh bởi GitHub Actions từ Markdown và đã được commit vào thư mục này. Nếu Markdown thay đổi, kiểm tra tab Actions để xác nhận bản Word/PDF được tái tạo thành công.
- Nếu chỉnh sửa sơ đồ, commit file Draw.io cùng thay đổi Markdown có liên quan.
- Không sửa Word/PDF thủ công rồi để nội dung lệch khỏi Markdown.
- Không gắn nhãn VERIFIED cho hạng mục nếu thiếu log, commit hoặc test evidence.

## Nội dung hệ sinh thái công cụ

Tài liệu kiến trúc có bản đồ công cụ cho đủ 8 world: AQUA, GAIA, TERRA, NOVA, ATMOS, INFERNO, OMEGA và ENERGIA. Mỗi world được phân rã theo nguồn dữ liệu, tiền xử lý, mô hình/solver, phân tích/hiệu chỉnh và adapter sang GAMA/Unity. Có thêm ma trận công cụ dùng chung, quy tắc chọn công cụ, luồng tích hợp solver và lộ trình ưu tiên.

**Lưu ý:** danh sách công cụ chuyên ngành là shortlist ứng viên PROPOSED/CANDIDATE, không phải xác nhận đã cài hoặc tích hợp. Nhân viên phải lập Tool Selection Record và đưa bằng chứng trước khi nâng trạng thái.

## Trạng thái

**Bản kiến trúc tham chiếu để review/triển khai; sơ đồ Draw.io có 6 trang, trong đó trang 6 là bản đồ hệ sinh thái công cụ của tám world.** Các phần chưa được xác minh ở môi trường dự án được ghi TBD/NEEDS CONFIRMATION. Bộ hồ sơ này không khẳng định hệ thống đã được tích hợp hoặc nghiệm thu.
