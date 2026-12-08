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
