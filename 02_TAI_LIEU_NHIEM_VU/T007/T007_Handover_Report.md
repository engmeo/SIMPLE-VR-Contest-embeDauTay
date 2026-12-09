# T007 — Báo cáo bàn giao

**Package version:** 1.1.0  
**Updated:** 2026-12-09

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
| Validator script | Kiểm tra cấu trúc CSV, ID, class/status, quality/legal review fields và điều kiện cơ bản cho APPROVED |
| Regression tests | Kiểm tra template trống, bản ghi DRAFT, duplicate ID và các cổng APPROVED |
| GitHub Actions workflow | Tự động compile validator, chạy regression tests và kiểm tra hai template trống |
| Standards & References Mapping | Traceability từ quy tắc/trường T007 tới nguồn chuẩn, phạm vi và giới hạn |
| Data Source Discovery Register | Danh mục portal/product family ứng viên, caveat và quy trình admission |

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


## 7. Cập nhật bàn giao phiên bản 1.1.0

### Tài liệu mới
- `T007_Standards_References_Mapping.md`: mapping W3C PROV, DCMI, FAIR, DataCite, ISO 19115-1, ISO 19157-1, JCGM GUM, Creative Commons và SPDX với giới hạn áp dụng.
- `T007_Data_Source_Discovery_Register.md`: nguồn ứng viên ban đầu cho AQUA, GAIA, TERRA, ATMOS, INFERNO và ENERGIA; NOVA có một GHSL candidate lead chỉ dựa trên ví dụ minh họa đô thị trong T002; cần xác nhận phạm vi chính thức. OMEGA vẫn chờ định nghĩa world trong T006.

### Thay đổi schema/tooling
- Data Register bổ sung các trường quality assessment, representativeness, uncertainty components/method, license evidence, legal review, reviewer và review evidence.
- Validator kiểm tra các trường mở rộng và chặn trạng thái APPROVED nếu còn quality NOT_ASSESSED hoặc license review PENDING_REVIEW, đồng thời yêu cầu reviewer/evidence.
- CSV template và validator header được cập nhật đồng bộ.

### Giới hạn còn lại — không được che giấu
- Candidate portal không phải dataset đã chọn. Chưa có product version, geographic/time slice, file, checksum, license decision hay scientific review cho dữ liệu dự án.
- NOVA và OMEGA chưa có nguồn vì T006 chưa định nghĩa chủ đề/phạm vi của hai world.
- Các chuẩn được mapping ở mức thiết kế. Chưa triển khai PROV-O RDF, DataCite schema serialization hay ISO metadata XML profile; không tuyên bố full conformance.
- T007 chỉ có thể được gọi là **documentation/tooling package có source traceability**. Dataset population, legal review và scientific approval vẫn pending.


### Kiểm thử tự động

Đã thêm `tests/test_validate_t007_registers.py` và `.github/workflows/t007-validation.yml`. Workflow được cấu hình chạy khi PR/push thay đổi T007. GitHub Actions run #3 (`48231841011`) trên commit `833ac601cabb64c749fddc067c49560a1b3b89a6` đã SUCCESS: compile validator, regression tests và kiểm tra hai template trống đều hoàn tất. Đây là kiểm tra cấu trúc/tooling, không phải xác minh dữ liệu hoặc khoa học.
