# T005 — Repository & Folder Convention

**Owner:** Nguyễn Anh Tuấn  
**Trạng thái:** Đang hoàn thiện — đã bổ sung đặc tả kỹ thuật, ma trận vị trí, bộ mẫu và kiểm tra tự động; kiểm thử clone sạch và xác minh project thực tế vẫn cần chạy.

## Mục tiêu
Chuẩn hóa cấu trúc repository đang tồn tại, vị trí lưu trữ, naming convention, Git/versioning, dữ liệu lớn, asset và bàn giao. T005 không di chuyển hàng loạt file và không thay đổi cấu trúc project gốc của Unity/GAMA.

## Deliverables
1. [T005 Repository & Folder Convention](T005_Repository_Convention.md) — quy chuẩn chính và bản đồ vị trí.
2. [T005 Naming & Version Control Policy](T005_Naming_Version_Policy.md) — tên file, version, branch, commit và quy tắc theo công cụ.
3. [T005 Repository Structure Specification](T005_Repository_Structure_Specification.md) — cây thư mục kỹ thuật, 8 thế giới, GAMA, Unity, GIS, 3D và QA.\n4. [T005 Folder Ownership Matrix](T005_Folder_Ownership_Matrix.md) — vị trí canonical, vai trò quản lý, nguồn hay file sinh tự động.\n5. [Bộ mẫu dùng ngay](templates/) — task, world, project, GAMA model, dataset, asset, test và danh mục project/tài nguyên ngoài.\n6. [T005 Repository Structure Map](T005_Repository_Map.drawio) — sơ đồ phân tầng.
7. [T005 Repository Convention — DOCX](deliverables/T005_Repository_Convention.docx) — bản Word để review/bàn giao (được tạo tự động).
8. [T005 Handover Package — DOCX](deliverables/T005_Handover_Package.docx) — bộ bàn giao tổng hợp (được sinh tự động sau khi merge vào main).\n9. [T005 Handover Package — PDF](deliverables/T005_Handover_Package.pdf) — bản PDF tổng hợp để đọc/phát hành.\n10. [T005 Acceptance Checklist](T005_Acceptance_Checklist.md) — tiêu chí, bài test và hồ sơ nghiệm thu.\n11. [T005 automated validator](scripts/validate_t005_structure.py) — kiểm tra file đặc tả, 8 mã world và bộ mẫu.
9. [T005 Acceptance Checklist](T005_Acceptance_Checklist.md) — tiêu chí, bài test và hồ sơ nghiệm thu.\n10. [T005 automated validator](scripts/validate_t005_structure.py) — kiểm tra file đặc tả, 8 mã world và bộ mẫu.

## Phạm vi xác nhận
- Cấu trúc cấp cao hiện có được giữ nguyên.
- Không tự tạo project Unity/GAMA giả hoặc khẳng định đã tích hợp công cụ.
- RAW data không ghi đè; dữ liệu giả định/minh họa phải được gắn nhãn.
- Tài liệu đã soạn không đồng nghĩa repository/project đã vượt qua kiểm thử.

## Tiến độ
- [x] Kiểm tra cấu trúc repository hiện hành.
- [x] Soạn quy chuẩn cấu trúc và lưu trữ.
- [x] Soạn naming/version policy.
- [x] Tạo sơ đồ repository.
- [x] Tạo acceptance checklist.
- [x] Thiết lập workflow sinh DOCX/PDF tự động.
- [x] Xác nhận workflow sinh tài liệu thành công (run trước đó: [47800325569](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/47800325569)).\n- [x] Bổ sung cây thư mục đích cụ thể cho đủ 8 world và các khu vực kỹ thuật.\n- [x] Bổ sung ma trận vị trí canonical và vai trò quản lý.\n- [x] Bổ sung 9 mẫu README có thể sao chép.\n- [x] Bổ sung .gitattributes và thu hẹp .gitignore theo đường dẫn sinh tự động.\n- [x] Thêm kiểm tra cấu trúc tự động trong GitHub Actions.
- [ ] Kiểm thử clone sạch, navigation, task template và data handling.
- [ ] Kiểm tra Unity/GAMA project path và ignore rules khi project được xác định.
- [ ] Review và nghiệm thu.

## Related
- [Task register](../../05_QUAN_LY_DU_AN/danh-muc-nhiem-vu.md)
- [Project root README](../../README.md)


## Cách dùng nhanh cho thành viên mới

1. Đọc [đặc tả cấu trúc](T005_Repository_Structure_Specification.md), sau đó tra [ma trận vị trí](T005_Folder_Ownership_Matrix.md).
2. Tạo task/world/model/dataset/asset/test bằng cách sao chép mẫu trong `templates/`.
3. Trước khi thêm file lớn, kiểm tra policy trong convention; không tự bật Git LFS.
4. Chạy kiểm tra cấu trúc: `python 02_TAI_LIEU_NHIEM_VU/T005/scripts/validate_t005_structure.py`.
5. Đọc trạng thái thật trong [Acceptance Checklist](T005_Acceptance_Checklist.md). CI xanh chỉ chứng minh tài liệu và template đúng cấu trúc; không chứng minh Unity/GAMA đã mở/chạy được.
