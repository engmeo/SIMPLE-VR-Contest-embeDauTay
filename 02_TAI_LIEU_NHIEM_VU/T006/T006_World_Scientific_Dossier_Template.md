# World Scientific Dossier — Hồ sơ khoa học thế giới

| Thông tin | Giá trị |
|---|---|
| Document ID | T006-WS-DOSSIER |
| Version | 1.0.0 |
| Status | TEMPLATE — chưa được phê duyệt |
| World ID | <AQUA / GAIA / TERRA / NOVA / ATMOS / INFERNO / OMEGA / ENERGIA> |
| Owner / scientific reviewer | <name / role> |
| Created / updated | <YYYY-MM-DD> |
| Dependencies | T001–T005; T007, T008, T009, T010 |

> **Cách dùng cho người mới:** Đây là biểu mẫu gốc. Hãy tạo một bản sao cho từng thế giới, điền từ mục 01 đến 13 và giữ nguyên mã mục để cả nhóm trao đổi thống nhất. Nếu chưa biết câu trả lời, ghi **CHƯA XÁC ĐỊNH**; nếu đang phỏng đoán, ghi **ASSUMPTION (Giả định)**. Không tự điền số liệu cho đủ chỗ.
>
> **Quy tắc đọc:** Tên tiếng Việt đứng trước; thuật ngữ tiếng Anh đặt trong ngoặc để tra cứu. Nội dung trong `<...>` là hướng dẫn cần thay thế, không phải kết quả nghiên cứu.

## 01. Tóm tắt điều hành (Executive Summary)

*Mục này giúp người đọc hiểu nhanh: đang nghiên cứu hệ thống nào, vấn đề gì, muốn trả lời câu hỏi nào và hiện đã biết chắc đến đâu.*
- **System:** <hệ thống, khu vực và quy mô>
- **Problem:** <vấn đề trọng tâm, có thể quan sát/đo>
- **Research question:** <câu hỏi có thể trả lời bằng dữ liệu/biến/mô hình dự kiến>
- **Decision relevance:** <quyết định hoặc lựa chọn mà nghiên cứu hỗ trợ>
- **Scope level (T003):** <RESEARCH / DATA_READY / SIMULATED / INTEGRATED; ghi theo từng capability>
- **Current findings:** <kết luận có nguồn; nếu chưa có, ghi chưa có kết luận>
- **Key uncertainty:** <điểm chưa chắc chắn quan trọng nhất>

## 02. Xác định vấn đề (Problem Definition)

*Mô tả vấn đề thực tế, không mô tả giải pháp trước. Người đọc phải biết vấn đề xảy ra ở đâu, ảnh hưởng đến ai và bằng chứng nào cho thấy nó tồn tại.*

| Trường | Nội dung |
|---|---|
| Problem statement | <điều kiện quan sát + hệ thống bị ảnh hưởng + bối cảnh> |
| Driver / pressure | <tác nhân tự nhiên hoặc nhân sinh> |
| Receptor | <dân cư, sinh cảnh, hạ tầng, hệ sinh thái> |
| Consequence | <hậu quả đo/quan sát được> |
| Baseline | <địa điểm, thời kỳ, trạng thái tham chiếu hoặc chưa xác định> |
| Decision relevance | <quyết định cần hỗ trợ> |

Trả lời: vấn đề ở đâu, khi nào, quy mô nào; bằng chứng nào xác nhận; nguyên nhân nào đã biết/đang giả thuyết; ai hưởng lợi và ai chịu tác động. Tránh từ định tính như “nghiêm trọng” nếu không có chỉ báo hoặc nguồn.

## 03. Ranh giới hệ thống (System Boundary)

*Ranh giới trả lời: nghiên cứu phần nào, trong khoảng thời gian nào và bỏ qua phần nào?*

| Dimension | Included | Excluded / external | Rationale |
|---|---|---|---|
| Spatial | <AOI, lưu vực, vùng, grid> | <ngoài ranh giới> | <lý do> |
| Temporal | <start/end, season, timestep> | <thang thời gian không mô phỏng> | <lý do> |
| Components | <stock, flow, actor, habitat> | <thành phần bỏ qua> | <lý do> |
| Decision | <can thiệp điều khiển được> | <driver ngoại sinh> | <lý do> |

- Context diagram: <đường dẫn sơ đồ>
- Boundary assumptions: <Assumption IDs trong T007>
- Boundary phải nhất quán với GIS extent, dữ liệu, GAMA model và nội dung Unity trình bày.

## 04. Cơ chế nhân quả (Causal Mechanism)

*Giải thích từng bước vì sao một nguyên nhân có thể dẫn đến kết quả. Không chỉ vẽ mũi tên; phải nêu quá trình trung gian và bằng chứng.*

Chuỗi tối thiểu: **Driver / pressure → transport/process → state change → exposure → impact**.

| Mã liên kết | Nguyên nhân | Quá trình trung gian | Kết quả | Loại bằng chứng | Điều kiện / độ trễ | Mức tin cậy và lý do |
|---|---|---|---|---|---|---|
| C-01 | <cause> | <cơ chế vật lý/hóa/sinh/xã hội> | <effect> | <T007 label> | <điều kiện/độ trễ> | <mức + lý do> |

- Causal diagram: <đường dẫn>
- Confounders/moderators: <yếu tố có thể làm đổi/cản quan hệ>
- Unestablished claims: <tương quan chưa đủ chứng minh nhân quả>

Mỗi mũi tên phải có cơ chế và nguồn hoặc nhãn ASSUMPTION. Không suy ra nhân quả chỉ từ hai biến cùng tăng/giảm.

## 05. Các biến mô tả trạng thái hệ thống (State Variables)

*Biến là đại lượng dùng để mô tả hoặc đo hệ thống, ví dụ nhiệt độ nước, lưu lượng hay nồng độ oxy. Mỗi biến phải nói rõ đo cái gì, ở đâu, lúc nào và bằng đơn vị nào.*

Dùng Variable ID ổn định, đồng bộ T009. Chỉ chọn biến cần thiết để trả lời câu hỏi.

| Mã biến | Tên biến | Định nghĩa đo lường | Vai trò | Đơn vị | Phạm vi không gian | Phạm vi thời gian | Khoảng hợp lệ / ràng buộc | Mã bằng chứng / nguồn |
|---|---|---|---|---|---|---|---|---|
| VAR-<WORLD>-001 | <name> | <đo cái gì, ở đâu, cách nào> | STATE / INPUT / OUTPUT / DRIVER / KPI | <unit> | point / reach / polygon / cell | instant / hourly / daily / timestep | <range> | <DATA/ASSUMPTION ID> |

Khai báo unit conversion, sign convention, CRS, axis order, resolution, timezone, timestep, null/nodata policy. Phân biệt concentration, load, stock và rate/flux. Không dùng tên chung như quality/value nếu chưa định nghĩa vận hành.

## 06. Danh mục dữ liệu (Data Inventory)

*Liệt kê dữ liệu cần dùng và dữ liệu hiện có. Có đường dẫn tải về chưa có nghĩa là dữ liệu đã dùng được.*

| Mã dữ liệu | Bộ dữ liệu / biến | Nhãn T007 | Nguồn / DOI / URL | Thời kỳ | Độ phân giải không gian / thời gian | Đơn vị / hệ tọa độ | Giấy phép | Xử lý / độ không chắc chắn | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|
| DATA-<WORLD>-001 | <name> | OBSERVED / MODEL_OUTPUT / DERIVED / ASSUMPTION / ILLUSTRATIVE | <source> | <period> | <resolution> | <unit/CRS> | <license> | <operations / uncertainty> | <verified/pending/unavailable> |

- Missing data register: <biến thiếu, proxy, tác động, owner>
- Quality checks: completeness, range, duplicates, temporal gaps, spatial alignment, units, CRS, provenance, checksum.
- Data readiness: NOT_READY / PARTIAL / READY_FOR_SPECIFIED_USE.

Tải file không đồng nghĩa dữ liệu sẵn sàng. Phải kiểm tra metadata, license, CRS, đơn vị, thời gian và chất lượng.

## 07. Mô tả mô hình (Model Specification)

*Mô tả mô hình sẽ tính toán điều gì, dựa trên quy tắc/phương trình nào và cần dữ liệu nào. Nếu mới có ý tưởng, ghi rõ là mô hình khái niệm.*

| Nội dung cần mô tả | Đặc tả |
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

## 08. Các phương án can thiệp (Intervention Catalogue)

*Liệt kê hành động có thể thay đổi hệ thống, cách chúng tác động và mặt trái có thể phát sinh.*

| Mã can thiệp | Hành động / chính sách | Biến hoặc quá trình mục tiêu | Cách tác động | Điều kiện cần | Lợi ích dự kiến | Tác dụng phụ / đánh đổi | Chi phí / tính khả thi | Bằng chứng |
|---|---|---|---|---|---|---|---|---|
| INT-<WORLD>-001 | <action> | <target> | <how it changes system> | <conditions> | <benefit> | <trade-offs> | <known/unknown> | <source/assumption> |

Nêu player-controllable parameters, exogenous drivers, baseline/intervention scenarios, yếu tố giữ cố định, điều kiện thất bại, độ trễ và khả năng chuyển rủi ro. Không mặc định can thiệp luôn hiệu quả.

## 09. Ai được lợi, ai chịu tác động? (Impact Distribution)

*Không chỉ tính tổng lợi ích. Cần chỉ ra lợi ích và chi phí rơi vào nhóm nào, ở đâu và khi nào.*

| Nhóm chịu tác động | Vị trí / quy mô | Lợi ích | Chi phí / thiệt hại | Khoảng thời gian | Vấn đề phân bổ | Bằng chứng |
|---|---|---|---|---|---|---|
| <group/ecosystem/infrastructure> | <where> | <benefit> | <harm/cost> | <short/long term> | <who bears it> | <source/uncertainty> |

Xem xét tác động trực tiếp/gián tiếp, thượng lưu/hạ lưu, hiện tại/tương lai, nhóm dễ bị tổn thương và tác động tích lũy. Không gộp mọi tác động thành một KPI che khuất bên chịu thiệt.

## 10. Liên kết giữa các thế giới (Cross-world Links)

*Mô tả thông tin một thế giới gửi cho thế giới khác: biến nào, đơn vị gì, cập nhật khi nào và bên nhận dùng ra sao.*

Tuân T010; không tự tạo variable ID hoặc unit khác T009.

| Mã liên kết | Thế giới gửi | Thế giới nhận | Biến / sự kiện truyền đi | Cơ chế | Đơn vị / ánh xạ không gian | Độ trễ / tần suất | Chiều tác động | Bằng chứng / trạng thái |
|---|---|---|---|---|---|---|---|---|
| XW-001 | <world> | <world> | <Variable ID> | <mechanism> | <unit + mapping> | <lag> | <positive/negative/conditional> | <source/proposed> |

Mỗi link phải có producer, consumer, semantics, unit, spatial/temporal mapping, update frequency, missing/stale behavior và schema version. Ý tưởng chưa triển khai phải ghi PROPOSED.

## 11. Kiểm tra, đối chiếu và rà soát (Validation & Review)

*Kiểm tra chương trình làm đúng điều đã mô tả không, rồi đối chiếu kết quả với dữ liệu/thực tế. Mô hình chạy được chưa chắc phản ánh đúng thực tế.*

| Mã kiểm tra | Loại kiểm tra | Cách làm / bộ dữ liệu | Tiêu chí đạt | Kết quả | Đường dẫn bằng chứng | Người rà soát / ngày |
|---|---|---|---|---|---|---|
| VAL-001 | DATA / UNIT / LOGIC / VERIFICATION / VALIDATION / EXPERT | <method> | <measurable criterion> | PASS / FAIL / NOT_RUN | <path> | <reviewer/date> |

Verification: code có đúng công thức, đơn vị, timestep, boundary và logic? Validation: mô hình có phù hợp dữ liệu/hiện tượng trong miền sử dụng? Ghi data độc lập, sai số, miền áp dụng và tiêu chí chấp nhận. Không ghi PASS nếu chưa chạy.

## 12. Giới hạn và câu hỏi chưa có lời giải (Limitations & Open Questions)

*Nêu điều chưa biết, dữ liệu còn thiếu và phạm vi không được phép ngoại suy kết luận.*

| Mã | Giới hạn / câu hỏi | Vì sao quan trọng | Cách xử lý hiện tại | Rủi ro | Việc tiếp theo / người phụ trách |
|---|---|---|---|---|---|
| OPEN-001 | <issue> | <impact> | <omit/proxy/assumption> | <risk> | <action> |

Nêu miền không được ngoại suy, quá trình chưa mô hình hóa, dữ liệu thiếu, uncertainty, độ phân giải, bias, giới hạn tính toán và giới hạn trình diễn.

## 13. Tài liệu tham khảo và lịch sử thay đổi (References & Change Log)

*Giúp người khác tìm lại nguồn của từng kết luận và biết hồ sơ đã thay đổi ra sao.*

### References
| Mã nguồn | Trích dẫn / tổ chức | Năm | DOI / URL | Dùng hỗ trợ nội dung nào | Ngày truy cập |
|---|---|---:|---|---|---|
| REF-001 | <bibliographic record> | <year> | <DOI/URL> | <claim/variable/model> | <YYYY-MM-DD> |

### Change log
| Phiên bản | Ngày | Người sửa | Thay đổi | Lý do / bằng chứng | Người duyệt |
|---|---|---|---|---|---|
| 1.0.0 | <date> | <name> | Initial dossier | <reason> | <pending/name> |

### Sign-off
- Scientific reviewer: <name / pending>
- Data/provenance reviewer: <name / pending>
- Model/integration reviewer: <name / pending>
- Approval: DRAFT / IN_REVIEW / APPROVED / REJECTED

---

## Nhãn bằng chứng (T007)
- **OBSERVED:** quan trắc/đo thực tế; phải có nguồn và phương pháp.
- **MODEL_OUTPUT:** đầu ra mô hình; ghi model/version/config.
- **DERIVED:** suy diễn từ nguồn khác; ghi lineage và phép biến đổi.
- **ASSUMPTION:** giả định chưa xác minh; ghi lý do, phạm vi và cách kiểm tra.
- **ILLUSTRATIVE:** giá trị dựng để demo; gắn nhãn cả trong UI và báo cáo.

Dossier approval và implementation status là hai trục riêng. Dossier APPROVED không có nghĩa model đã chạy hoặc validated.

## Checklist trước khi gửi hồ sơ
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
