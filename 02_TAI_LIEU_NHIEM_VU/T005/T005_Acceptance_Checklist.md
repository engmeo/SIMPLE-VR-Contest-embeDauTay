# T005 — Checklist nghiệm thu và hồ sơ kiểm chứng

## 1. Thông tin nghiệm thu

| Trường | Giá trị |
|---|---|
| Nhiệm vụ | T005 — Quy chuẩn repository và thư mục |
| Repository | engmeo/SIMPLE-VR-Contest-embeDauTay |
| Nhánh thay đổi | docs/t005-operational-rebuild |
| Commit validator PASS | 2ed802adc7fed282e89dfcc440a96721a12d1e8b |
| Người phụ trách | Nguyễn Anh Tuấn |
| Người duyệt | Chưa phân công |
| Trạng thái | **CONDITIONAL PASS — chờ reviewer và thành viên tiếp nhận xác nhận** |

## 2. Checklist deliverable

| ID | Điều kiện | Kết quả |
|---|---|---|
| D01 | Cây thư mục từ root đến GAMA, Unity, GIS, 3D, XR, integration, QA | PASS — chuẩn đích |
| D02 | Có đường dẫn cho đủ 8 thế giới | PASS — bảng world placement |
| D03 | Cấu trúc GAMA: model/include/experiment/parameter/data ref/output/test | PASS — chuẩn đích |
| D04 | Cấu trúc Unity: một project, Assets theo world/module/loại tài nguyên | PASS — chuẩn đích |
| D05 | RAW/PROCESSED/DERIVED/ILLUSTRATIVE/EXTERNAL và metadata | PASS — convention + dataset template |
| D06 | Ma trận vị trí, owner, file nguồn/sinh tự động | PASS |
| D07 | Naming, version, branch, commit, run ID | PASS |
| D08 | Template task/world/project/model/dataset/asset/test/registry | PASS — 10 mẫu |
| D09 | .gitignore có phạm vi cụ thể, không ignore rộng dữ liệu nguồn | PASS — cần review khi project thật xuất hiện |
| D10 | .gitattributes | PASS — chưa bật LFS có chủ đích |
| D11 | Sơ đồ kỹ thuật, phân biệt hiện trạng và chuẩn đích | PASS — Draw.io XML được kiểm tra |
| D12 | Hướng dẫn thành viên mới và trạng thái trung thực | PASS — tài liệu; human usability review còn chờ |
| D13 | GAMA–Unity architecture dùng đúng canonical paths của T005 | PASS — validator cross-document |

## 3. Kiểm tra tự động

| ID | Bài kiểm tra | Bằng chứng | Kết quả |
|---|---|---|---|
| A01 | GitHub Actions fresh checkout | Workflow job 147367951419, step Checkout | PASS |
| A02 | File cốt lõi và 10 template | Workflow run 48034957116 | PASS |
| A03 | Đủ 8 world ID và đường dẫn GAMA/Unity/GIS | Workflow run 48034957116 | PASS |
| A04 | Validator chạy trên Python 3 | Log: T005 STRUCTURE VALIDATION: PASS | PASS |
| A05 | Internal Markdown links | 37 links / 16 Markdown files | PASS |
| A06 | Draw.io XML parse | ET.parse / mxfile root | PASS |
| A07 | Task template copy smoke test | Temporary-directory copy | PASS |
| A08 | T005 ↔ GAMA–Unity canonical path consistency | Integration architecture check | PASS |
| A09 | DOCX/PDF package build | [Build cũ PASS](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48034257328); [build bản hiện tại](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48034957214) | PASS trên bản trước; bản hiện tại đang chờ runner |

Lệnh chạy từ thư mục gốc:

```bash
python3 02_TAI_LIEU_NHIEM_VU/T005/scripts/validate_t005_structure.py
```

## 4. Kiểm thử vận hành và giới hạn

| ID | Test | Kết quả hiện tại | Ghi chú |
|---|---|---|---|
| V01 | Fresh checkout | PASS qua GitHub Actions | Runner đã init/fetch/checkout branch trong workspace sạch; chưa chạy clone thủ công trên máy thành viên |
| V02 | Navigation/link integrity | PASS về mặt máy | 37 internal links được kiểm tra; human usability review còn chờ |
| V03 | Task template copy | PASS smoke test | Chưa có thành viên khác tạo task thật |
| V04 | World placement | PASS theo đặc tả | Đủ 8 world path được validator kiểm tra |
| V05 | RAW immutability | NOT APPLICABLE YET | Chưa có dataset RAW thực tế để chạy checksum trước/sau |
| V06 | Dataset provenance | TEMPLATE READY | Dataset template có metadata/provenance; cần kiểm tra với dataset thật |
| V07 | GAMA open/run | BLOCKED BY INPUT | Chưa có GAMA project/model runtime được đưa vào phạm vi T005 |
| V08 | Unity open/run | BLOCKED BY INPUT | Chưa có Unity project runtime được đưa vào phạm vi T005 |
| V09 | LFS/external binary fetch | DEFERRED BY POLICY | Chưa có quyết định kho, quota, quyền và file lớn thực tế |
| V10 | Secret/cache scan | NOT RUN | Chưa chạy công cụ chuyên dụng; không tuyên bố đã quét secret |
| V11 | New-member handover | AWAITING HUMAN REVIEW | Cần thành viên chưa tham gia T005 làm theo README và ghi nhận vướng mắc |

## 5. Evidence

- [CI validation record](evidence/ci-validation.md)
- [Workflow build DOCX/PDF preview](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48034257328)
- Khi có kiểm thử thật, bổ sung navigation-test.md, template-test.md, data-integrity.md, gama-test.md, unity-test.md.
- Không tạo evidence giả cho project hoặc dataset chưa tồn tại.

## 6. Quy tắc kết luận

- **PASS:** deliverables, CI, navigation, template, data integrity và human handover đã có evidence; các kiểm thử GAMA/Unity/LFS được thực hiện nếu tài nguyên tương ứng tồn tại và thuộc phạm vi.
- **CONDITIONAL PASS:** deliverables và CI đạt; các mục cần project/dataset hoặc người thử độc lập được ghi rõ là blocked/not applicable/awaiting review; reviewer chấp thuận giới hạn.
- **FAIL:** link hỏng, canonical path mâu thuẫn, RAW có nguy cơ bị ghi đè, template không dùng được hoặc thành viên mới không định vị được tài nguyên.

## 7. Validation record

| Ngày | Commit SHA | Kiểm tra | Kết quả | Evidence | Reviewer |
|---|---|---|---|---|---|
| 2026-12-08 | cd6633cd36f6d726453e281e96c4a6a200826eb8 | Fresh GitHub Actions checkout + 36 internal links + diagram + template smoke test | PASS | [Workflow run 48034123046](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48034123046) | Chưa có |
| 2026-12-08 | 2ed802adc7fed282e89dfcc440a96721a12d1e8b | 10 templates + 37 internal links + cross-document canonical paths + full structure validation | PASS | [Workflow run 48034957116](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48034957116) | Chưa có |
| 2026-12-08 | Pending | DOCX/PDF build on latest canonical-path revision | PENDING | [Workflow run 48034589333](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48034589333) | Chưa có |
