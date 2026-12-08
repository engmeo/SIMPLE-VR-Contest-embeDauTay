# T005 — Repository & Folder Convention

> Quy chuẩn tổ chức repository, đặt tên, lưu trữ tài nguyên và phối hợp Git cho THE INFINITE EARTH: THE NEXUS.

| Thuộc tính | Giá trị |
|---|---|
| Task ID | T005 |
| Owner | Nguyễn Anh Tuấn |
| Nhóm | Nền tảng toàn dự án |
| Trạng thái tài liệu | DONE — self-reviewed; repository convention scope closed |
| Repository áp dụng | `engmeo/SIMPLE-VR-Contest-embeDauTay` |
| Phạm vi | Tài liệu, mô hình GAMA, project Unity/XR, dữ liệu GIS/khoa học, asset 3D, tích hợp, QA và release |

## 1. Mục tiêu

T005 thiết lập một quy tắc thống nhất để thành viên:
- Tìm được đúng tài liệu, model, dataset, asset và kết quả kiểm thử.
- Biết đâu là file nguồn, file đã xử lý, file dẫn xuất, file minh họa và file build.
- Không ghi đè dữ liệu gốc hoặc nhầm lẫn các bản `final/final2/latest`.
- Truy lại lịch sử thay đổi bằng Git commit, tag và metadata.
- Mở project bằng đúng công cụ gốc mà không phá cấu trúc bắt buộc của Unity, GAMA hoặc GIS.

**Nguyên tắc quan trọng:** T005 chuẩn hóa repository hiện có, không tự ý tái cấu trúc hoặc di chuyển hàng loạt file đang được tham chiếu. Mọi thay đổi đường dẫn lớn phải có inventory, kiểm tra liên kết và kế hoạch migration riêng.

## 2. Phạm vi và ranh giới

### 2.1 Thành phần thuộc phạm vi

1. Tài liệu dự án, nhiệm vụ, kiến trúc và bàn giao.
2. Hồ sơ khoa học của AQUA, GAIA, TERRA, NOVA, ATMOS, INFERNO, OMEGA, ENERGIA.
3. Mô hình, experiment, parameter, output và test của GAMA.
4. Dữ liệu khoa học, GIS, raster/vector, bảng và metadata.
5. Project Unity, scene, script, package, cấu hình XR và build.
6. Asset 3D, texture, audio, video, animation, collider, LOD và license.
7. Schema, adapter, API contract và mapping tích hợp.
8. Test case, bug report, log, build và release evidence.

### 2.2 Không thuộc phạm vi

- Không thay T004 để thiết kế lại kiến trúc runtime.
- Không định nghĩa biến khoa học (T009), giao thức liên thế giới (T010) hay hồ sơ khoa học chi tiết (T006).
- Không bắt buộc cài tất cả phần mềm khoa học trong giai đoạn này.
- Không di chuyển hoặc đổi tên project Unity/GAMA đang hoạt động nếu chưa kiểm kê và đánh giá ảnh hưởng.
- Không coi file trong thư mục là đã được tích hợp/chạy/kiểm chứng chỉ vì nó đã được commit.

## 3. Cấu trúc repository chuẩn

### 3.1 Cấu trúc cấp cao hiện hành

Cấu trúc cấp cao sau được giữ làm chuẩn điều hướng hiện tại:

```text
/
├── README.md                         # Cổng vào repository
├── 00_TONG_QUAN_DU_AN/               # Tổng quan, phạm vi, roadmap, bản đồ
├── 01_CAC_GIAI_DOAN/                 # Tổ chức công việc theo giai đoạn
├── 02_TAI_LIEU_NHIEM_VU/             # Hồ sơ và deliverables T001...T128
├── 03_KIEN_TRUC_TOAN_CUC/            # Kiến trúc hệ thống, dữ liệu, tích hợp
├── 04_TAI_NGUYEN_CHUNG/              # Template, schema, standards, shared assets
├── 05_QUAN_LY_DU_AN/                 # Task register, tiến độ, version, handover
└── 06_TAI_LIEU_THAM_KHAO/            # Tài liệu và nguồn tham khảo
```

Không tạo thêm các thư mục root song song như `03_GAMA`, `04_DATA`, `06_UNITY` chỉ để gom mọi thứ vào một cây mới. Khi project thực thi xuất hiện, chúng được đặt trong khu vực kỹ thuật tương ứng theo quyết định kiến trúc và được liên kết từ README/architecture.

### 3.2 Quy ước bên trong thư mục nhiệm vụ

```text
02_TAI_LIEU_NHIEM_VU/
└── Txxx/
    ├── README.md             # Mục tiêu, phạm vi, trạng thái, đầu vào/đầu ra
    ├── deliverables/         # Sản phẩm chính thức của nhiệm vụ
    ├── evidence/             # Log, ảnh, kết quả test, bằng chứng nghiệm thu
    └── working/              # Tệp làm việc tạm; không dùng làm nguồn bàn giao
```

Chỉ tạo thư mục con khi có nội dung thực tế. Không tạo hàng loạt folder rỗng cho đủ mẫu. `README.md` ở mỗi task là trang điều hướng; nội dung deliverable phải có tên và liên kết rõ ràng.

### 3.3 Khu vực dùng chung

| Đường dẫn | Nội dung được phép lưu |
|---|---|
| `00_TONG_QUAN_DU_AN/` | Giới thiệu, mục tiêu, phạm vi, roadmap, system map |
| `01_CAC_GIAI_DOAN/` | Kế hoạch và kết quả theo giai đoạn |
| `02_TAI_LIEU_NHIEM_VU/Txxx/` | Hồ sơ và deliverables của đúng task |
| `03_KIEN_TRUC_TOAN_CUC/01_KIEN_TRUC_HE_THONG/` | Kiến trúc tổng thể, sơ đồ thành phần |
| `03_KIEN_TRUC_TOAN_CUC/02_KIEN_TRUC_DU_LIEU/` | Kiến trúc dữ liệu và luồng dữ liệu |
| `03_KIEN_TRUC_TOAN_CUC/03_KIEN_TRUC_TICH_HOP/` | Tích hợp hệ thống, adapter, API contract |
| `03_KIEN_TRUC_TOAN_CUC/04_KIEN_TRUC_LIEN_THE_GIOI/` | Quan hệ và trao đổi giữa 8 thế giới |
| `03_KIEN_TRUC_TOAN_CUC/05_SO_DO_KIEN_TRUC/` | Sơ đồ kiến trúc được duyệt |
| `04_TAI_NGUYEN_CHUNG/01_MAU_TAI_LIEU/` | Template dùng chung |
| `04_TAI_NGUYEN_CHUNG/02_SCHEMA_VA_DATA_FORMAT/` | Schema và format dùng chung |
| `04_TAI_NGUYEN_CHUNG/03_TIEU_CHUAN/` | Quy chuẩn kỹ thuật |
| `04_TAI_NGUYEN_CHUNG/04_ASSET_DUNG_CHUNG/` | Asset dùng chung có license và metadata |
| `05_QUAN_LY_DU_AN/` | Danh mục nhiệm vụ, tiến độ, version, handover |
| `06_TAI_LIEU_THAM_KHAO/` | Tài liệu tham khảo có nguồn và ngày truy cập |

### 3.4 Project theo công cụ

- **Unity:** giữ nguyên project root chuẩn của Unity: `Assets/`, `Packages/`, `ProjectSettings/`. Không đặt `Library/`, `Temp/`, `Obj/`, `Logs/` vào Git. Scene, prefab, script và asset nằm trong `Assets/` theo module/world; không tạo một cấu trúc Unity giả ở ngoài project.
- **GAMA:** lưu source model (`.gaml`), experiment, parameter/config và tài liệu chạy trong project GAMA. Output chạy sinh ra phải tách khỏi source; output tái lập cần ghi model commit, tham số, seed, phiên bản GAMA và thời điểm chạy.
- **GIS/scientific data:** tách dữ liệu gốc, dữ liệu chuẩn hóa/xử lý, dữ liệu dẫn xuất và dữ liệu minh họa. Không commit dataset lớn nếu chưa có quyết định lưu trữ; commit metadata, checksum và hướng dẫn truy xuất khi phù hợp.
- **XR/WebPlatform/integration:** mã nguồn và cấu hình phải thuộc project/module sở hữu; contract/schema dùng chung được lưu ở khu vực schema hoặc integration đã được thống nhất. Không nhân bản cùng một file contract ở nhiều nơi.
- **3D assets:** phân biệt file nguồn chỉnh sửa được, file export/runtime, texture, LOD/collider và license. Asset dùng riêng cho một world nằm trong module của world; asset tái sử dụng nằm ở khu vực shared assets.

Các project trên là các đơn vị độc lập theo công cụ; T005 chỉ định nghĩa cách định vị và quản lý, không khẳng định các kết nối runtime đã tồn tại.

## 3A. Đặc tả kỹ thuật chi tiết (bắt buộc đọc)

Cây thư mục đích, đường dẫn chính xác cho đủ tám thế giới, cấu trúc GAMA, cấu trúc Unity, GIS/scientific data, asset 3D, test và quy tắc project ngoài repository được quy định trong [T005_Repository_Structure_Specification.md](T005_Repository_Structure_Specification.md). Không dùng phần mô tả tổng quát bên dưới để tự suy ra một đường dẫn khác.

Ma trận ai quản lý loại file nào và vị trí canonical nằm tại [T005_Folder_Ownership_Matrix.md](T005_Folder_Ownership_Matrix.md).

**Quyết định cấu trúc:** bổ sung khu vực đích `07_NOI_DUNG_THUC_THI/` cho GAMA, Unity, GIS/dữ liệu, tài nguyên 3D, XR/tích hợp và kiểm thử. Khu vực này là chuẩn cho nội dung triển khai mới; không có nghĩa các project đã được tạo. Unity dùng một project chung theo kiến trúc hiện tại, không tạo tám Unity project. GAMA chia model/experiment/parameter theo world. Dataset có kho canonical riêng; model chỉ tham chiếu dataset ID.

## 4. Quy tắc tổ chức theo 8 thế giới

Mã world cố định: `AQUA`, `GAIA`, `TERRA`, `NOVA`, `ATMOS`, `INFERNO`, `OMEGA`, `ENERGIA`.

Dùng mã world làm prefix/nhãn module nhất quán. Không tự tạo biến thể như `WATER`, `EARTH` hoặc tên viết tắt khác. Tài liệu liên quan nhiều world đặt trong khu vực cross-world/architecture; không nhân bản thành tám bản.

Trong project thực thi, mỗi world có thể có các nhóm con như `science`, `model`, `data`, `assets`, `scenes`, `tests` tùy công cụ. Chỉ tạo nhóm con khi có thành phần tương ứng và phải giữ đúng convention của công cụ gốc.

## 5. Phân loại dữ liệu và quy tắc bất biến

| Nhãn | Ý nghĩa | Quy tắc |
|---|---|---|
| `RAW` | Dữ liệu gốc tải/thu nhận | Read-only; không sửa hoặc ghi đè |
| `PROCESSED` | Dữ liệu đã làm sạch/chuyển đổi | Ghi lại quy trình và phiên bản đầu vào |
| `DERIVED` | Dữ liệu/model output suy ra | Ghi phương pháp, tham số, model version |
| `ILLUSTRATIVE` | Dữ liệu minh họa/mock/synthetic | Gắn nhãn rõ; không trình bày như quan trắc |
| `EXTERNAL` | Tệp ở nguồn ngoài repository | Ghi URL/DOI, phiên bản, license, checksum nếu có |
| `BUILD` | Sản phẩm build có thể tái tạo | Không lưu trong source trừ khi là release artifact có chủ đích |

Dữ liệu RAW không được ghi đè. Mỗi lần xử lý tạo đầu ra mới hoặc phiên bản mới. Không trộn dữ liệu thực với giả định mà không có cột/metadata phân biệt.

Metadata tối thiểu cho dataset: `dataset_id`, title, world, source/URL/DOI, publisher/author, access date, publication/version date, license, spatial coverage, CRS/EPSG, temporal coverage, timestep, resolution/scale, units, nodata/missing policy, processing history, data class (RAW/PROCESSED/DERIVED/ILLUSTRATIVE), checksum khi khả thi.

Metadata tối thiểu cho asset 3D: `asset_id`, world/module, source/creator, source file, export format, scale/unit, origin/pivot, texture/material dependencies, polygon/LOD/collider notes, license/attribution, version và trạng thái.

## 6. Naming convention

Quy tắc chi tiết và ví dụ được quy định tại [T005_Naming_Version_Policy.md](T005_Naming_Version_Policy.md). Tóm tắt:
- Thư mục và file kỹ thuật dùng ASCII, chữ thường, `snake_case`; không dấu, không khoảng trắng.
- ID nhiệm vụ giữ nguyên `T001`...; mã world giữ nguyên uppercase.
- Ngày: `YYYY-MM-DD`; thời gian máy: ISO 8601 có timezone hoặc UTC.
- Không dùng `final`, `final2`, `latest`, `new` để biểu thị phiên bản.
- Tài liệu bàn giao dùng `Txxx_<Topic>_vMAJOR.MINOR.ext` hoặc convention cụ thể của deliverable đã chốt; Git commit vẫn là lịch sử chuẩn.

## 7. Version control và phối hợp

1. `main` là nhánh tích hợp ổn định; không dùng làm nơi thử nghiệm tùy tiện.
2. Công việc có phạm vi rõ tạo branch `task/T005-folder-convention`, `feature/<short-name>`, `fix/<short-name>` hoặc `docs/<short-name>`.
3. Commit nhỏ, một mục đích; message: `T005: <verb> <scope>` (ví dụ `T005: add repository naming policy`).
4. Trước khi merge: kiểm tra diff, đường dẫn, link nội bộ, file nhị phân và secret; cập nhật từ main theo hướng dẫn của repository.
5. Không force-push lên nhánh dùng chung; không ghi đè file của người khác khi chưa xác nhận.
6. Dùng Pull Request khi có nhiều thành viên/reviewer; mô tả mục tiêu, thay đổi, test và rủi ro.
7. Tag release theo `vMAJOR.MINOR.PATCH` khi có một mốc phát hành được xác nhận. Không tạo tag cho mỗi commit.
8. Không đưa token, API key, password, private key, dữ liệu cá nhân hoặc credential vào Git. Nếu lỡ commit secret, thu hồi secret trước; xóa khỏi lịch sử không thay thế việc thu hồi.
9. Không commit cache, file tạm, log cá nhân hoặc build tái tạo được nếu không có lý do phát hành.

## 8. Quản lý file lớn và tài nguyên ngoài

- Git phù hợp với source code, tài liệu, cấu hình và file nhị phân nhỏ/vừa có lịch sử thay đổi hợp lý.
- Git LFS chỉ dùng sau khi nhóm xác nhận loại file, giới hạn dung lượng, quota, chi phí và khả năng clone/download.
- Dataset lớn nên ở kho dữ liệu/object storage hoặc nguồn phân phối phù hợp; repository lưu metadata, manifest, checksum và hướng dẫn truy xuất.
- Không đưa file lớn lên Git chỉ để “giữ cho chắc”; cũng không chỉ lưu URL nếu URL không ổn định hoặc không có phiên bản.
- License phải được kiểm tra trước khi chia sẻ asset/dataset; không mặc định tài nguyên tải miễn phí là được phép phân phối lại.

## 9. Bàn giao và truy xuất

Mỗi deliverable phải có:
- Tên file và đường dẫn canonical.
- Task ID và owner.
- Trạng thái: `PROPOSED`, `IN_PROGRESS`, `IMPLEMENTED`, `VERIFIED`, `BLOCKED`, `DEPRECATED`.
- Phiên bản tài liệu hoặc commit SHA.
- Nguồn đầu vào và dependency quan trọng.
- Cách mở/chạy nếu là model hoặc project.
- Kết quả kiểm thử và bằng chứng nếu tuyên bố đã kiểm chứng.
- Giới hạn, known issues và người tiếp nhận khi bàn giao.

Không đặt nhiều bản “final” ở nhiều thư mục. Một deliverable có một đường dẫn canonical; bản xuất PDF/DOCX đi cùng tài liệu nguồn nhưng phải sinh từ đúng source đã ghi nhận.

## 10. Quy trình áp dụng

1. Kiểm kê repository và các project hiện có.
2. Gắn từng thành phần vào một vị trí canonical theo bảng ở mục 3.
3. Ghi nhận đường dẫn cũ, link tham chiếu và owner trước khi di chuyển/đổi tên.
4. Áp dụng naming convention cho file mới trước; file cũ chỉ đổi tên khi có lợi ích rõ và có kiểm tra link.
5. Bổ sung `.gitignore` phù hợp với công cụ thực sự dùng.
6. Thử clone sạch, mở project, truy cập deliverable, kiểm tra link và chạy các test tối thiểu.
7. Ghi kết quả vào [T005_Acceptance_Checklist.md](T005_Acceptance_Checklist.md). Chỉ đánh dấu PASS khi có evidence.

## 11. Trạng thái và giới hạn hiện tại

Tài liệu này định nghĩa convention mục tiêu dựa trên cấu trúc repository đã kiểm tra. Nó **không tự chứng minh** mọi project Unity/GAMA, dataset, asset hoặc workflow đã được đặt đúng vị trí hay kiểm thử. Những hạng mục chưa có bằng chứng phải giữ trạng thái `NOT TESTED` hoặc `BLOCKED`, không đánh dấu hoàn tất.

## 12. Liên kết
- [Repository Structure Specification](T005_Repository_Structure_Specification.md)
- [Folder Ownership Matrix](T005_Folder_Ownership_Matrix.md)
- [Naming & Version Policy](T005_Naming_Version_Policy.md)
- [Acceptance Checklist](T005_Acceptance_Checklist.md)
- [Repository Structure Map](T005_Repository_Map.drawio)
- [Repository root README](../../README.md)
- [Task register](../../05_QUAN_LY_DU_AN/danh-muc-nhiem-vu.md)


## 13. Bộ mẫu sử dụng ngay

Các mẫu sao chép được đặt tại `templates/`:
- [README_TASK.md](templates/README_TASK.md): trang điều hướng task.
- [README_WORLD.md](templates/README_WORLD.md): hồ sơ điều hướng một thế giới.
- [README_PROJECT.md](templates/README_PROJECT.md): đăng ký project GAMA/Unity/GIS/XR/Web.
- [README_GAMA_MODEL.md](templates/README_GAMA_MODEL.md): hồ sơ model GAMA.
- [README_DATASET.md](templates/README_DATASET.md): metadata và provenance dataset.
- [README_ASSET.md](templates/README_ASSET.md): hồ sơ asset 3D.
- [README_TEST.md](templates/README_TEST.md): test record.
- [project_registry.example.yml](templates/project_registry.example.yml): mẫu đăng ký project thực tế hoặc project ở repository khác.
- [external_resources.example.yml](templates/external_resources.example.yml): mẫu đăng ký dataset/asset/tài liệu ở kho ngoài.
- [TEST_NEW_MEMBER_HANDOVER.md](templates/TEST_NEW_MEMBER_HANDOVER.md): kịch bản để thành viên mới tự kiểm tra khả năng tiếp nhận repository.

Không sửa trực tiếp template gốc khi tạo một hồ sơ cụ thể; sao chép template vào thư mục đích rồi điền nội dung.

## 14. Quy tắc lưu trữ và bảo toàn

- `.gitignore` chỉ loại trừ cache/build rõ ràng theo công cụ và đường dẫn; không ignore toàn cục mọi file `.log`, `.tmp`, `.bak` vì có thể là dữ liệu nguồn hoặc bằng chứng cần lưu.
- `.gitattributes` chuẩn hóa line ending cho text và khai báo định dạng nhị phân. Chỉ bật Git LFS sau khi nhóm phê duyệt quota, chi phí, giới hạn file, quyền truy cập và đã thử clone/fetch trên máy thành viên.
- Git LFS pointer không phải binary; nghiệm thu phải tải được LFS object thật.
- Dữ liệu khoa học lớn/nhạy cảm/không có quyền phân phối lưu ở kho được duyệt; repository giữ metadata, checksum, manifest và hướng dẫn truy xuất.
- RAW là bất biến; xử lý tạo bản mới. Không đưa credential vào URL hoặc README.


## 10. Asset Bible và asset production registry

Danh mục asset tổng hợp được quản lý tại `05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/`; source 3D, export, texture, animation và bản Unity runtime không đặt trong thư mục registry. Mỗi asset dùng Asset ID ổn định theo workbook (ví dụ `AST-0001`) để liên kết registry với file thực tế.

Workbook được rà soát có 978 Asset ID; 26 Canon, 952 Đề xuất mở rộng; trạng thái hiện tại của các dòng đều là Chưa bắt đầu. Xem [Asset Bible registry](../../../../05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/README.md). Workbook là production plan/inventory, không phải xác nhận asset đã được dựng.
