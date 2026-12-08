# T005 — Checklist nghiệm thu và hồ sơ kiểm chứng

## 1. Thông tin nghiệm thu

| Trường | Giá trị |
|---|---|
| Nhiệm vụ | T005 — Quy chuẩn repository và thư mục |
| Repository | engmeo/SIMPLE-VR-Contest-embeDauTay |
| Nhánh thay đổi | docs/t005-operational-rebuild |
| Người phụ trách | Nguyễn Anh Tuấn |
| Người duyệt | Chưa phân công |
| Trạng thái | **CHƯA NGHIỆM THU CUỐI CÙNG** |
| Lý do | Tài liệu và kiểm tra cấu trúc đã bổ sung; chưa có bằng chứng clone sạch do thành viên mới thực hiện, chưa xác minh project GAMA/Unity thực tế. |

> Không đánh dấu PASS nếu chưa có bằng chứng chạy thật. CI kiểm tra tài liệu không thay thế kiểm thử mở project.

## 2. Checklist deliverable

| ID | Điều kiện | Tài liệu/bằng chứng | Trạng thái |
|---|---|---|---|
| D01 | Cây thư mục từ root đến GAMA, Unity, GIS, 3D, XR, integration, QA | Structure Specification | DONE — chuẩn đích |
| D02 | Có đường dẫn cho đủ 8 thế giới | Bảng world placement | DONE — chuẩn đích |
| D03 | Cấu trúc GAMA: model/include/experiment/parameter/data ref/output/test | Structure Specification | DONE — chuẩn đích |
| D04 | Cấu trúc Unity: một project, Assets theo world/module/loại tài nguyên | Structure Specification | DONE — chuẩn đích |
| D05 | Quy tắc RAW/PROCESSED/DERIVED/ILLUSTRATIVE/EXTERNAL và metadata | Structure Specification + dataset template | DONE — chuẩn đích |
| D06 | Ma trận vị trí, owner, file nguồn/sinh tự động | Folder Ownership Matrix | DONE |
| D07 | Naming, version, branch, commit, run ID | Naming & Version Policy | DONE |
| D08 | Template task/world/project/model/dataset/asset/test/registry | templates/ | DONE — 9 mẫu |
| D09 | .gitignore có phạm vi cụ thể, không ignore rộng dữ liệu nguồn | .gitignore | DONE — cần review sau khi có project thật |
| D10 | .gitattributes | .gitattributes | DONE — chưa bật LFS |
| D11 | Sơ đồ kỹ thuật đủ sâu, phân biệt hiện trạng và chuẩn đích | Draw.io | DONE — sơ đồ đã thay thế |
| D12 | Hướng dẫn thành viên mới và trạng thái trung thực | README + checklist | DONE |

## 3. Kiểm tra tự động tài liệu

| ID | Bài kiểm tra | Cách chạy | Kết quả |
|---|---|---|---|
| A01 | File cốt lõi tồn tại | GitHub Actions / validator | PENDING CI |
| A02 | Đủ 8 world ID | Validator | PENDING CI |
| A03 | Có đường dẫn GAMA, Unity, GIS, 3D, test | Validator | PENDING CI |
| A04 | Đủ 7 template và được index | Validator | PENDING CI |
| A05 | Script chạy trên Python 3 | GitHub Actions | PENDING CI |

Lệnh chạy tại thư mục gốc:
```bash
python3 02_TAI_LIEU_NHIEM_VU/T005/scripts/validate_t005_structure.py
```

## 4. Kiểm thử vận hành bắt buộc

| ID | Test | Cách thực hiện | Trạng thái |
|---|---|---|---|
| V01 | Clone sạch | Clone repository vào thư mục mới, không dùng working copy cũ | NOT TESTED |
| V02 | Navigation | Nhân sự chưa tham gia T005 tìm T004, T005, task register, architecture map theo README | NOT TESTED |
| V03 | Task template | Sao chép README_TASK, tạo task thử ở nhánh riêng, điền và kiểm tra liên kết | NOT TESTED |
| V04 | World placement | Dùng bảng world placement để định vị đúng AQUA và TERRA, đối chiếu các world còn lại | NOT TESTED |
| V05 | RAW immutability | Tạo bản processed từ dữ liệu thử, xác nhận RAW không đổi checksum | NOT TESTED |
| V06 | Dataset provenance | Kiểm tra source, license, CRS/EPSG, units, thời gian, checksum, pipeline | NOT TESTED |
| V07 | GAMA | Khi model có mặt: mở bằng GAMA, chạy experiment, lưu seed/parameters/commit/run metadata | BLOCKED — chưa xác định project thực tế |
| V08 | Unity | Khi project có mặt: mở Unity Hub, kiểm tra Assets/Packages/ProjectSettings và .meta | BLOCKED — chưa xác định project thực tế |
| V09 | LFS/external | Khi có file lớn: xác nhận quota/quyền và clone/fetch binary thật | BLOCKED — chưa phê duyệt LFS/kho ngoài |
| V10 | Secret/cache | Quét secret và xác nhận cache/build không bị track | NOT TESTED |
| V11 | Người mới sử dụng | Nhờ thành viên không viết quy chuẩn tự tìm file và tạo hồ sơ từ template | NOT TESTED |

## 5. Bằng chứng cần lưu

Lưu trong `02_TAI_LIEU_NHIEM_VU/T005/evidence/`:
- `clone-test.md`: ngày, máy/OS, commit SHA, lệnh clone, kết quả.
- `navigation-test.md`: người thử, nhiệm vụ tìm kiếm, thời gian, lỗi tìm đường dẫn.
- `template-test.md`: task thử và các template đã dùng.
- `data-integrity.md`: checksum trước/sau, dataset ID, pipeline.
- `gama-test.md`, `unity-test.md`: chỉ tạo khi project thật đã được cung cấp và mở/chạy.
- `ci-validation.md`: URL workflow, commit SHA, kết luận.
- Screenshot/log phải có ngữ cảnh, ngày chạy và không chứa credential.

## 6. Quy tắc kết luận

- **PASS:** toàn bộ D01–D12 hoàn thành; kiểm tra tự động xanh; V01–V06, V10–V11 có evidence; V07–V09 được thực hiện nếu project/kho tương ứng tồn tại và đã được nhóm đưa vào phạm vi.
- **CONDITIONAL PASS:** tài liệu/CI/navigation đạt; GAMA/Unity hoặc LFS chưa thể kiểm tra vì project/kho chưa được cung cấp; reviewer chấp thuận rõ giới hạn.
- **FAIL:** đường dẫn mâu thuẫn, có nhiều nơi canonical, RAW có nguy cơ bị ghi đè, mẫu không dùng được, hoặc thành viên mới không thể định vị tài nguyên.

## 7. Validation record

| Ngày | Commit SHA | Kiểm tra | Kết quả | Evidence | Reviewer |
|---|---|---|---|---|---|
| Chưa ghi nhận | — | — | NOT TESTED | — | — |

