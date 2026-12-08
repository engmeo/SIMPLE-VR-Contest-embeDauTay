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

Workbook Asset Bible là registry cấp dự án, được quản lý tại `05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/`. Asset ID (ví dụ `AST-0001`) liên kết dòng master với các thư mục source/export/texture/animation và Unity runtime. Không đặt file model/texture vào thư mục registry. Xem [Asset Bible registry README](../../../../05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/README.md) để biết schema và quy mô workbook đã rà soát.
