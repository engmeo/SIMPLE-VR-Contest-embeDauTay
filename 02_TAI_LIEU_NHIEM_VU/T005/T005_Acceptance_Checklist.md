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
