# THE INFINITE EARTH — Asset Bible Registry

## Vai trò

Đây là danh mục master cấp dự án để quản lý phạm vi sản xuất asset cho THE NEXUS và tám thế giới. Workbook là production inventory/checklist; nó không phải kho chứa model, texture, animation hay prefab và không chứng minh các asset đã được tạo.

**Canonical workbook path**

`05_QUAN_LY_DU_AN/02_DANH_MUC_ASSET/THE_INFINITE_EARTH_ASSET_BIBLE_REDESIGNED.xlsx`

## Nội dung đã kiểm tra

| Sheet | Số dòng dữ liệu | Vai trò |
|---|---:|---|
| 00_HUONG_DAN | 11 | Quy tắc nguồn, ưu tiên và cách dùng |
| 01_ASSET_MASTER | 978 | Master list có Asset ID |
| 02_ENVIRONMENT | 104 | Biome/khu vực và environment scope |
| 03_CHARACTERS | 76 | Character/NPC |
| 04_CREATURES_FLORA | 130 | Sinh vật và thực vật |
| 05_ANIMATION | 79 | Animation library |
| 06_WORLD_STATES | 90 | Biến thể thời gian/thời tiết/trạng thái |
| 07_TECH_DELIVERY | 14 | Yêu cầu kỹ thuật bàn giao |
| 08_PRODUCTION_PLAN | 7 | Thứ tự P0/P1/P2 |
| 09_WORLD_INDEX | 9 | World index |

### Master register snapshot

- 978 Asset ID duy nhất.
- 26 mục Canon; 952 mục Đề xuất mở rộng.
- P0: 88; P1: 800; P2: 90.
- World scope: tám world chính, THE NEXUS, THE NEXUS + tất cả thế giới và DÙNG CHUNG.
- 978/978 dòng hiện có trạng thái Chưa bắt đầu.
- Trường Người phụ trách, Deadline và Link file bàn giao chưa được điền ở 978/978 dòng.

**Cách hiểu:** Canon là nội dung bám theo tài liệu gốc; Đề xuất mở rộng là đề xuất art direction cần được nhóm duyệt. P0 là ưu tiên prototype/gameplay lõi; P1 là nội dung làm thế giới sống và tương tác; P2 là chiều sâu/polish. Không tự động chuyển đề xuất thành canon.

## Asset ID và đường dẫn

Asset ID là định danh ổn định, ví dụ `AST-0001`. Không đổi ID khi đổi tên hiển thị hoặc di chuyển file.

| Nội dung | Canonical path |
|---|---|
| 3D source | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/01_SOURCE/{WORLD_ID}/{category}/{asset_id}/` |
| Runtime export | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/02_EXPORT/{WORLD_ID}/{category}/{asset_id}/` |
| Texture | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/03_TEXTURES/{WORLD_ID}/{asset_id}/` |
| Audio/video | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/04_AUDIO_VIDEO/{WORLD_ID}/{asset_id}/` |
| Shared source | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/05_SHARED/{category}/{asset_id}/` |
| Animation | `07_NOI_DUNG_THUC_THI/04_TAI_NGUYEN_3D/06_ANIMATION/{WORLD_ID}/{asset_id}/` |
| Unity runtime | `07_NOI_DUNG_THUC_THI/02_UNITY/Assets/01_Worlds/{WORLD_ID}/` hoặc `Assets/02_Shared/` |

THE NEXUS và DÙNG CHUNG là scope asset, không phải mã world mới. Khi map vào folder, dùng `NEXUS` hoặc `SHARED` làm scope directory; không đưa các giá trị này vào danh sách tám WORLD_ID của GAMA.

## Production workflow

1. Chọn một Asset ID trong Asset Master; xác nhận nguồn Canon/Đề xuất và P0/P1/P2.
2. Gán owner, deadline và trạng thái trước khi giao việc.
3. Tạo thư mục source theo Asset ID; bổ sung README/metadata, scale, pivot, format, license và dependencies.
4. Export runtime asset vào khu vực export; không ghi đè source.
5. Import vào Unity theo world/shared scope; giữ `.meta` và GUID.
6. Cập nhật Link file bàn giao, trạng thái và commit/release liên quan trong workbook.
7. Reviewer kiểm tra technical delivery, VR performance, LOD/collider, rig/animation và license trước khi chuyển trạng thái hoàn thành.

## Lưu trữ và phiên bản

- Workbook XLSX được coi là file binary; `.gitattributes` đã phân loại `*.xlsx binary`.
- Với dung lượng workbook khoảng 153 KB ở bản được cung cấp, lưu Git thông thường; chưa cần Git LFS.
- Chỉ dùng LFS/external storage cho asset binary lớn sau khi chốt quota, quyền truy cập, backup và clone/fetch test.
- Mỗi revision workbook phải đi cùng Git history; không tạo các bản `final2/latest`.
- Không sửa trực tiếp file source của artist khi chưa có owner/review.

## Trạng thái nguồn

Workbook được người dùng cung cấp làm đầu vào cho lần rà soát T005 ngày 2026-12-08. Nội dung đã được đọc để cập nhật quy chuẩn. Bản XLSX nhị phân chưa được commit vào repository ở revision này; khi thêm file, dùng đúng canonical path ở đầu tài liệu. Không tạo bản sao trong thư mục 3D.
