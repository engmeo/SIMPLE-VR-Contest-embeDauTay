# World Scientific Dossier — Hồ sơ khoa học thế giới

| Metadata | Value |
|---|---|
| Document ID | T006-WS-DOSSIER |
| Version | 1.0.0 |
| Status | TEMPLATE — chưa được phê duyệt |
| World ID | <AQUA / GAIA / TERRA / NOVA / ATMOS / INFERNO / OMEGA / ENERGIA> |
| Owner / scientific reviewer | <name / role> |
| Created / updated | <YYYY-MM-DD> |
| Dependencies | T001–T005; T007, T008, T009, T010 |

> Sao chép file này cho từng thế giới. Không sửa master template khi tạo dossier riêng. Giữ nguyên 13 mã mục. Mọi nội dung chưa có bằng chứng phải ghi rõ là giả định hoặc chưa xác minh.

## 01. Executive Summary — Tóm tắt điều hành
- **System:** <hệ thống, khu vực và quy mô>
- **Problem:** <vấn đề trọng tâm, có thể quan sát/đo>
- **Research question:** <câu hỏi có thể trả lời bằng dữ liệu/biến/mô hình dự kiến>
- **Decision relevance:** <quyết định hoặc lựa chọn mà nghiên cứu hỗ trợ>
- **Scope level (T003):** <RESEARCH / DATA_READY / SIMULATED / INTEGRATED; ghi theo từng capability>
- **Current findings:** <kết luận có nguồn; nếu chưa có, ghi chưa có kết luận>
- **Key uncertainty:** <điểm chưa chắc chắn quan trọng nhất>

## 02. Problem Definition — Định nghĩa vấn đề

| Trường | Nội dung |
|---|---|
| Problem statement | <điều kiện quan sát + hệ thống bị ảnh hưởng + bối cảnh> |
| Driver / pressure | <tác nhân tự nhiên hoặc nhân sinh> |
| Receptor | <dân cư, sinh cảnh, hạ tầng, hệ sinh thái> |
| Consequence | <hậu quả đo/quan sát được> |
| Baseline | <địa điểm, thời kỳ, trạng thái tham chiếu hoặc chưa xác định> |
| Decision relevance | <quyết định cần hỗ trợ> |

Trả lời: vấn đề ở đâu, khi nào, quy mô nào; bằng chứng nào xác nhận; nguyên nhân nào đã biết/đang giả thuyết; ai hưởng lợi và ai chịu tác động. Tránh từ định tính như “nghiêm trọng” nếu không có chỉ báo hoặc nguồn.

## 03. System Boundary — Ranh giới hệ thống

| Dimension | Included | Excluded / external | Rationale |
|---|---|---|---|
| Spatial | <AOI, lưu vực, vùng, grid> | <ngoài ranh giới> | <lý do> |
| Temporal | <start/end, season, timestep> | <thang thời gian không mô phỏng> | <lý do> |
| Components | <stock, flow, actor, habitat> | <thành phần bỏ qua> | <lý do> |
| Decision | <can thiệp điều khiển được> | <driver ngoại sinh> | <lý do> |

- Context diagram: <đường dẫn sơ đồ>
- Boundary assumptions: <Assumption IDs trong T007>
- Boundary phải nhất quán với GIS extent, dữ liệu, GAMA model và nội dung Unity trình bày.

## 04. Causal Mechanism — Cơ chế nhân quả

Chuỗi tối thiểu: **Driver / pressure → transport/process → state change → exposure → impact**.

| Link ID | Cause | Mechanism | Effect | Evidence class | Conditions / lag | Confidence + rationale |
|---|---|---|---|---|---|---|
| C-01 | <cause> | <cơ chế vật lý/hóa/sinh/xã hội> | <effect> | <T007 label> | <điều kiện/độ trễ> | <mức + lý do> |

- Causal diagram: <đường dẫn>
- Confounders/moderators: <yếu tố có thể làm đổi/cản quan hệ>
- Unestablished claims: <tương quan chưa đủ chứng minh nhân quả>

Mỗi mũi tên phải có cơ chế và nguồn hoặc nhãn ASSUMPTION. Không suy ra nhân quả chỉ từ hai biến cùng tăng/giảm.

## 05. State Variables — Biến trạng thái

Dùng Variable ID ổn định, đồng bộ T009. Chỉ chọn biến cần thiết để trả lời câu hỏi.

| Variable ID | Name | Operational definition | Role | Unit | Spatial support | Temporal support | Valid range / constraint | Evidence / source ID |
|---|---|---|---|---|---|---|---|---|
| VAR-<WORLD>-001 | <name> | <đo cái gì, ở đâu, cách nào> | STATE / INPUT / OUTPUT / DRIVER / KPI | <unit> | point / reach / polygon / cell | instant / hourly / daily / timestep | <range> | <DATA/ASSUMPTION ID> |

Khai báo unit conversion, sign convention, CRS, axis order, resolution, timezone, timestep, null/nodata policy. Phân biệt concentration, load, stock và rate/flux. Không dùng tên chung như quality/value nếu chưa định nghĩa vận hành.

## 06. Data Inventory — Kiểm kê dữ liệu

| Data ID | Dataset / variable | T007 class | Source / DOI / URL | Period | Spatial & temporal resolution | Unit / CRS | License | Processing / uncertainty | Status |
|---|---|---|---|---|---|---|---|---|---|
| DATA-<WORLD>-001 | <name> | OBSERVED / MODEL_OUTPUT / DERIVED / ASSUMPTION / ILLUSTRATIVE | <source> | <period> | <resolution> | <unit/CRS> | <license> | <operations / uncertainty> | <verified/pending/unavailable> |

- Missing data register: <biến thiếu, proxy, tác động, owner>
- Quality checks: completeness, range, duplicates, temporal gaps, spatial alignment, units, CRS, provenance, checksum.
- Data readiness: NOT_READY / PARTIAL / READY_FOR_SPECIFIED_USE.

Tải file không đồng nghĩa dữ liệu sẵn sàng. Phải kiểm tra metadata, license, CRS, đơn vị, thời gian và chất lượng.

## 07. Model Specification — Đặc tả mô hình

| Item | Specification |
|---|---|
| Purpose | <câu hỏi mô hình trả lời> |
| Model class | <process / agent-based / statistical / input-output / conceptual / hybrid> |
| Execution target | <GAMA / external / conceptual only> |
| State and parameters | <Variable IDs, Parameter IDs> |
| Equations / rules | <công thức/quy tắc hoặc ghi chưa đặc tả> |
| Initial / boundary conditions | <nguồn và giá trị hoặc pending> |
| Timestep / horizon | <value + unit> |
| Calibration | <method/data hoặc not performed> |
| Verification | <test mã thực hiện đúng đặc tả> |
| Validation | <so sánh với quan trắc độc lập/chuyên gia> |
| Outputs | <state, event, KPI, spatial layer> |

- Model diagram / pseudocode: <link>
- Simplifications and likely effects: <list>
- Implementation status: NOT_IMPLEMENTED / PROTOTYPE / RUNNABLE / TESTED / VERIFIED.

Phân biệt conceptual model với executable model; verification với validation. Chạy không lỗi không có nghĩa là validated.

## 08. Intervention Catalogue — Danh mục can thiệp

| Intervention ID | Action / policy | Target variable/process | Mechanism | Preconditions | Expected benefit | Side effects / trade-offs | Cost / feasibility | Evidence |
|---|---|---|---|---|---|---|---|---|
| INT-<WORLD>-001 | <action> | <target> | <how it changes system> | <conditions> | <benefit> | <trade-offs> | <known/unknown> | <source/assumption> |

Nêu player-controllable parameters, exogenous drivers, baseline/intervention scenarios, yếu tố giữ cố định, điều kiện thất bại, độ trễ và khả năng chuyển rủi ro. Không mặc định can thiệp luôn hiệu quả.

## 09. Impact Distribution — Phân bố tác động

| Receptor / stakeholder | Location / scale | Benefit | Cost / harm | Time horizon | Distributional concern | Evidence |
|---|---|---|---|---|---|---|
| <group/ecosystem/infrastructure> | <where> | <benefit> | <harm/cost> | <short/long term> | <who bears it> | <source/uncertainty> |

Xem xét tác động trực tiếp/gián tiếp, thượng lưu/hạ lưu, hiện tại/tương lai, nhóm dễ bị tổn thương và tác động tích lũy. Không gộp mọi tác động thành một KPI che khuất bên chịu thiệt.

## 10. Cross-world Links — Liên kết liên thế giới

Tuân T010; không tự tạo variable ID hoặc unit khác T009.

| Link ID | Source world | Target world | Variable/event | Mechanism | Unit / spatial mapping | Time lag / frequency | Direction / sign | Evidence / status |
|---|---|---|---|---|---|---|---|---|
| XW-001 | <world> | <world> | <Variable ID> | <mechanism> | <unit + mapping> | <lag> | <positive/negative/conditional> | <source/proposed> |

Mỗi link phải có producer, consumer, semantics, unit, spatial/temporal mapping, update frequency, missing/stale behavior và schema version. Ý tưởng chưa triển khai phải ghi PROPOSED.

## 11. Validation & Review — Kiểm định và rà soát

| Check ID | Type | Method / dataset | Acceptance criterion | Result | Evidence path | Reviewer / date |
|---|---|---|---|---|---|---|
| VAL-001 | DATA / UNIT / LOGIC / VERIFICATION / VALIDATION / EXPERT | <method> | <measurable criterion> | PASS / FAIL / NOT_RUN | <path> | <reviewer/date> |

Verification: code có đúng công thức, đơn vị, timestep, boundary và logic? Validation: mô hình có phù hợp dữ liệu/hiện tượng trong miền sử dụng? Ghi data độc lập, sai số, miền áp dụng và tiêu chí chấp nhận. Không ghi PASS nếu chưa chạy.

## 12. Limitations & Open Questions — Giới hạn và câu hỏi mở

| ID | Limitation / question | Why it matters | Current treatment | Risk | Next action / owner |
|---|---|---|---|---|---|
| OPEN-001 | <issue> | <impact> | <omit/proxy/assumption> | <risk> | <action> |

Nêu miền không được ngoại suy, quá trình chưa mô hình hóa, dữ liệu thiếu, uncertainty, độ phân giải, bias, giới hạn tính toán và giới hạn trình diễn.

## 13. References & Change Log — Tài liệu tham khảo và lịch sử thay đổi

### References
| Ref ID | Full citation / organization | Year | DOI / URL | Used for | Access date |
|---|---|---:|---|---|---|
| REF-001 | <bibliographic record> | <year> | <DOI/URL> | <claim/variable/model> | <YYYY-MM-DD> |

### Change log
| Version | Date | Author | Change | Reason / evidence | Approved by |
|---|---|---|---|---|---|
| 1.0.0 | <date> | <name> | Initial dossier | <reason> | <pending/name> |

### Sign-off
- Scientific reviewer: <name / pending>
- Data/provenance reviewer: <name / pending>
- Model/integration reviewer: <name / pending>
- Approval: DRAFT / IN_REVIEW / APPROVED / REJECTED

---

## Evidence labels (T007)
- **OBSERVED:** quan trắc/đo thực tế; phải có nguồn và phương pháp.
- **MODEL_OUTPUT:** đầu ra mô hình; ghi model/version/config.
- **DERIVED:** suy diễn từ nguồn khác; ghi lineage và phép biến đổi.
- **ASSUMPTION:** giả định chưa xác minh; ghi lý do, phạm vi và cách kiểm tra.
- **ILLUSTRATIVE:** giá trị dựng để demo; gắn nhãn cả trong UI và báo cáo.

Dossier approval và implementation status là hai trục riêng. Dossier APPROVED không có nghĩa model đã chạy hoặc validated.

## Final author checklist
- [ ] Đủ 13 mục.
- [ ] Research question và boundary cụ thể, phù hợp T003.
- [ ] Causal links có cơ chế và evidence class.
- [ ] Mọi biến có ID, định nghĩa, unit, spatial/temporal support.
- [ ] Dataset/assumption có provenance theo T007.
- [ ] Model class, assumptions, conditions, verification/validation rõ.
- [ ] Intervention có trade-off và nhóm chịu tác động.
- [ ] Cross-world links tuân T009/T010.
- [ ] Limitations, references, change log đầy đủ.
- [ ] APPROVED/VERIFIED chỉ khi có reviewer và evidence.
