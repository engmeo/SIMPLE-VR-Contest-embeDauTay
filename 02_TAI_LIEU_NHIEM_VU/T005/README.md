# T005 — Quy chuẩn repository và thư mục

**Người phụ trách:** Nguyễn Anh Tuấn  
**Trạng thái:** **DONE — self-review PASS theo ủy quyền của task owner (2026-12-08).**

## Mục tiêu

Giúp thành viên mới biết chính xác:
- Tài nguyên nào nằm ở đâu.
- Ai chịu trách nhiệm quản lý.
- File nào là nguồn, file nào được sinh tự động.
- Cách đặt tên, quản lý phiên bản, dữ liệu lớn và bàn giao.
- Cách định vị tài nguyên của từng thế giới mà không cần hỏi người tạo cấu trúc.

T005 chuẩn hóa quy ước và vị trí; không tạo sẵn tám project Unity/GAMA, không tải dữ liệu khoa học hàng loạt và không tự di chuyển project hiện có.

## Bộ deliverable

1. [Quy chuẩn repository chính](T005_Repository_Convention.md).
2. [Đặc tả cấu trúc repository](T005_Repository_Structure_Specification.md).
3. [Ma trận vị trí và quyền sở hữu](T005_Folder_Ownership_Matrix.md).
4. [Quy tắc đặt tên và quản lý phiên bản](T005_Naming_Version_Policy.md).
5. [Bộ 10 mẫu sử dụng ngay](templates/).
6. [Bản đồ cấu trúc kỹ thuật](T005_Repository_Map.drawio).
7. [Checklist nghiệm thu](T005_Acceptance_Checklist.md).
8. [Script kiểm tra cấu trúc, liên kết và template](scripts/validate_t005_structure.py).
9. [Bằng chứng kiểm tra CI](evidence/ci-validation.md).
10. [Self-review và quyết định đóng task](T005_Acceptance_Checklist.md#6-self-review-report-va-quyet-dinh-dong-task).
11. [Asset Bible registry và quy tắc Asset ID](../../../../05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/README.md).

Workflow artifact chỉ là bản preview tạm và có thời hạn lưu. Bản bàn giao chính thức phải được lưu trong `02_TAI_LIEU_NHIEM_VU/T005/deliverables/` sau khi merge vào `main`; không dùng artifact làm kho lưu trữ lâu dài.

## Phạm vi xác nhận

- Các thư mục cấp cao 00–06 hiện có được giữ nguyên.
- `07_NOI_DUNG_THUC_THI/` là **cấu trúc đích T005 đề xuất** cho nội dung triển khai mới; chưa khẳng định đã có project hoặc dữ liệu trong đó.
- Một Unity project chung được tổ chức theo world trong `Assets/01_Worlds/`, trừ khi kiến trúc được duyệt thay đổi.
- GAMA model/experiment/parameter chia theo world; dữ liệu có kho canonical riêng và được tham chiếu bằng dataset ID.
- Project ở repository/kho ngoài phải được đăng ký, không sao chép tùy tiện.
- Không bật Git LFS trước khi thống nhất quota, chi phí, quyền truy cập và thử nghiệm clone/fetch.

## Tiến độ và kiểm chứng

- [x] Đặc tả cây thư mục đích và vị trí cho đủ tám thế giới.
- [x] Quy định cấu trúc GAMA, Unity, GIS/scientific data, asset 3D, XR/integration và QA.
- [x] Tạo ma trận canonical path và trách nhiệm.
- [x] Tạo chín mẫu hồ sơ có thể sao chép.
- [x] Bổ sung `.gitattributes` và thu hẹp `.gitignore`.
- [x] Thay sơ đồ cấp cao bằng sơ đồ kỹ thuật chi tiết.
- [x] GitHub Actions checkout sạch và validator: PASS.
- [x] Kiểm tra liên kết nội bộ và Draw.io XML trong validator.
- [x] Smoke test sao chép template task.
- [x] Self-review toàn bộ deliverables và giới hạn nghiệm thu theo ủy quyền của task owner.
- [x] Đóng T005 trong phạm vi quy chuẩn repository; kiểm thử độc lập bởi thành viên khác được ghi nhận là cải tiến không chặn.
- [ ] Kiểm tra mở/chạy project Unity/GAMA khi project thực tế được đưa vào repository/phạm vi.

## Cách dùng nhanh cho thành viên mới

1. Đọc [đặc tả cấu trúc](T005_Repository_Structure_Specification.md).
2. Tra [ma trận vị trí](T005_Folder_Ownership_Matrix.md) để biết file cần lưu ở đâu và ai quản lý.
3. Sao chép mẫu phù hợp trong `templates/`; không sửa template gốc.
4. Chạy kiểm tra từ thư mục gốc:

```bash
python3 02_TAI_LIEU_NHIEM_VU/T005/scripts/validate_t005_structure.py
```

5. Đọc [checklist nghiệm thu](T005_Acceptance_Checklist.md). CI xanh xác nhận cấu trúc, liên kết và mẫu; không chứng minh project GAMA/Unity đã mở hoặc chạy được. Self-review không phải independent human usability test.

## Liên quan

- [Danh mục nhiệm vụ](../../05_QUAN_LY_DU_AN/danh-muc-nhiem-vu.md)
- [README repository](../../README.md)
- [Kiến trúc tích hợp GAMA–Unity](../../03_KIEN_TRUC_TOAN_CUC/03_KIEN_TRUC_TICH_HOP/ARCH_GAMA_UNITY_RUNTIME_INTEGRATION.md)


### Asset Bible được đưa vào convention

Asset Bible được xác định là master registry ở `05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/`; source/export/texture/animation và Unity runtime asset có vị trí riêng theo Asset ID. Workbook đã được đọc và đối chiếu trong lần self-review; bản XLSX nhị phân chưa được commit vào branch này.
