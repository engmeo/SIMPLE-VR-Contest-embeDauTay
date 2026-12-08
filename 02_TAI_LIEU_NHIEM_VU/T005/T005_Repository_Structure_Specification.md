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
