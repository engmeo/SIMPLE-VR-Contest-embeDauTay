# T007 — Nguồn gốc dữ liệu và sổ đăng ký giả định

**Tên tiếng Anh:** Data Provenance & Assumption Register  
**Phiên bản bộ tài liệu:** 1.5.0  
**Phạm vi:** Nền tảng dữ liệu dùng chung cho toàn dự án  
**Trạng thái:** Hoàn thành bộ quy tắc và biểu mẫu; chưa có nghĩa là mọi dataset/giả định của tám thế giới đã được nhập.

## 1. T007 giải quyết vấn đề gì?

Khi một con số xuất hiện trong hồ sơ khoa học, GIS, GAMA hoặc Unity, người đọc phải biết nó đến từ đâu, ai tạo, đại diện cho khu vực/thời gian nào, dùng đơn vị gì, đã qua xử lý gì, có quyền sử dụng không và độ không chắc chắn được đánh giá ra sao.

Nếu không trả lời được, không được trình bày con số đó như dữ liệu quan trắc đã xác minh.

## 2. Bộ deliverable

1. [Quy định nguồn gốc dữ liệu và quản lý giả định](T007_Data_Provenance_Policy.md).
2. [Hướng dẫn bắt đầu nhanh](T007_Quickstart.md).
3. [Từ điển metadata và quy tắc điền trường](T007_Metadata_Schema.md).
4. [Mẫu sổ đăng ký dữ liệu — CSV](T007_Data_Register_Template.csv).
5. [Mẫu sổ đăng ký giả định — CSV](T007_Assumption_Register_Template.csv).
6. [Checklist nghiệm thu và self-review](T007_Acceptance_Checklist.md).
7. [Báo cáo bàn giao](T007_Handover_Report.md).
8. [Script kiểm tra CSV](scripts/validate_t007_registers.py).
9. [Regression tests](tests/test_validate_t007_registers.py).
10. [GitHub Actions validation workflow](../../.github/workflows/t007-validation.yml).
11. [Mapping tiêu chuẩn và tài liệu tham chiếu](T007_Standards_References_Mapping.md).
12. [Danh mục khám phá nguồn dữ liệu ứng viên](T007_Data_Source_Discovery_Register.md).
13. [Dataset Catalog — hướng dẫn theo tám thế giới](DATASET_CATALOG/README.md).
14. [Dataset Acquisition Checklist](DATASET_CATALOG/DATASET_ACQUISITION_CHECKLIST.md).
15. [Dataset Catalog Status](DATASET_CATALOG/DATASET_CATALOG_STATUS.md).
16. [Machine-readable Dataset Candidates CSV](DATASET_CATALOG/DATASET_CANDIDATES.csv).
17. [Dataset candidate catalog validator](scripts/validate_dataset_candidates.py) và [regression tests](tests/test_validate_dataset_candidates.py).
18. [T007 Dataset Lab — Python validation/simulation substitute](DATASET_LAB/README.md).
19. [Replacement integration matrix](DATASET_LAB/INTEGRATION_MATRIX.md).

## 3. Năm nhãn bằng chứng

| Nhãn | Nghĩa |
|---|---|
| OBSERVED | Đo/quan sát thực tế |
| MODEL_OUTPUT | Đầu ra do một mô hình tạo ra |
| DERIVED | Tính/biến đổi từ dữ liệu khác |
| ASSUMPTION | Điều tạm chấp nhận nhưng chưa xác minh |
| ILLUSTRATIVE | Giá trị dựng để minh họa/demo |

Nhãn phải phản ánh nguồn gốc thực tế. Import một file vào GAMA không làm nó trở thành OBSERVED. Giá trị do mô hình tạo ra không phải OBSERVED chỉ vì nó trông hợp lý.

## 4. Dùng bộ này như thế nào?

- Thành viên mới: đọc Quickstart trước.
- Người tìm/nhập dữ liệu: tạo một dòng trong Data Register cho mỗi dataset hoặc nguồn có thể quản lý riêng.
- Người xây mô hình: kiểm tra mọi biến/parameter đầu vào đã có Data ID hoặc Assumption ID.
- Người đặt giả định: ghi vào Assumption Register trước khi dùng trong mô hình.
- Người review: kiểm tra nguồn, license, đơn vị, phạm vi không gian/thời gian, xử lý và uncertainty.

Hai file CSV là biểu mẫu trống để sao chép và điền. Không ghi dữ liệu dự án giả vào biểu mẫu gốc.

## 5. Nền tảng tiêu chuẩn và nguồn tham chiếu

T007 hiện có mapping giữa các trường/quy tắc nội bộ với W3C PROV, Dublin Core, FAIR, DataCite, ISO 19115-1, ISO 19157-1, JCGM GUM và tài liệu license liên quan. Xem [Standards & References Mapping](T007_Standards_References_Mapping.md). Đây là mapping thiết kế, không phải chứng nhận tuân thủ toàn bộ tiêu chuẩn.

Danh mục nguồn ứng viên theo world được ghi tại [Data Source Discovery Register](T007_Data_Source_Discovery_Register.md); phần giải thích dataset, mục đích sử dụng, giới hạn và hướng dẫn thu thập được tổ chức trong [Dataset Catalog](DATASET_CATALOG/README.md). Các mục trong đó mới là đầu mối tìm kiếm; chưa phải dataset đã được tải, kiểm tra và phê duyệt. README cấp repository đã mô tả các miền chủ đề tổng quan của tám world, trong đó NOVA là đô thị/hạ tầng và OMEGA là vật liệu/chất thải/chu trình tài nguyên. T006 chưa hoàn tất câu hỏi nghiên cứu, ranh giới hệ thống và biến khoa học riêng cho từng world. Vì vậy GHSL/OSM và các nguồn OMEGA được ghi là ứng viên phù hợp với mô tả cấp dự án, không phải dataset đã được chọn hoặc chủ đề khoa học đã được phê duyệt.

## 6. Phạm vi và giới hạn

T007 cung cấp quy tắc, cấu trúc metadata, biểu mẫu và kiểm tra cú pháp cơ bản. T007 không tự thu thập dữ liệu, không xác nhận giấy phép thay cho chủ sở hữu dữ liệu, không định lượng uncertainty khi nguồn không cung cấp và không hoàn thành register cho cả tám thế giới.

Mọi bản ghi thực tế cần được thành viên phụ trách dữ liệu nhập, gắn bằng chứng nguồn và review. Dữ liệu thiếu nguồn phải được giữ ở trạng thái chưa xác minh hoặc thay bằng ASSUMPTION/ILLUSTRATIVE phù hợp; không tự tạo URL, DOI, license, sai số hay số đo.

## 7. Liên kết với nhiệm vụ khác

| Task | Quan hệ |
|---|---|
| T005 | Quy định vị trí lưu file và quy ước repository |
| T006 | Mỗi biến/dataset trong World Scientific Dossier cần provenance hoặc nhãn ASSUMPTION/ILLUSTRATIVE |
| T008 | Quy trình scientific review kiểm tra bằng chứng và giả định |
| T009 | Variable ID/định nghĩa/đơn vị phải khớp từ điển biến chuẩn |
| T010 | Cross-world data contract phải mang theo Data ID/provenance/uncertainty phù hợp |
| T083–T088, T094–T100 | Mô hình GAMA và pipeline GIS cần tham chiếu register thay vì chép nguồn rời rạc |

## 8. Trạng thái nghiệm thu

Bộ tài liệu và biểu mẫu T007 có thể được nghiệm thu ở cấp **documentation/tooling package** sau khi checklist và script kiểm tra đạt. Không được suy diễn điều đó thành “mọi dữ liệu dự án đã có nguồn” hoặc “mọi giả định đã được chuyên gia phê duyệt”.


**Trạng thái phiên bản 1.5.0 (2026-12-09):** bổ sung Dataset Catalog cho tám world và Python Dataset Lab để tính/đối chiếu SHA-256, kiểm tra metadata/CSV/GeoJSON, ghi nhận bằng chứng license, chạy mô phỏng số minh họa và xuất dữ liệu trung gian cho GAMA/Unity. Lab là công cụ pre-integration; chưa có dữ liệu thực tế nào được tuyên bố đã tải hoặc được phê duyệt.
