# T005 — Bộ hồ sơ bàn giao quy chuẩn repository


---

# T005_Repository_Convention.md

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

Cây thư mục đích, đường dẫn chính xác cho đủ tám thế giới, cấu trúc GAMA, cấu trúc Unity, GIS/scientific data, asset 3D, test và quy tắc project ngoài repository được quy định trong [T005_Repository_Structure_Specification.md](../T005_Repository_Structure_Specification.md). Không dùng phần mô tả tổng quát bên dưới để tự suy ra một đường dẫn khác.

Ma trận ai quản lý loại file nào và vị trí canonical nằm tại [T005_Folder_Ownership_Matrix.md](../T005_Folder_Ownership_Matrix.md).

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

Quy tắc chi tiết và ví dụ được quy định tại [T005_Naming_Version_Policy.md](../T005_Naming_Version_Policy.md). Tóm tắt:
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
7. Ghi kết quả vào [T005_Acceptance_Checklist.md](../T005_Acceptance_Checklist.md). Chỉ đánh dấu PASS khi có evidence.

## 11. Trạng thái và giới hạn hiện tại

Tài liệu này định nghĩa convention mục tiêu dựa trên cấu trúc repository đã kiểm tra. Nó **không tự chứng minh** mọi project Unity/GAMA, dataset, asset hoặc workflow đã được đặt đúng vị trí hay kiểm thử. Những hạng mục chưa có bằng chứng phải giữ trạng thái `NOT TESTED` hoặc `BLOCKED`, không đánh dấu hoàn tất.

## 12. Liên kết
- [Repository Structure Specification](../T005_Repository_Structure_Specification.md)
- [Folder Ownership Matrix](../T005_Folder_Ownership_Matrix.md)
- [Naming & Version Policy](../T005_Naming_Version_Policy.md)
- [Acceptance Checklist](../T005_Acceptance_Checklist.md)
- [Repository Structure Map](../T005_Repository_Map.drawio)
- [Repository root README](../../../README.md)
- [Task register](../../../05_QUAN_LY_DU_AN/danh-muc-nhiem-vu.md)


## 13. Bộ mẫu sử dụng ngay

Các mẫu sao chép được đặt tại `templates/`:
- [README_TASK.md](../templates/README_TASK.md): trang điều hướng task.
- [README_WORLD.md](../templates/README_WORLD.md): hồ sơ điều hướng một thế giới.
- [README_PROJECT.md](../templates/README_PROJECT.md): đăng ký project GAMA/Unity/GIS/XR/Web.
- [README_GAMA_MODEL.md](../templates/README_GAMA_MODEL.md): hồ sơ model GAMA.
- [README_DATASET.md](../templates/README_DATASET.md): metadata và provenance dataset.
- [README_ASSET.md](../templates/README_ASSET.md): hồ sơ asset 3D.
- [README_TEST.md](../templates/README_TEST.md): test record.
- [project_registry.example.yml](../templates/project_registry.example.yml): mẫu đăng ký project thực tế hoặc project ở repository khác.
- [external_resources.example.yml](../templates/external_resources.example.yml): mẫu đăng ký dataset/asset/tài liệu ở kho ngoài.
- [TEST_NEW_MEMBER_HANDOVER.md](../templates/TEST_NEW_MEMBER_HANDOVER.md): kịch bản để thành viên mới tự kiểm tra khả năng tiếp nhận repository.

Không sửa trực tiếp template gốc khi tạo một hồ sơ cụ thể; sao chép template vào thư mục đích rồi điền nội dung.

## 14. Quy tắc lưu trữ và bảo toàn

- `.gitignore` chỉ loại trừ cache/build rõ ràng theo công cụ và đường dẫn; không ignore toàn cục mọi file `.log`, `.tmp`, `.bak` vì có thể là dữ liệu nguồn hoặc bằng chứng cần lưu.
- `.gitattributes` chuẩn hóa line ending cho text và khai báo định dạng nhị phân. Chỉ bật Git LFS sau khi nhóm phê duyệt quota, chi phí, giới hạn file, quyền truy cập và đã thử clone/fetch trên máy thành viên.
- Git LFS pointer không phải binary; nghiệm thu phải tải được LFS object thật.
- Dữ liệu khoa học lớn/nhạy cảm/không có quyền phân phối lưu ở kho được duyệt; repository giữ metadata, checksum, manifest và hướng dẫn truy xuất.
- RAW là bất biến; xử lý tạo bản mới. Không đưa credential vào URL hoặc README.


## 10. Asset Bible và asset production registry

Danh mục asset tổng hợp được quản lý tại `05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/`; source 3D, export, texture, animation và bản Unity runtime không đặt trong thư mục registry. Mỗi asset dùng Asset ID ổn định theo workbook (ví dụ `AST-0001`) để liên kết registry với file thực tế.

Workbook được rà soát có 978 Asset ID; 26 Canon, 952 Đề xuất mở rộng; trạng thái hiện tại của các dòng đều là Chưa bắt đầu. Xem [Asset Bible registry](../../../05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/README.md). Workbook là production plan/inventory, không phải xác nhận asset đã được dựng.


---

# T005_Repository_Structure_Specification.md

# T005 — Đặc tả cấu trúc repository

> **Mục đích:** chỉ rõ mỗi loại tài nguyên phải nằm ở đâu, để người mới có thể định vị bằng đường dẫn mà không phải đoán.
>
> **Trạng thái:** cấu trúc chuẩn đề xuất cho nội dung triển khai mới. Đây không phải xác nhận rằng các project GAMA/Unity hay dữ liệu đã tồn tại.

## 1. Quyết định tổ chức

Repository được chia thành ba lớp:
1. **Quản trị và tài liệu:** các thư mục cấp 00–06 hiện có.
2. **Nội dung thực thi:** thư mục cấp 07 mới, dành cho project GAMA, Unity, dữ liệu và tài nguyên vận hành.
3. **Mẫu và tài nguyên dùng chung:** ở 04; không nhân bản vào từng thế giới nếu có thể tham chiếu.

Tên thư mục dùng tiếng Việt không dấu, có số thứ tự để dễ đọc; tên mã kỹ thuật, định dạng và thuật ngữ chuyên ngành giữ nguyên khi cần. World ID luôn viết hoa.

## 2. Cây thư mục chuẩn đích

Ký hiệu:
- **[HIỆN CÓ]**: đã được xác nhận là khu vực cấp cao trong repository.
- **[BỔ SUNG]**: quy ước đích T005; chỉ tạo thư mục khi bắt đầu có nội dung.
- **[GIỮ NGUYÊN]**: cấu trúc bắt buộc do công cụ tạo/quản lý.

```text
/
├── README.md
├── 00_TONG_QUAN_DU_AN/
├── 01_CAC_GIAI_DOAN/
├── 02_TAI_LIEU_NHIEM_VU/
│   └── Txxx/
│       ├── README.md
│       ├── deliverables/
│       ├── evidence/
│       └── working/
├── 03_KIEN_TRUC_TOAN_CUC/
│   ├── 01_KIEN_TRUC_HE_THONG/
│   ├── 02_KIEN_TRUC_DU_LIEU/
│   ├── 03_KIEN_TRUC_TICH_HOP/
│   ├── 04_KIEN_TRUC_LIEN_THE_GIOI/
│   └── 05_SO_DO_KIEN_TRUC/
├── 04_TAI_NGUYEN_CHUNG/
│   ├── 01_MAU_TAI_LIEU/
│   ├── 02_SCHEMA_VA_DATA_FORMAT/
│   ├── 03_TIEU_CHUAN/
│   ├── 04_ASSET_DUNG_CHUNG/
│   └── 05_CONG_CU_VA_SCRIPT_DUNG_CHUNG/
├── 05_QUAN_LY_DU_AN/
│   └── 02_DANH_MUC_ASSET/
│       ├── README.md
│       └── THE_INFINITE_EARTH_ASSET_BIBLE_REDESIGNED.xlsx  [SOURCE WORKBOOK]
├── 06_TAI_LIEU_THAM_KHAO/
└── 07_NOI_DUNG_THUC_THI/                         [BỔ SUNG]
    ├── README.md
    ├── 01_GAMA/
    │   ├── README.md
    │   ├── models/
    │   │   ├── shared/
    │   │   └── worlds/
    │   │       ├── AQUA/
    │   │       ├── GAIA/
    │   │       ├── TERRA/
    │   │       ├── NOVA/
    │   │       ├── ATMOS/
    │   │       ├── INFERNO/
    │   │       ├── OMEGA/
    │   │       └── ENERGIA/
    │   ├── experiments/
    │   │   ├── shared/
    │   │   └── worlds/{WORLD_ID}/
    │   ├── parameters/
    │   │   ├── shared/
    │   │   └── worlds/{WORLD_ID}/
    │   ├── scenarios/
    │   │   ├── shared/
    │   │   └── worlds/{WORLD_ID}/
    │   ├── tests/
    │   │   ├── shared/
    │   │   └── worlds/{WORLD_ID}/
    │   └── outputs/                              # sinh tự động; mặc định không commit
    ├── 02_UNITY/
    │   ├── README.md
    │   ├── Assets/                               [GIỮ NGUYÊN]
    │   │   ├── _Project/
    │   │   ├── 01_Worlds/
    │   │   │   ├── AQUA/
    │   │   │   │   ├── Scenes/
    │   │   │   │   ├── Prefabs/
    │   │   │   │   ├── Scripts/
    │   │   │   │   ├── Materials/
    │   │   │   │   ├── Models/
    │   │   │   │   ├── Textures/
    │   │   │   │   ├── Audio/
    │   │   │   │   ├── VFX/
    │   │   │   │   └── UI/
    │   │   │   ├── GAIA/  (cùng cấu trúc con)
    │   │   │   ├── TERRA/ (cùng cấu trúc con)
    │   │   │   ├── NOVA/ (cùng cấu trúc con)
    │   │   │   ├── ATMOS/ (cùng cấu trúc con)
    │   │   │   ├── INFERNO/ (cùng cấu trúc con)
    │   │   │   ├── OMEGA/ (cùng cấu trúc con)
    │   │   │   └── ENERGIA/ (cùng cấu trúc con)
    │   │   ├── 02_Shared/
    │   │   │   ├── Scripts/
    │   │   │   ├── Prefabs/
    │   │   │   ├── Materials/
    │   │   │   ├── Models/
    │   │   │   ├── UI/
    │   │   │   └── Audio/
    │   │   ├── 03_XR/
    │   │   └── 04_Integrations/
    │   ├── Packages/                              [GIỮ NGUYÊN]
    │   └── ProjectSettings/                       [GIỮ NGUYÊN]
    ├── 03_DU_LIEU_KHOA_HOC_GIS/
    │   ├── README.md
    │   ├── 01_RAW/{WORLD_ID}/{theme}/{dataset_id}/
    │   ├── 02_PROCESSED/{WORLD_ID}/{theme}/{dataset_id}/
    │   ├── 03_DERIVED/{WORLD_ID}/{theme}/{dataset_id}/
    │   ├── 04_ILLUSTRATIVE/{WORLD_ID}/{theme}/{dataset_id}/
    │   ├── 05_EXTERNAL/{WORLD_ID}/{theme}/{dataset_id}/
    │   ├── 06_METADATA/{WORLD_ID}/{dataset_id}/
    │   └── 07_MANIFESTS/
    ├── 04_TAI_NGUYEN_3D/
    │   ├── README.md
    │   ├── 01_SOURCE/{WORLD_ID}/{category}/{asset_id}/
    │   ├── 02_EXPORT/{WORLD_ID}/{category}/{asset_id}/
    │   ├── 03_TEXTURES/{WORLD_ID}/{asset_id}/
    │   ├── 04_AUDIO_VIDEO/{WORLD_ID}/{asset_id}/
    │   ├── 05_SHARED/{category}/{asset_id}/
    │   └── 06_LICENSES/
    ├── 05_XR_WEB_TICH_HOP/
    │   ├── README.md
    │   ├── 01_XR_CONFIG/
    │   ├── 02_WEB_PLATFORM/
    │   ├── 03_API_CONTRACTS/
    │   ├── 04_ADAPTERS/
    │   └── 05_DEPLOYMENT_CONFIG/
    ├── 06_KIEM_THU_DANH_GIA/
    │   ├── README.md
    │   ├── 01_TEST_PLANS/
    │   ├── 02_TEST_CASES/{WORLD_ID}/
    │   ├── 03_TEST_DATA/
    │   ├── 04_TEST_RESULTS/{WORLD_ID}/{YYYY-MM-DD}/
    │   ├── 05_BUG_REPORTS/
    │   └── 06_RELEASE_EVIDENCE/
    └── 07_DANH_MUC_DU_AN/
        ├── project_registry.yml
        └── external_resources.yml
```

Trong tài liệu trên, `{WORLD_ID}` là một trong tám mã cố định; `{theme}`, `{category}`, `{dataset_id}`, `{asset_id}` là tên cụ thể theo quy tắc đặt tên. Đây là ký hiệu mẫu, không phải tên thư mục literal.

## 3. Đường dẫn chuẩn theo từng thế giới

| Thế giới | Hồ sơ khoa học | GAMA model | GAMA experiment | Dữ liệu | Unity scene | Asset 3D | Test |
|---|---|---|---|---|---|---|---|
| AQUA | `02_TAI_LIEU_NHIEM_VU/T006/worlds/AQUA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/AQUA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/experiments/worlds/AQUA/` | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/01_RAW/AQUA/` (các lớp khác cùng nhánh) | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/AQUA/Scenes/` | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/AQUA/` | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/02_TEST_CASES/AQUA/` |
| GAIA | `02_TAI_LIEU_NHIEM_VU/T006/worlds/GAIA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/GAIA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/experiments/worlds/GAIA/` | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/01_RAW/GAIA/` | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/GAIA/Scenes/` | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/GAIA/` | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/02_TEST_CASES/GAIA/` |
| TERRA | `02_TAI_LIEU_NHIEM_VU/T006/worlds/TERRA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/TERRA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/experiments/worlds/TERRA/` | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/01_RAW/TERRA/` | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/TERRA/Scenes/` | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/TERRA/` | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/02_TEST_CASES/TERRA/` |
| NOVA | `02_TAI_LIEU_NHIEM_VU/T006/worlds/NOVA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/NOVA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/experiments/worlds/NOVA/` | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/01_RAW/NOVA/` | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/NOVA/Scenes/` | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/NOVA/` | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/02_TEST_CASES/NOVA/` |
| ATMOS | `02_TAI_LIEU_NHIEM_VU/T006/worlds/ATMOS/` | `07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/ATMOS/` | `07_NOI_DUNG_THUC_THI/01_GAMA/experiments/worlds/ATMOS/` | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/01_RAW/ATMOS/` | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/ATMOS/Scenes/` | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/ATMOS/` | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/02_TEST_CASES/ATMOS/` |
| INFERNO | `02_TAI_LIEU_NHIEM_VU/T006/worlds/INFERNO/` | `07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/INFERNO/` | `07_NOI_DUNG_THUC_THI/01_GAMA/experiments/worlds/INFERNO/` | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/01_RAW/INFERNO/` | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/INFERNO/Scenes/` | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/INFERNO/` | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/02_TEST_CASES/INFERNO/` |
| OMEGA | `02_TAI_LIEU_NHIEM_VU/T006/worlds/OMEGA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/OMEGA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/experiments/worlds/OMEGA/` | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/01_RAW/OMEGA/` | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/OMEGA/Scenes/` | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/OMEGA/` | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/02_TEST_CASES/OMEGA/` |
| ENERGIA | `02_TAI_LIEU_NHIEM_VU/T006/worlds/ENERGIA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/ENERGIA/` | `07_NOI_DUNG_THUC_THI/01_GAMA/experiments/worlds/ENERGIA/` | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/01_RAW/ENERGIA/` | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/ENERGIA/Scenes/` | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/ENERGIA/` | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/02_TEST_CASES/ENERGIA/` |

Hồ sơ khoa học T006 được phân theo world. T006 là nơi lưu hồ sơ khoa học, không phải nơi lưu model chạy hoặc dataset gốc.

## 4. Cấu trúc chi tiết GAMA

Một model độc lập nên có thư mục riêng:

```text
01_GAMA/models/worlds/AQUA/aqua_river_basin/
├── README.md
├── model/
│   ├── aqua_river_basin.gaml
│   └── includes/
├── parameters/
│   ├── baseline.yml
│   └── sensitivity/
├── experiments/
│   ├── exp_baseline.gaml
│   └── exp_sensitivity.gaml
├── data/
│   └── README.md                 # chỉ manifest/tham chiếu; không chép RAW vào đây
├── tests/
├── outputs/                     # sinh tự động, ignore mặc định
└── docs/
```

Quy tắc:
- File `.gaml` nguồn và include nằm trong `model/`; không trộn với output.
- Experiment có tên và mục tiêu rõ; tham số có cấu hình riêng, không hard-code nhiều bộ vào model.
- Dữ liệu đầu vào phải tham chiếu `dataset_id` và manifest ở kho dữ liệu chuẩn.
- Mỗi lần chạy ghi `run_id`, commit model, phiên bản GAMA, experiment, tham số, random seed, dataset IDs và thời điểm.
- Output chỉ commit nếu là kết quả được chọn làm evidence/release; còn lại giữ ngoài Git hoặc trong kho lưu trữ đã duyệt.
- Không khẳng định một định dạng tham số cụ thể là định dạng native của GAMA: YAML/CSV/JSON là convention của dự án, model phải đọc qua cơ chế phù hợp.

## 5. Cấu trúc chi tiết Unity

Chỉ có **một Unity project dùng chung** trừ khi kiến trúc được duyệt khác. Không tạo tám project Unity chỉ vì có tám thế giới.

Trong `Assets/01_Worlds/{WORLD_ID}/`:
- `Scenes/`: scene của world; mỗi scene có `.meta`.
- `Prefabs/`: prefab lắp ghép.
- `Scripts/`: logic riêng của world, chia tiếp theo chức năng khi cần.
- `Materials/`, `Models/`, `Textures/`: tài nguyên hình ảnh.
- `Audio/`, `VFX/`, `UI/`: tài nguyên âm thanh, hiệu ứng, giao diện.

Dùng `Assets/02_Shared/` cho thành phần thực sự được ít nhất hai world dùng chung. Không copy prefab/script dùng chung sang từng world. `Assets/03_XR/` dành cho cấu hình/logic XR dùng chung; `Assets/04_Integrations/` dành cho bridge/API/adapters. Giữ nguyên `Packages/` và `ProjectSettings/`; commit toàn bộ `.meta`. Không commit `Library/`, `Temp/`, `Obj/`, `Logs/`, `UserSettings/`.

## 6. GIS và dữ liệu khoa học

Mỗi dataset có một ID ổn định và một thư mục riêng:
`03_DU_LIEU_KHOA_HOC_GIS/02_PROCESSED/AQUA/hydrology/aqua_discharge_mekong_2020_2025_v1/`.

Ví dụ thư mục:
```text
aqua_discharge_mekong_2020_2025_v1/
├── data/
│   └── discharge_2020_2025.csv
├── metadata/
│   ├── dataset.yml
│   └── provenance.md
├── processing/
│   └── processing_steps.md
├── checksums/
│   └── SHA256SUMS.txt
└── README.md
```

- RAW giữ nguyên byte gốc; tạo checksum khi tải/nhận.
- PROCESSED ghi script/phiên bản/tham số và dataset nguồn.
- DERIVED là kết quả mô hình hoặc phân tích; ghi model/experiment/run ID.
- ILLUSTRATIVE chứa mock/synthetic/demo, phải gắn nhãn rõ trong tên và metadata.
- EXTERNAL là tài nguyên không lưu binary tại repo; phải có URL/DOI, version, license, ngày truy cập, checksum nếu truy cập được.
- Không reproject/resample/đổi đơn vị mà không ghi quy trình. Với dữ liệu không gian ghi CRS/EPSG; với dữ liệu thời gian ghi timezone, timestep và khoảng thời gian; mọi đại lượng ghi đơn vị.
- Không đưa dữ liệu nhạy cảm, bị giới hạn hoặc không rõ license vào repository.

## 7. Tài nguyên 3D

```text
04_TAI_NGUYEN_3D/01_SOURCE/TERRA/terrain/terra_terrain_tile_001/
├── README.md
├── source/       # file gốc có thể chỉnh sửa: blend, fbx source, CAD...
├── textures/     # texture nguồn và file phụ thuộc
├── references/   # ảnh/tham chiếu được phép sử dụng
└── license/
```

Bản xuất chạy nằm ở `02_EXPORT`, không ghi đè source. Metadata asset ghi đơn vị đo, tỷ lệ, trục up/forward, pivot, định dạng, texture dependencies, LOD/collider, polygon budget (nếu có), công cụ/phiên bản xuất, tác giả/nguồn và license. Asset dùng chung chuyển sang `05_SHARED` khi được xác nhận tái sử dụng; không giữ hai bản canonical.

## 8. Kiểm thử và kết quả

- Test plan cấp dự án: `06_KIEM_THU_DANH_GIA/01_TEST_PLANS/`.
- Test case theo world: `02_TEST_CASES/{WORLD_ID}/`.
- Test data riêng: `03_TEST_DATA/`; dữ liệu khoa học gốc vẫn ở kho dataset, test chỉ tham chiếu ID.
- Kết quả theo ngày chạy: `04_TEST_RESULTS/{WORLD_ID}/YYYY-MM-DD/{run_id}/`.
- Bug: `05_BUG_REPORTS/`; release evidence: `06_RELEASE_EVIDENCE/`.
- Kết quả phải ghi môi trường, phiên bản, commit, bước tái hiện, expected/actual, pass/fail và đường dẫn log/screenshot. Không dùng ảnh chụp không có ngữ cảnh làm bằng chứng duy nhất.

## 9. Project ở repository khác hoặc kho ngoài

Nếu Unity/GAMA hoặc dữ liệu nằm ở repository/kho khác, không copy toàn bộ chỉ để tạo cảm giác đồng bộ. Đăng ký trong `07_DANH_MUC_DU_AN/project_registry.yml` hoặc `external_resources.yml`: tên, loại, world, URL, nhánh/tag/commit hoặc version, owner, quyền truy cập, vị trí tài liệu, cách lấy, license và trạng thái xác minh. URL không ổn định phải có hướng dẫn mirror/archival được duyệt.

## 10. Integration Gateway

Gateway runtime có canonical path tại `07_NOI_DUNG_THUC_THI/05_XR_WEB_TICH_HOP/06_INTEGRATION_GATEWAY/`. Không đặt Gateway trong thư mục GAMA hoặc Unity. Các contract/schema dùng chung được quản lý tại `03_API_CONTRACTS/`; adapter/runtime implementation nằm trong `06_INTEGRATION_GATEWAY/app/`. Cấu trúc này là đích chuẩn, chỉ tạo khi bắt đầu triển khai.

## 12. Quy tắc tạo thư mục

Không tạo hàng loạt thư mục rỗng. Tạo thư mục khi có file đầu tiên; thêm `README.md` nếu thư mục cần giải thích hoặc có quy tắc riêng. Không đặt placeholder giả làm bằng chứng có project. Cây trên là chuẩn đích; trạng thái từng khu vực phải được ghi trong project registry.


## 8. Asset Bible — danh mục sản xuất tài nguyên

Asset Bible là **project-wide asset registry**, không phải thư mục chứa tất cả model/texture đã dựng. Workbook nguồn có canonical location:

`05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/THE_INFINITE_EARTH_ASSET_BIBLE_REDESIGNED.xlsx`

Các sheet: `00_HUONG_DAN` (quy tắc); `01_ASSET_MASTER` (master register); `02_ENVIRONMENT`; `03_CHARACTERS`; `04_CREATURES_FLORA`; `05_ANIMATION`; `06_WORLD_STATES`; `07_TECH_DELIVERY`; `08_PRODUCTION_PLAN`; `09_WORLD_INDEX`.

### 8.1 Quy mô và trạng thái workbook được rà soát

| Thành phần | Số dòng dữ liệu |
|---|---:|
| Asset Master | 978 |
| Environment | 104 |
| Characters | 76 |
| Creatures & Flora | 130 |
| Animation | 79 |
| World States | 90 |
| Technical Delivery | 14 |
| Production Plan | 7 |
| World Index | 9 |

Asset Master có 978 Asset ID duy nhất: 26 mục Canon, 952 mục Đề xuất mở rộng; 88 P0, 800 P1, 90 P2. Trạng thái 978 mục hiện là `Chưa bắt đầu`; các trường người phụ trách, deadline và link bàn giao chưa được điền. Đây là quy mô danh mục, không phải số asset đã hoàn thành.

World scope gồm tám world chính, THE NEXUS và DÙNG CHUNG. THE NEXUS/DÙNG CHUNG là scope tài nguyên, không phải world ID thứ chín/thứ mười.

### 8.2 Từ Asset ID đến file thực tế

- Asset ID ổn định, ví dụ `AST-0001`; không đổi ID khi đổi tên hiển thị.
- 3D source: `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/{WORLD_ID}/{category}/{asset_id}/`.
- Runtime export: `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/02_EXPORT/{WORLD_ID}/{category}/{asset_id}/`.
- Texture: `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/03_TEXTURES/{WORLD_ID}/{asset_id}/`.
- Audio/video: `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/04_AUDIO_VIDEO/{WORLD_ID}/{asset_id}/`.
- Shared assets: `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/05_SHARED/{category}/{asset_id}/`.
- Animation: `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/06_ANIMATION/{WORLD_ID}/{asset_id}/`.
- Unity runtime asset: `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/{WORLD_ID}/` hoặc `Assets/02_Shared/`.

Một Asset ID có thể có nhiều file con (source, export, texture, rig, animation, LOD, collider, preview, license). Các file phải tham chiếu cùng Asset ID trong README/metadata để truy vết về workbook.

### 8.3 Lưu trữ và kiểm soát phiên bản

Workbook XLSX khoảng 153 KB trong lần rà soát này, được quản lý như binary thông thường bằng Git; không cần Git LFS chỉ vì định dạng XLSX. `.gitattributes` đã phân loại `*.xlsx binary`. Chỉ cân nhắc LFS/external storage khi dung lượng thực tế, lịch sử version hoặc quota yêu cầu.

**Tình trạng file nguồn:** workbook được cung cấp làm đầu vào cho lượt rà soát; nội dung/schema đã được kiểm tra. Bản XLSX nhị phân chưa được thêm vào branch GitHub trong commit tài liệu này. Khi đưa workbook vào repository, đặt đúng canonical path nêu trên; không tạo bản sao ở thư mục 3D.


---

# T005_Folder_Ownership_Matrix.md

# T005 — Ma trận vị trí và quyền sở hữu thư mục

## Cách đọc
- **Canonical path** là nơi lưu bản chuẩn duy nhất.
- **Owner** là vai trò chịu trách nhiệm nội dung; người tạo file không mặc nhiên là người duyệt.
- **Nguồn / sinh tự động** phân biệt file cần bảo toàn với file có thể tái tạo.
- Đường dẫn có `{WORLD_ID}` là mẫu thay bằng AQUA, GAIA, TERRA, NOVA, ATMOS, INFERNO, OMEGA hoặc ENERGIA.

| Loại nội dung | Vị trí chuẩn | Owner chịu trách nhiệm | Nguồn hay sinh tự động | Quy tắc |
|---|---|---|---|---|
| Hồ sơ khoa học theo thế giới | `02_TAI_LIEU_NHIEM_VU/T006/worlds/{WORLD_ID}/` | World Lead / Scientific Reviewer | Nguồn | Ghi nguồn, giả định, giới hạn |
| GAMA model | `07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/{WORLD_ID}/{model_id}/` | GAMA/Simulation Lead | Nguồn | .gaml, include, README |
| GAMA experiment | `07_NOI_DUNG_THUC_THI/01_GAMA/experiments/worlds/{WORLD_ID}/` | Simulation Lead | Nguồn | Tách khỏi output |
| Bộ tham số | `07_NOI_DUNG_THUC_THI/01_GAMA/parameters/worlds/{WORLD_ID}/` | Model Owner | Nguồn | Có đơn vị, miền giá trị, nguồn |
| GAMA output | `07_NOI_DUNG_THUC_THI/01_GAMA/outputs/{WORLD_ID}/{run_id}/` | Người chạy / Model Owner | Sinh tự động | Không commit mặc định |
| Dataset RAW | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/01_RAW/{WORLD_ID}/{theme}/{dataset_id}/` | Data Steward | Nguồn bất biến | Không sửa/ghi đè |
| Dataset PROCESSED | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/02_PROCESSED/{WORLD_ID}/{theme}/{dataset_id}/` | Data Engineer / Analyst | Sinh từ pipeline | Có provenance |
| Dataset DERIVED | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/03_DERIVED/{WORLD_ID}/{theme}/{dataset_id}/` | Analyst / Model Owner | Sinh từ phân tích | Có công thức/phương pháp |
| Dataset minh họa | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/04_ILLUSTRATIVE/{WORLD_ID}/{theme}/{dataset_id}/` | World Lead | Nguồn demo | Gắn nhãn synthetic/mock |
| Metadata/checksum | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/06_METADATA/{WORLD_ID}/{dataset_id}/` | Data Steward | Nguồn quản lý | Có license, CRS, units |
| Unity scene | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/{WORLD_ID}/Scenes/` | Unity Lead / World Developer | Nguồn | Giữ .meta |
| Unity script | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/{WORLD_ID}/Scripts/` | Unity Lead | Nguồn | Shared code đưa sang 02_Shared/Scripts |
| Unity models | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/{WORLD_ID}/Models/` | Unity/Content Lead | Nguồn | Giữ .meta và dependencies |
| Unity materials | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/{WORLD_ID}/Materials/` | Unity/Content Lead | Nguồn | Giữ .meta và dependencies |
| Unity textures | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/{WORLD_ID}/Textures/` | Unity/Content Lead | Nguồn | Giữ .meta và dependencies |
| Unity prefab | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/{WORLD_ID}/Prefabs/` | Unity Lead | Nguồn | Prefab dùng chung đưa sang 02_Shared/Prefabs |
| XR dùng chung | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/03_XR/` | XR Lead | Nguồn | Không nhân bản theo world |
| API/adapter contract | `07_NOI_DUNG_THUC_THI/05_XR_WEB_TICH_HOP/03_API_CONTRACTS/` và `07_NOI_DUNG_THUC_THI/05_XR_WEB_TICH_HOP/04_ADAPTERS/` | Integration Lead | Nguồn | Một contract canonical, versioned schema |
| Integration Gateway source | `07_NOI_DUNG_THUC_THI/05_XR_WEB_TICH_HOP/06_INTEGRATION_GATEWAY/` | Integration Lead | Nguồn | REST/WebSocket, session, GAMA transport, world adapters, spatial transform, journal, tests; không đặt trong Unity/GAMA project |
| Asset 3D nguồn | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/{WORLD_ID}/{category}/{asset_id}/` | 3D/Content Lead | Nguồn | Có license và metadata |
| Asset 3D export | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/02_EXPORT/{WORLD_ID}/{category}/{asset_id}/` | 3D/Content Lead | Sinh từ source | Không ghi đè source |
| Animation source/clip | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/06_ANIMATION/{WORLD_ID}/{asset_id}/` | Animation/Technical Art Lead | Nguồn | Gắn rig ID, clip name, loop/one-shot, root motion/in-place và VR comfort review |
| Tài nguyên ngoài | `07_NOI_DUNG_THUC_THI/03_DU_LIEU_KHOA_HOC_GIS/05_EXTERNAL/{WORLD_ID}/{theme}/{dataset_id}/` | Data Steward | Tham chiếu ngoài | Ghi URL/DOI, version, license, checksum |
| Test case | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/02_TEST_CASES/{WORLD_ID}/` | QA Lead / Test Owner | Nguồn | Có ID, expected result |
| Test result | `07_NOI_DUNG_THUC_THI/06_KIEM_THU_DANH_GIA/04_TEST_RESULTS/{WORLD_ID}/{date}/{run_id}/` | Người chạy test | Sinh từ lần chạy | Có môi trường/commit |
| Asset Bible / master asset registry | `05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/THE_INFINITE_EARTH_ASSET_BIBLE_REDESIGNED.xlsx` | Art/Content Lead + Project Lead | Nguồn | Một master register; giữ Asset ID, Canon/Đề xuất, priority, status, owner, deadline, handover link |
| Tài liệu task | `02_TAI_LIEU_NHIEM_VU/Txxx/` | Task Owner | Nguồn | Theo mẫu task |
| Tiêu chuẩn/mẫu chung | `04_TAI_NGUYEN_CHUNG/` | Project/Architecture Lead | Nguồn | Dùng chung nhiều nhóm |
| Bằng chứng nghiệm thu | `02_TAI_LIEU_NHIEM_VU/Txxx/evidence/` | Task Owner / Reviewer | Sinh từ kiểm tra thật | Không dựng ảnh/log giả |

## RACI tối thiểu

| Hoạt động | Responsible (thực hiện) | Accountable (chịu trách nhiệm cuối) | Consulted (tham vấn) |
|---|---|---|---|
| Thêm model GAMA | Model Developer | Simulation Lead | Scientific Reviewer, Data Steward |
| Thêm dataset | Data Contributor | Data Steward | World Lead |
| Thêm scene/asset Unity | Content/Unity Developer | Unity Lead | World Lead, XR Lead |
| Đổi đường dẫn canonical | Người đề xuất | Architecture/Project Lead | Owner của tài nguyên, QA |
| Phát hành kết quả test | Test Executor | QA Lead | Component Owner |

Một người có thể kiêm nhiều vai trò trong nhóm nhỏ; vai trò vẫn phải được ghi rõ. Không tự gán tên cá nhân khi chưa có phân công.


### Asset Bible và Asset ID

Workbook Asset Bible là registry cấp dự án, được quản lý tại `05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/`. Asset ID (ví dụ `AST-0001`) liên kết dòng master với các thư mục source/export/texture/animation và Unity runtime. Không đặt file model/texture vào thư mục registry. Xem [Asset Bible registry README](../../../05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/README.md) để biết schema và quy mô workbook đã rà soát.


---

# T005_Naming_Version_Policy.md

# T005 — Naming & Version Control Policy

## 1. Quy tắc đặt tên chung

| Đối tượng | Quy tắc | Ví dụ |
|---|---|---|
| Folder/file kỹ thuật | lowercase ASCII, snake_case | `water_quality_model/` |
| World ID | Mã cố định uppercase | `AQUA`, `TERRA` |
| Task ID | T + 3 chữ số, giữ nguyên | `T005`, `T128` |
| Ngày | ISO `YYYY-MM-DD` | `2026-12-07` |
| Tài liệu task | `Txxx_<Topic>_vMAJOR.MINOR.ext` | `T005_Repository_Convention_v1.0.pdf` |
| Model GAMA | Tên phản ánh domain/model | `aqua_river_basin_model.gaml` |
| Experiment | `exp_<purpose>_<scale>` | `exp_sediment_sensitivity_basin` |
| Dataset | `<world>_<theme>_<region>_<period>_<class>_v<version>` | `aqua_discharge_mekong_2020_2025_raw_v1` |
| Asset 3D | `<world>_<asset_id>_<object>_<variant>_<lod>` | `terra_ast-0001_terrain_tile_01_lod0` |
| Test | `test_<component>_<behavior>` | `test_aqua_data_ingestion` |
| Branch | `<type>/<short-scope>` | `docs/t005-folder-convention` |

Không dùng dấu tiếng Việt, khoảng trắng, ký tự đặc biệt hoặc tên chung chung như `misc`, `new`, `final`, `final2`, `latest`. Nếu tên gốc bên ngoài có dấu/space thì giữ nguyên trong metadata nguồn, không nhất thiết đổi tên file gốc tải về nếu việc đổi tên làm mất khả năng đối chiếu.

## 2. Tên tài liệu và version

- Dùng `vMAJOR.MINOR`: MAJOR khi thay đổi cấu trúc/ý nghĩa không tương thích; MINOR khi bổ sung/chỉnh sửa tương thích.
- Bản sửa lỗi nhỏ không nhất thiết phải tạo version tài liệu mới nếu Git commit đã đủ truy vết; với deliverable phát hành, cập nhật version theo quy tắc đã chốt trong README.
- Không thêm `final`, `final_new`, ngày giờ ngẫu nhiên hoặc tên người vào cuối file để thay version.
- PDF/DOCX là bản xuất; Markdown/Draw.io hoặc source tương ứng là bản nguồn chỉnh sửa. Ghi commit/source version đã dùng để xuất.
- Không tạo thêm hậu tố `approved` trừ khi có trạng thái review/approval và người phê duyệt xác nhận.

## 3. Git branch

| Prefix | Dùng khi | Ví dụ |
|---|---|---|
| `task/` | Làm một task có ID | `task/T005-folder-convention` |
| `feature/` | Thêm tính năng | `feature/world-state-overlay` |
| `fix/` | Sửa lỗi | `fix/gama-export-path` |
| `docs/` | Chỉ sửa tài liệu | `docs/t005-folder-convention` |
| `chore/` | Cấu hình/bảo trì | `chore/unity-gitignore` |

Nếu repository đang dùng workflow khác thì không tự ý đổi branch policy hiện hành; quy ước này là chuẩn khuyến nghị cho nhánh mới.

## 4. Commit message

Format: `<TASK-ID>: <verb> <scope>`

Ví dụ:
- `T005: define repository folder convention`
- `T005: add Unity and GAMA ignore rules`
- `T010: specify cross-world data contract`

Một commit nên có một mục đích có thể mô tả trong một câu. Không dùng message `update`, `fix`, `changes` đơn độc.

## 5. Git workflow tối thiểu

1. Kiểm tra `git status` và branch hiện tại.
2. Tạo branch mới từ main đã cập nhật.
3. Chỉ sửa file thuộc phạm vi task.
4. Kiểm tra `git diff --check`, `git diff`, tên file và secret.
5. Chạy kiểm thử liên quan.
6. Commit với Task ID và scope.
7. Mở PR, mô tả thay đổi, bằng chứng, rủi ro; review trước khi merge.
8. Sau merge, xác nhận main chứa commit và liên kết không hỏng.

Không commit trực tiếp lên main khi repository/team đã chuyển sang quy trình PR. Không force push nhánh dùng chung. Khi có conflict, đọc và hợp nhất nội dung có chủ đích; không dùng chiến lược “ours/theirs” mù quáng.

## 6. Semantic versioning và Git

- Tài liệu: `vMAJOR.MINOR` (ví dụ `v1.2`).
- Module/package có release độc lập: `MAJOR.MINOR.PATCH` khi thật sự cần phát hành.
- Repository: commit SHA là định danh chính xác của trạng thái source; Git tag đánh dấu mốc phát hành.
- Không tăng version chỉ vì đổi tên file hoặc tạo bản PDF mới nếu nội dung không đổi đáng kể.
- Không sửa nội dung của tag đã phát hành; tạo tag mới.

## 7. File nhị phân và file lớn

- File source chỉnh sửa được (ví dụ Draw.io, source model, source 3D) được ưu tiên giữ cùng metadata.
- File export lớn (FBX/GLB/texture bundle/video/dataset raster) cần đánh giá Git LFS hoặc external storage trước khi commit.
- Với Git LFS, cần kiểm tra quota và bảo đảm người clone có thể tải LFS objects; pointer file không có nghĩa binary đã được tải.
- Với external storage, tạo manifest có URL/DOI, version, checksum, license và hướng dẫn truy cập.
- Không lưu đồng thời nhiều bản giống nhau ở nhiều nơi nếu không có lý do.

## 8. Unity-specific

- Giữ `Assets/`, `Packages/`, `ProjectSettings/` theo cấu trúc Unity.
- Giữ `.meta` files trong Git; không xóa hoặc tự sinh lại hàng loạt vì Unity dùng GUID để tham chiếu asset.
- Không commit `Library/`, `Temp/`, `Obj/`, `Logs/`, `UserSettings/` (trừ khi có lý do được nhóm thống nhất).
- Không di chuyển/đổi tên asset bằng File Explorer khi Unity đang mở nếu không kiểm tra GUID/reference; ưu tiên thao tác trong Unity Editor hoặc kiểm tra .meta.

## 9. GAMA / scientific computing

- Tên model/experiment thể hiện đối tượng và mục đích; không dùng tên chung chung `model1`, `testnew`.
- Lưu parameter/config/seed để tái lập experiment.
- Output phải ghi model version/commit, GAMA version, parameter set, random seed, thời điểm chạy, input dataset IDs.
- Tách source và generated output; không ghi output lên file input.
- Log có thể chứa path máy cá nhân; làm sạch thông tin nhạy cảm trước khi commit.

## 10. GIS / dataset / asset

- Dataset ID phải ổn định; metadata mô tả CRS/EPSG, units, resolution, time range, source, license, processing.
- GeoTIFF/COG, NetCDF, GeoPackage, Parquet và các định dạng khác chọn theo use case; không ép một format cho mọi loại dữ liệu.
- Không tự ý reproject/resample/aggregate mà không ghi rõ quy trình và tham số.
- Asset 3D cần đơn vị, scale, pivot/origin, dependencies, texture, LOD/collider và license.
- Không commit tài nguyên có license không rõ hoặc không cho phép sử dụng trong dự án.

## 11. Security checklist

Trước mỗi commit/PR, kiểm tra:
- Không có API key, token, password, private key, cookie/session.
- Không có dữ liệu cá nhân hoặc dữ liệu bị hạn chế chia sẻ.
- Không có file cache, build hoặc output khổng lồ ngoài chủ đích.
- Không có license/copyright bị bỏ qua.


## 12. Quy tắc ID theo loại tài nguyên

| Loại | Mẫu ID/tên | Ví dụ |
|---|---|---|
| World | Mã cố định uppercase | `AQUA` |
| GAMA model | `{world}_{domain}_{model}` | `aqua_river_basin` |
| Experiment | `exp_{purpose}_{scale}` | `exp_flood_sensitivity_basin` |
| Parameter set | `{model}_{scenario}_{version}` | `aqua_river_basin_baseline_v1` |
| Dataset | `{world}_{theme}_{region}_{period}_{class}_vN` | `aqua_discharge_mekong_2020_2025_raw_v1` |
| Asset | `{world}_{object}_{variant}` | `terra_terrain_tile_001` |
| Unity scene | `{world}_{purpose}` | `aqua_river_overview` |
| Test | `{world}_{component}_{behavior}` | `test_aqua_data_ingestion` |
| Run | `{date}_{model}_{experiment}_{seed}_{sequence}` | `2026-12-08_aqua_river_exp_baseline_s042_r001` |

Tên file phải đủ ngắn để đọc trong Unity/GAMA/GIS, nhưng không được đánh đổi khả năng nhận diện. Không nhét tên người, máy cá nhân hoặc đường dẫn máy vào ID.

## 13. Quy tắc version theo dữ liệu và mô hình

- Dataset version tăng khi nội dung dữ liệu thay đổi; metadata phải chỉ rõ nguồn và quy trình. Không thay thế bản RAW cũ bằng bản tải mới.
- Model version theo Git commit/tag; có thể ghi nhãn `vMAJOR.MINOR.PATCH` cho mốc phát hành.
- Experiment không được coi là một phiên bản model mới; nó là cấu hình chạy gắn với model commit.
- Run ID phải duy nhất; không dùng lại thư mục output của lần chạy khác.
- Asset source và asset export có version liên hệ; ghi tool/version và thông số export.
- Unity `.meta` GUID là định danh tham chiếu của Unity; không tự tạo lại hoặc sửa GUID để đổi tên asset.

## 14. Branch và commit cho nhóm nhỏ

Khuyến nghị: `task/Txxx-short-scope`, `feature/short-scope`, `fix/short-scope`, `docs/short-scope`, `chore/short-scope`. Một nhánh cho một phạm vi thay đổi; không đưa dữ liệu lớn hoặc binary không liên quan vào cùng commit tài liệu. Commit message theo `Txxx: verb scope`; PR phải có mục tiêu, danh sách đường dẫn, test đã chạy, kết quả, rủi ro và ảnh hưởng dữ liệu.

## 15. Lưu ý về ngôn ngữ

Tên hiển thị trong README, tài liệu, bảng điều khiển và hồ sơ bàn giao dùng tiếng Việt. Tên thư mục/file kỹ thuật dùng ASCII không dấu để tương thích đa nền tảng. Giữ nguyên từ chuyên ngành/định dạng chuẩn như `GAMA`, `Unity`, `GIS`, `XR`, `RAW`, `CRS`, `LOD`, `API`, `SHA-256`, `Git LFS`; lần đầu xuất hiện trong tài liệu cần giải thích ngắn bằng tiếng Việt.


## 10. Asset ID và Asset Bible

- Asset ID là định danh bất biến trong master registry, theo dạng `AST-0001`, `AST-0002`, ...; không đổi ID khi đổi tên hiển thị hoặc chuyển thư mục.
- Tên file source/export/runtime nên chứa world scope + Asset ID + object/variant/LOD, ví dụ `aqua_ast-0123_coral_branch_lod0.fbx`.
- Với asset dùng chung, dùng scope `shared` thay cho world ID; THE NEXUS có thể dùng scope `nexus`. Không tạo mã world mới cho DÙNG CHUNG.
- Các bản source, export, texture, rig, animation, collider, LOD và preview phải tham chiếu cùng Asset ID trong README/metadata.
- Workbook XLSX là binary; Git thường phù hợp với file registry dung lượng nhỏ. Không bật LFS tự động.


---

# T005_Acceptance_Checklist.md

# T005 — Checklist nghiệm thu và hồ sơ kiểm chứng

## 1. Thông tin nghiệm thu

| Trường | Giá trị |
|---|---|
| Nhiệm vụ | T005 — Quy chuẩn repository và thư mục |
| Repository | engmeo/SIMPLE-VR-Contest-embeDauTay |
| Nhánh thay đổi | docs/t005-operational-rebuild |
| Người phụ trách | Nguyễn Anh Tuấn |
| Reviewer | ChatGPT — self-review theo ủy quyền của task owner, 2026-12-08 |
| Trạng thái | **DONE — self-review PASS trong phạm vi T005 Repository & Folder Convention** |

Reviewer ghi rõ đây là self-review, không phải independent human review. Task owner đã yêu cầu trợ lý tự rà soát và đóng task.

## 2. Checklist deliverable

| ID | Điều kiện | Kết quả |
|---|---|---|
| D01 | Cây thư mục từ root đến GAMA, Unity, GIS, 3D, XR, integration, QA | PASS — chuẩn đích, không tuyên bố project đã tồn tại |
| D02 | Có đường dẫn cho đủ 8 thế giới | PASS — bảng world placement |
| D03 | Cấu trúc GAMA: model/include/experiment/parameter/data ref/output/test | PASS — chuẩn đích |
| D04 | Cấu trúc Unity: một project, Assets theo world/module/loại tài nguyên | PASS — chuẩn đích |
| D05 | RAW/PROCESSED/DERIVED/ILLUSTRATIVE/EXTERNAL và metadata | PASS — convention + dataset template |
| D06 | Ma trận vị trí, owner, file nguồn/sinh tự động | PASS |
| D07 | Naming, version, branch, commit, run ID | PASS |
| D08 | Template task/world/project/model/dataset/asset/test/registry/handover | PASS — 10 mẫu |
| D09 | .gitignore có phạm vi cụ thể | PASS — ignore Unity generated files ở canonical path |
| D10 | .gitattributes | PASS — binary/text policy, XLSX binary, chưa bật LFS |
| D11 | Sơ đồ kỹ thuật, phân biệt hiện trạng và chuẩn đích | PASS — Draw.io XML được kiểm tra |
| D12 | Hướng dẫn thành viên mới và trạng thái trung thực | PASS — có kịch bản handover; independent usability test không được tuyên bố |
| D13 | GAMA–Unity architecture dùng đúng canonical paths của T005 | PASS — validator cross-document |
| D14 | Asset Bible registry được định vị, Asset ID nối registry với source/export/runtime | PASS — Asset Bible README + structure/matrix/naming policy |

## 3. Kiểm tra tự động

| ID | Bài kiểm tra | Bằng chứng | Kết quả |
|---|---|---|---|
| A01 | GitHub Actions fresh checkout | [Workflow 48038540835](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48038540835) | PASS |
| A02 | 11 file bắt buộc và 10 template | Validator output | PASS |
| A03 | Đủ 8 world ID và đường dẫn GAMA/Unity/GIS | Validator output | PASS |
| A04 | Validator chạy trên Python 3 | Log: T005 STRUCTURE VALIDATION: PASS | PASS |
| A05 | Internal Markdown links | 40 links / 16 Markdown files | PASS |
| A06 | Draw.io XML parse | ET.parse / mxfile root | PASS |
| A07 | Task template copy smoke test | Temporary-directory copy | PASS |
| A08 | T005 ↔ GAMA–Unity canonical path consistency | Integration architecture check | PASS |
| A09 | DOCX/PDF package build | [Workflow build](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48035836044) | PASS — Markdown, DOCX, PDF sinh thành công, verify và upload artifact |
| A10 | Asset Bible registry + XLSX storage policy | Workflow 48038540835 — registry/Asset ID/path mapping + *.xlsx binary | PASS |

Lệnh validator:

```bash
python3 02_TAI_LIEU_NHIEM_VU/T005/scripts/validate_t005_structure.py
```

## 4. Kiểm thử vận hành và giới hạn

| ID | Test | Kết quả | Ghi chú |
|---|---|---|---|
| V01 | Fresh checkout | PASS qua GitHub Actions | Runner checkout sạch; chưa chạy clone thủ công trên máy thành viên |
| V02 | Navigation/link integrity | PASS về mặt máy | Internal links được validator kiểm tra; independent human usability test chưa chạy |
| V03 | Task template copy | PASS smoke test | Chưa có task production mới được tạo từ template |
| V04 | World placement | PASS theo đặc tả | Đủ 8 world path được validator kiểm tra |
| V05 | RAW immutability | NOT APPLICABLE YET | Chưa có dataset RAW thực tế |
| V06 | Dataset provenance | TEMPLATE READY | Dataset template có metadata/provenance; cần xác minh khi có dataset thật |
| V07 | GAMA open/run | OUT OF SCOPE / NO INPUT | Chưa có GAMA project/model runtime được đưa vào phạm vi T005 |
| V08 | Unity open/run | OUT OF SCOPE / NO INPUT | Chưa có Unity project runtime được đưa vào phạm vi T005 |
| V09 | LFS/external binary fetch | DEFERRED BY POLICY | Chưa có quyết định kho/quota/quyền và binary lớn thực tế |
| V10 | Secret/cache scan chuyên dụng | NOT RUN | Không tuyên bố đã quét secret |
| V11 | New-member independent handover | WAIVED FOR TASK CLOSEOUT | Task owner yêu cầu self-review và đóng T005; usability test độc lập là cải tiến sau, không chặn quy chuẩn |

## 5. Self-review report và quyết định đóng task

**Reviewer:** ChatGPT (self-review theo ủy quyền của task owner, 2026-12-08).

**Phạm vi rà soát:** deliverables, canonical paths, ownership matrix, naming/version policy, templates, .gitignore/.gitattributes, Draw.io XML, internal Markdown links, validator, CI fresh checkout, DOCX/PDF build, GAMA–Unity integration architecture và Asset Bible source workbook.

**Findings đã xử lý:**
1. Phân biệt Asset Bible registry với file 3D source/export và Unity runtime asset.
2. Bổ sung canonical path cho asset registry và animation.
3. Quy định Asset ID ổn định để truy vết từ workbook đến file thực tế.
4. Ghi rõ Canon vs Đề xuất mở rộng, priority và trạng thái; không diễn giải danh mục là tài nguyên đã dựng.
5. Sửa mô hình bàn giao: workflow artifact là bản preview tạm; bản chính thức được lưu lâu dài trong repository sau khi merge vào main.
6. Thêm validator cho Asset Bible registry và XLSX binary policy.

**Giới hạn không chặn T005:** chưa có independent onboarding test; chưa có project GAMA/Unity runtime, dataset RAW hoặc LFS store để kiểm thử; workbook XLSX được cung cấp trong lượt review và đã được đọc/đối chiếu, nhưng bản nhị phân chưa được commit vào branch tài liệu này. Canonical path của workbook đã được xác định tại `05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/`.

**Kết luận reviewer:** **PASS — DONE** cho phạm vi Repository & Folder Convention. Không tuyên bố asset đã được dựng, GAMA/Unity đã chạy, hay onboarding độc lập đã diễn ra.

## 6. Validation record

| Ngày | Commit SHA | Kiểm tra | Kết quả | Evidence |
|---|---|---|---|---|
| 2026-12-08 | 8fbbbc9e2b4224eb49b73eb9909fe1b6d5368e4d | 10 templates, 37 links, canonical paths, full structure validation | PASS | [Workflow 48035357898](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48035357898) |
| 2026-12-08 | d48198fdfbc8d2443a07b2ee1a8dac20ed3c061d | DOCX/PDF generation and artifact verification | PASS | [Workflow 48035836044](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48035836044) |
| 2026-12-08 | f77747115bc85b8908b029301bc7db59f83b4ac1 | Asset Bible registry + 11 required files + 10 templates + 40 internal links + canonical paths | PASS | [Workflow 48038540835](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48038540835) |
