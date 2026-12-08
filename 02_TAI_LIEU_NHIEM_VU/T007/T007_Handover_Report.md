# T007 — Báo cáo bàn giao

## 1. Mục tiêu bàn giao

Bàn giao bộ quy tắc và công cụ để quản lý nguồn gốc dữ liệu và giả định thống nhất trong THE INFINITE EARTH: THE NEXUS.

## 2. Nội dung bàn giao

| Deliverable | Vai trò |
|---|---|
| Data Provenance Policy | Quy định phân loại, nguồn, license, xử lý, uncertainty, version và review |
| Quickstart | Hướng dẫn thành viên mới tạo bản ghi |
| Metadata Schema | Định nghĩa các trường và quy ước điền |
| Data Register CSV | Mẫu đăng ký dataset/biến/đầu ra mô hình |
| Assumption Register CSV | Mẫu đăng ký giả định |
| Acceptance Checklist | Kiểm tra yêu cầu và chất lượng |
| Validator script | Kiểm tra cấu trúc CSV, ID, class/status và trường bắt buộc cơ bản |

## 3. Cách vận hành sau bàn giao

1. Data owner sao chép hai mẫu CSV và điền bản ghi thật.
2. Mỗi biến trong T006/T009 liên kết tới Data ID hoặc Assumption ID.
3. Model owner ghi input IDs, model version, run ID và cấu hình cho MODEL_OUTPUT.
4. GIS/data processor ghi rõ CRS, resolution, reprojection, resampling, aggregation và unit conversion.
5. Reviewer kiểm tra nguồn, quyền sử dụng, phạm vi đại diện và uncertainty.
6. T010 mang provenance và uncertainty phù hợp qua giao diện liên thế giới.
7. Chạy validator trước khi gửi thay đổi.

## 4. Trạng thái dữ liệu tại thời điểm bàn giao

Bộ tài liệu này **không chứa dataset thực tế đã được xác minh cho tám thế giới**. CSV là biểu mẫu trống; không có số liệu quan trắc, DOI/URL, license, uncertainty hay phê duyệt nào được tạo giả để lấp chỗ trống.

Các nhóm world cần tiếp tục:
- Lập danh sách biến và dataset thực sự sử dụng.
- Ghi Data ID cho từng nguồn và các sản phẩm DERIVED.
- Đưa giả định đang dùng vào Assumption Register.
- Kiểm tra quyền sử dụng trước khi phát hành.
- Review và cập nhật trạng thái dựa trên bằng chứng.

## 5. Ngoài phạm vi

- Thu thập dữ liệu thực địa hoặc mua/tải hàng loạt dataset.
- Chứng nhận độ chính xác của nguồn.
- Định lượng sai số khi không có phương pháp/dữ liệu.
- Scientific review độc lập cho từng world.
- Tạo GIS layer, GAMA model, Unity UI hoặc pipeline tự động đồng bộ.
- Hoàn thiện toàn bộ register cho tám thế giới.

## 6. Điều kiện đóng T007

Có thể đóng T007 ở cấp document/tooling package sau khi tất cả deliverable có mặt, script chạy thành công trên hai CSV mẫu, nội dung được self-review và các file được xác minh trên main. Không được tuyên bố dữ liệu toàn dự án đã đầy đủ hoặc đã được xác minh.
