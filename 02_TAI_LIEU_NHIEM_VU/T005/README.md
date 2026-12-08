# T005 — Quy chuẩn repository và thư mục

**Người phụ trách:** Nguyễn Anh Tuấn  
**Trạng thái:** Đang hoàn thiện — bộ quy chuẩn kỹ thuật và mẫu đã được bổ sung; cần xác nhận CI sau lần sửa cuối, kiểm thử clone sạch và kiểm tra với project GAMA/Unity thực tế.

## Mục tiêu

Giúp thành viên mới biết chính xác:
- Tài nguyên nào nằm ở đâu.
- Ai chịu trách nhiệm quản lý.
- File nào là nguồn, file nào được sinh tự động.
- Cách đặt tên, quản lý phiên bản, dữ liệu lớn và bàn giao.
- Cách định vị tài nguyên của từng thế giới mà không cần hỏi người tạo cấu trúc.

T005 không tạo sẵn tám project Unity/GAMA, không tải dữ liệu khoa học hàng loạt và không tự di chuyển project hiện có.

## Bộ deliverable

1. [Quy chuẩn repository chính](T005_Repository_Convention.md) — nguyên tắc, phạm vi và quy trình áp dụng.
2. [Đặc tả cấu trúc repository](T005_Repository_Structure_Specification.md) — cây thư mục kỹ thuật, đường dẫn cho đủ tám thế giới, GAMA, Unity, GIS, asset 3D, XR và QA.
3. [Ma trận vị trí và quyền sở hữu](T005_Folder_Ownership_Matrix.md) — canonical path, vai trò quản lý, nguồn hay file sinh tự động.
4. [Quy tắc đặt tên và quản lý phiên bản](T005_Naming_Version_Policy.md) — ID, version, branch, commit và run ID.
5. [Bộ mẫu sử dụng ngay](templates/) — task, world, project, GAMA model, dataset, asset, test và hai mẫu registry YAML.
6. [Bản đồ cấu trúc kỹ thuật](T005_Repository_Map.drawio) — sơ đồ phân biệt khu vực cấp cao hiện có và cấu trúc thực thi đích.
7. [Checklist nghiệm thu](T005_Acceptance_Checklist.md) — tiêu chí tài liệu, CI và kiểm thử vận hành.
8. [Script kiểm tra cấu trúc](scripts/validate_t005_structure.py) — kiểm tra file cốt lõi, tám mã world và bộ mẫu.
9. [Bộ bàn giao DOCX](deliverables/T005_Handover_Package.docx) và [PDF](deliverables/T005_Handover_Package.pdf) — được sinh tự động sau khi cập nhật vào nhánh main.

## Phạm vi xác nhận

- Các thư mục cấp cao 00–06 hiện có được giữ nguyên.
- `07_NOI_DUNG_THUC_THI/` là **cấu trúc đích T005 đề xuất** cho nội dung triển khai mới; chưa khẳng định đã có project hoặc dữ liệu trong đó.
- Một Unity project chung được tổ chức theo world trong `Assets/01_Worlds/`, trừ khi kiến trúc được duyệt thay đổi.
- GAMA model/experiment/parameter chia theo world; dữ liệu có kho canonical riêng và được tham chiếu bằng dataset ID.
- Project ở repository/kho ngoài phải được đăng ký, không sao chép tùy tiện.
- Không bật Git LFS trước khi thống nhất quota, chi phí, quyền truy cập và thử nghiệm clone/fetch.

## Tiến độ

- [x] Đặc tả cây thư mục đích và vị trí cho đủ tám thế giới.
- [x] Quy định cấu trúc GAMA, Unity, GIS/scientific data, asset 3D, XR/integration và QA.
- [x] Tạo ma trận canonical path và trách nhiệm.
- [x] Tạo chín mẫu hồ sơ có thể sao chép.
- [x] Bổ sung `.gitattributes` và thu hẹp `.gitignore`.
- [x] Thay sơ đồ cấp cao bằng sơ đồ kỹ thuật chi tiết.
- [x] Thêm GitHub Actions validator.
- [x] Cập nhật workflow sinh bộ DOCX/PDF tổng hợp.
- [ ] Xác nhận CI validator xanh sau lần sửa cuối.
- [ ] Kiểm thử clone sạch, navigation và tạo hồ sơ mẫu bởi thành viên mới.
- [ ] Kiểm tra mở/chạy project Unity/GAMA khi xác định được project thực tế.
- [ ] Review và nghiệm thu cuối cùng.

## Cách dùng nhanh cho thành viên mới

1. Đọc [đặc tả cấu trúc](T005_Repository_Structure_Specification.md).
2. Tra [ma trận vị trí](T005_Folder_Ownership_Matrix.md) để biết file cần lưu ở đâu và ai quản lý.
3. Sao chép mẫu phù hợp trong `templates/`; không sửa template gốc.
4. Chạy kiểm tra cấu trúc từ thư mục gốc:

```bash
python3 02_TAI_LIEU_NHIEM_VU/T005/scripts/validate_t005_structure.py
```

5. Kiểm tra [checklist nghiệm thu](T005_Acceptance_Checklist.md). CI xanh chỉ xác nhận tài liệu/mẫu hợp lệ, không chứng minh project GAMA/Unity đã mở hoặc chạy được.

## Liên quan

- [Danh mục nhiệm vụ](../../05_QUAN_LY_DU_AN/danh-muc-nhiem-vu.md)
- [README repository](../../README.md)
