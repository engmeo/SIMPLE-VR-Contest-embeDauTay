# T005 — Repository & Folder Convention

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner | Nguyễn Anh Tuấn |
| Trạng thái | Đang làm |
| Đầu ra | Repository & Folder Convention |

**Mô tả gốc:** Thiết lập cấu trúc thư mục dùng chung cho 8 thế giới, mô hình GAMA, Unity, dữ liệu GIS, tài liệu khoa học, asset 3D và kết quả kiểm thử. Quy định cách đặt tên, quản lý phiên bản và bàn giao.

**Nghiệm thu gốc:** Thành viên có thể tìm đúng tài liệu, dữ liệu và model; có quy tắc versioning; không ghi đè hoặc nhầm phiên bản.

## 2. Mục tiêu
T005 tạo quy tắc lưu trữ thống nhất để mọi thành viên biết file nằm ở đâu, file nào là nguồn gốc, file nào đã xử lý, phiên bản nào đang được dùng và cách bàn giao. Repository là kho mã/tài liệu có lịch sử thay đổi; folder convention là quy ước thư mục và tên file; versioning là quản lý phiên bản để truy lại lịch sử và khôi phục bản trước.

## 3. Phạm vi phải tổ chức
- Tài liệu dự án: requirements, scope, architecture, workflow.
- Khoa học: hồ sơ tám thế giới và liên kết liên thế giới.
- GAMA: model, experiment, parameter, output và test.
- Data/GIS: dữ liệu raw, processed, derived, metadata và export.
- Unity/XR: project, scene, script tích hợp, cấu hình và build.
- 3D assets: file nguồn, texture, bản tối ưu, collider và license.
- Integration: schema, protocol, adapter, mapping.
- QA/release: test case, bug report, log, build và hồ sơ bàn giao.

## 4. Quy ước đề xuất
Trước khi di chuyển file phải kiểm kê cấu trúc repository hiện tại và đối chiếu link đang dùng. Cấu trúc logic có thể gồm: 00_PROJECT, 01_SCIENCE, 02_TAI_LIEU_NHIEM_VU, 03_GAMA, 04_DATA, 05_GIS, 06_UNITY, 07_ASSETS_3D, 08_INTEGRATION, 09_QA, 10_RELEASE. Không tạo bản sao Unity project chỉ để ép theo cấu trúc này; giữ nguyên Assets, Packages, ProjectSettings và các thư mục Unity cần thiết.

Tên file nên dùng chữ thường, không dấu, snake_case; ngày theo YYYY-MM-DD; task folder dùng ID cố định T001…T128. Tránh tên mơ hồ như final, final2, latest_new. Tài liệu có thể ghi version vMAJOR.MINOR; Git commit là lịch sử chính.

## 5. Quy trình Git
1. Clone repository và kiểm tra branch trước khi sửa.
2. Tạo branch theo task, ví dụ task/T005-folder-convention.
3. Chỉ commit thay đổi liên quan; message có Task ID và hành động.
4. Đồng bộ main trước khi tạo Pull Request; đọc cả hai phía khi có conflict.
5. Review file và đường dẫn trước khi merge.
6. Không commit token, password, dữ liệu cá nhân hoặc file build/cache không cần thiết.
7. Asset/dataset lớn phải có chính sách lưu riêng (Git LFS hoặc kho dữ liệu được nhóm thống nhất); ghi cách tải và phiên bản.
8. Khi release, ghi commit nền, phiên bản công cụ và build tương ứng.

## 6. Quy tắc dữ liệu và asset
Dữ liệu raw không được ghi đè; mọi xử lý tạo file mới. Dataset cần metadata về nguồn, ngày tải, license, CRS, đơn vị, độ phân giải, timestep, bước xử lý và missing/nodata. Asset 3D cần file nguồn, format export, scale, origin, texture, polygon/LOD, collider và license. Unity cache/Library/Temp/build trung gian không đưa vào Git nếu không có lý do.

## 7. Tiêu chí nghiệm thu chi tiết
- [ ] Có cây thư mục thực tế và mô tả chức năng từng thư mục.
- [ ] Mọi loại tài liệu, model, data, asset và test có vị trí chuẩn.
- [ ] Có quy tắc tên file, task ID, branch, commit và version.
- [ ] Có chính sách raw/processed/derived/illustrative.
- [ ] Có hướng dẫn clone, branch, commit, review và xử lý conflict.
- [ ] Có .gitignore phù hợp, không commit secret/cache không cần thiết.
- [ ] Có hướng dẫn quản lý file lớn và license.
- [ ] Một thành viên khác tìm được file mẫu mà không cần hỏi người tạo.

## 8. Phụ thuộc và bàn giao
T005 nhận danh mục thành phần từ T004 và cấu trúc hồ sơ từ T006–T010; T117 dùng quy ước này cho technical handover. Bàn giao file convention, cây thư mục đã kiểm kê, quy tắc Git, quy tắc dữ liệu lớn và các ngoại lệ đã thống nhất. Không tuyên bố đã áp dụng nếu repository chưa được kiểm tra.
