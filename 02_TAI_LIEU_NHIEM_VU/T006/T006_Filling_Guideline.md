# T006 — Hướng dẫn xây dựng World Scientific Dossier

| Thông tin | Giá trị |
|---|---|
| Document ID | T006-GUIDE |
| Version | 1.0.0 |
| Audience | Researcher, GAMA modeler, GIS/data specialist, Unity/integration, reviewer |
| Dependencies | T001–T005, T007–T010 |

## 1. Mục tiêu và cách dùng tài liệu

Nếu bạn mới tham gia dự án, hãy nhớ: dossier là **hồ sơ giải thích một vấn đề bằng bằng chứng**, không phải bài giới thiệu thế giới hay bản mô tả ý tưởng VR. Bạn cần trả lời lần lượt: vấn đề gì, ở đâu, vì sao xảy ra, đo bằng gì, dữ liệu từ đâu, mô hình làm gì và giải pháp có đánh đổi gì.

World Scientific Dossier là đặc tả khoa học có thể truy vết từ vấn đề → cơ chế → biến → dữ liệu → mô hình → can thiệp → tác động → bằng chứng. Đây không phải bài giới thiệu thế giới, kịch bản truyện, asset list hay báo cáo kết quả mô phỏng.

**Thứ tự thực hiện:** (1) câu hỏi hẹp; (2) boundary; (3) causal mechanism; (4) biến tối thiểu; (5) dữ liệu và lỗ hổng; (6) model class theo T003; (7) can thiệp và stakeholder; (8) cross-world links; (9) validation plan và limitations; (10) review.

Không bắt đầu bằng cách chọn GAMA hoặc dựng Unity scene rồi tìm vấn đề khoa học để hợp thức hóa.

## 2. Viết câu hỏi nghiên cứu (Research Question)

Nói đơn giản: câu hỏi phải đủ hẹp để biết cần thu thập dữ liệu gì và kết quả nào có thể trả lời nó.

Câu hỏi cần xác định:
- System: hệ thống được nghiên cứu.
- Driver/intervention: tác nhân hoặc quyết định.
- Outcome: kết quả quan sát/định lượng.
- Boundary: địa điểm, quy mô, thời gian.
- Decision use: câu trả lời hỗ trợ lựa chọn nào.

Mẫu: “Trong [boundary], [driver/intervention] ảnh hưởng thế nào đến [outcome] thông qua [mechanism], và tác động khác nhau ra sao giữa [receptors]?”

Câu hỏi quá rộng như “làm thế nào cứu môi trường?” không thể kiểm tra. Không chọn outcome chỉ vì có hiệu ứng hình ảnh đẹp.

## 3. Xác định ranh giới nghiên cứu (System Boundary) trước khi chọn biến

Ranh giới giống như vạch khung quanh phần hệ thống mà nhóm quyết định xem xét. Phần ngoài khung có thể trở thành đầu vào hoặc giới hạn của kết luận.

Ghi rõ vùng được mô hình hóa, vùng ngoài, đầu vào/đầu ra đi qua boundary, điều kiện biên, thang thời gian và quy mô không gian. Boundary phải tương thích với GIS extent, dữ liệu, GAMA và scene Unity. Nếu mô hình chỉ bao phủ một đoạn sông, không ngoại suy kết luận cho cả lưu vực khi chưa xét các nhánh và nguồn ngoài boundary.

## 4. Cơ chế nhân quả (Causal Mechanism): giải thích quá trình, không chỉ nêu tương quan

Hai đại lượng cùng tăng chưa chứng minh cái này gây ra cái kia. Cần chỉ ra quá trình trung gian và xem xét yếu tố khác.

Với mỗi causal link, trả lời:
1. Biến/nguyên nhân nào thay đổi?
2. Quá trình vật lý, hóa học, sinh học hoặc xã hội nào truyền tác động?
3. Biến trung gian nào thay đổi?
4. Điều kiện nào làm tác động mạnh/yếu hoặc đổi chiều?
5. Độ trễ và quy mô không gian là gì?
6. Nguồn nào hỗ trợ mối liên hệ?

Phân biệt **mechanism**, **correlation**, **causal claim** và **hypothesis**. Mũi tên trên sơ đồ chưa chứng minh nhân quả. Với feedback loop, thể hiện loop riêng; không ép hệ động thành DAG giả tạo.

## 5. Chọn biến và quy ước đo

Biến là đại lượng giúp mô tả hệ thống. Mỗi biến phải có định nghĩa đủ rõ để hai người khác nhau hiểu và đo cùng một ý nghĩa.

### 5.1. Vai trò của từng loại biến

- **Driver (tác nhân thúc đẩy):** yếu tố làm hệ thống thay đổi.
- **Input (đầu vào):** dữ liệu/cấu hình đưa vào mô hình.
- **State (trạng thái):** tình trạng hiện tại của hệ thống.
- **Parameter (tham số):** giá trị quy định cách mô hình hoạt động.
- **Output (đầu ra):** kết quả mô hình tạo ra.
- **KPI (chỉ số đánh giá):** con số dùng để so sánh kết quả.


- Driver: tác nhân ngoại sinh/áp lực.
- Input: dữ liệu hoặc cấu hình đầu vào.
- State: trạng thái nội tại cập nhật theo thời gian.
- Parameter: hệ số/hằng số cấu hình.
- Output: kết quả mô hình.
- KPI: chỉ số đánh giá, có thể tính từ nhiều biến.

### 5.2. Metadata bắt buộc
Variable ID ổn định; machine name/display name; operational definition; unit; sign convention; spatial support; temporal support; valid range; null/nodata policy; evidence/data ID; owner; version.

Không so sánh hai biến cùng tên nếu khác đơn vị, dạng hóa học, vị trí lấy mẫu hoặc phương pháp đo.

### 5.3. Phân biệt nồng độ, tải lượng, lượng tích trữ và tốc độ

Bốn khái niệm này không thể thay thế cho nhau:
- Concentration: lượng chất trên thể tích (ví dụ mg/L).
- Load: khối lượng truyền qua một mặt cắt trên thời gian (ví dụ kg/day).
- Stock: lượng đang tích trữ trong hệ (ví dụ kg).
- Rate/flux: tốc độ biến đổi hoặc dòng truyền; phải định nghĩa mẫu số và diện tích nếu có.

Không thay concentration bằng load. Load từ concentration × volumetric flow chỉ hợp lệ khi đơn vị và thời điểm đo được đồng bộ; ghi rõ phép đổi đơn vị, cách nội suy và sai số.

## 6. Nguồn gốc dữ liệu (Data Provenance) và độ không chắc chắn (Uncertainty)

Người đọc phải lần ngược được một con số về nguồn dữ liệu, phép xử lý hoặc giả định đã tạo ra nó.

Áp dụng T007:
- OBSERVED — quan trắc thực tế.
- MODEL_OUTPUT — đầu ra mô hình.
- DERIVED — suy diễn/biến đổi.
- ASSUMPTION — giả định chưa xác minh.
- ILLUSTRATIVE — giá trị dựng demo.

Ghi nguồn gốc, tác giả/tổ chức, năm, DOI/URL, ngày tải, license, khu vực, CRS, resolution, timestep, unit, phương pháp, xử lý, missing/nodata, uncertainty, version, checksum và nơi sử dụng. Một dataset có thể có nhiều loại trường; phân loại ở cấp biến/cột khi cần.

Phân biệt measurement, sampling, parameter, structural, scenario uncertainty và tính đại diện không gian/thời gian. Nếu nguồn không công bố sai số, ghi “not reported”; không tự bịa ±5%.

“Truy cập công khai” không đồng nghĩa được phép tái phân phối. License chưa rõ phải pending review trước phát hành.

## 7. Chọn cấp độ mô hình theo T003

Không phải mô hình càng phức tạp càng tốt. Chọn mức đơn giản nhất vẫn trả lời được câu hỏi và có thể kiểm tra.

| Level | Khi dùng | Đầu ra | Không được tuyên bố |
|---|---|---|---|
| Research / conceptual | Cơ chế có tài liệu nhưng thiếu data/phương trình | Causal diagram, variable list, assumptions | Model đã chạy |
| Input–output / lookup | Prototype cần biểu diễn mapping đơn giản có nguồn | Mapping, range, provenance | Process-based simulation |
| Rule-based / agent-based | Interaction/agent rules là trọng tâm | Agent types, state, rules, tests | Dự báo thực tế nếu chưa validation |
| Quantitative process | Có cơ chế, phương trình, data, boundary và calibration/validation plan | Equations, parameters, tests | Ngoại suy ngoài domain |
| Integrated prototype | Chứng minh luồng GAMA–Gateway–Unity | Adapter/schema, run log, scene evidence, tests | Tích hợp = scientific validation |

Chọn cấp thấp nhất đủ trả lời câu hỏi. Mô hình phức tạp hơn không mặc nhiên tốt hơn nếu data và validation không theo kịp.

## 8. Thiết kế phương án can thiệp và kịch bản

Baseline là tình huống tham chiếu. Scenario là tình huống giả định có điều kiện rõ. Intervention là hành động chủ động làm thay đổi hệ thống.

Mỗi intervention cần target variables, valid range, mechanism, preconditions, factors held constant, expected outcomes, side effects, cost, delay, reversibility và affected groups.

Tối thiểu định nghĩa:
- Baseline: trạng thái tham chiếu được mô tả rõ.
- Intervention: thay đổi biến/parameter nào, bao nhiêu và vì sao.
- Sensitivity (nếu khả thi): kiểm tra kết luận có phụ thuộc mạnh vào giả định/parameter không.

Không đổi nhiều yếu tố cùng lúc rồi gán toàn bộ khác biệt cho một can thiệp.

## 9. Phân biệt kiểm tra chương trình, đối chiếu thực tế và rà soát

- **Verification (kiểm tra triển khai):** chương trình có làm đúng đặc tả không?
- **Validation (đối chiếu thực tế):** mô hình có phù hợp dữ liệu/hiện tượng thực tế trong phạm vi dùng không?
- **Calibration (hiệu chỉnh):** điều chỉnh tham số bằng bộ dữ liệu hiệu chỉnh.
- **Sensitivity analysis (phân tích độ nhạy):** xem kết quả đổi thế nào khi đầu vào/tham số thay đổi.
- **Expert review (rà soát chuyên gia):** người có chuyên môn đánh giá cơ chế, giả định và giới hạn.

- **Verification:** code có thực hiện đúng đặc tả, đơn vị, logic và thuật toán?
- **Validation:** mô hình có phù hợp quan sát/dữ liệu trong miền sử dụng?
- **Calibration:** điều chỉnh tham số trên calibration data; không dùng test độc lập để vừa fit vừa tuyên bố validation.
- **Sensitivity analysis:** đầu ra đổi thế nào khi input/parameter đổi?
- **Expert review:** chuyên gia đánh giá cơ chế, boundary, phạm vi; ghi vai trò, ngày và nhận xét.

Checklist tối thiểu: unit/dimensional consistency; range/boundary; mass/energy balance nếu áp dụng; expected-direction tests chỉ khi cơ chế hỗ trợ; reproducibility (seed/config/version); comparison with independent observations; missing-data/failure behavior.

Nếu chưa có validation data, ghi NOT VALIDATED và lập kế hoạch. “Kết quả nhìn hợp lý” không thay thế validation.

## 10. Quy ước trao đổi dữ liệu giữa các thế giới (Cross-world Contract)

Mọi link phải đăng ký T010 và thống nhất:
- producer/consumer;
- variable ID và semantics;
- unit, sign, aggregation;
- CRS/spatial mapping;
- timestamp, timestep, lag, frequency;
- missing/stale value behavior;
- uncertainty/provenance;
- schema version/compatibility.

Ví dụ “AQUA ảnh hưởng GAIA” là quá mơ hồ. Cần nêu biến nào được truyền, từ vùng nào đến receptor nào, qua cơ chế nào, đơn vị và độ trễ nào. Link chưa được duyệt phải là PROPOSED.

## 11. Chuyển hồ sơ khoa học thành phần việc của GAMA, GIS và Unity

| Dossier item | GAMA | GIS/data | Unity/VR |
|---|---|---|---|
| Boundary | Experiment extent | AOI, CRS, raster/vector | Scene origin, visible extent |
| Variables | Agent/global attributes, parameters | Dataset fields, units | UI labels, legend, tooltip |
| Mechanism | Actions, equations, schedule | Spatial relations/network | Visual explanation, không tính lại khoa học |
| Intervention | Actions/parameters | Intervention geometry | Player controls mapped to valid commands |
| Outputs | State, events, KPI | Output layers/time series | Visualization |
| Evidence | Run logs/config/seed | Provenance/manifests | Build/test capture |

Theo baseline kiến trúc T004, GAMA là authoritative simulation state khi mô hình đó được cấu hình như vậy; Unity hiển thị và gửi command hợp lệ, không âm thầm tính lại cùng biến bằng logic riêng.

## 12. Quy tắc viết và phát hành

- Ưu tiên SI units; nếu dùng đơn vị khác, ghi conversion.
- Ngày ISO 8601; timestamp có timezone.
- Stable IDs không đổi khi đổi display name.
- Hình có caption, source, date và evidence label.
- Mọi con số có source, formula hoặc ASSUMPTION/ILLUSTRATIVE label.
- Không dùng “proven”, “accurate”, “validated”, “real-time” nếu thiếu tiêu chí/bằng chứng.
- SemVer: MAJOR đổi boundary/meaning; MINOR thêm cơ chế/biến; PATCH sửa metadata/diễn đạt không đổi semantics.
- Review khoa học/dữ liệu và model/integration; ghi rõ vai trò kể cả khi một người kiêm nhiệm.

## 13. Khi nào hồ sơ sẵn sàng và khi nào được xem là hoàn tất?

**Ready for review:** đủ 13 mục; question/boundary cụ thể; causal chain; variable table; data inventory; model class; intervention; cross-world links; open issues.

**Approved dossier:** nhất quán T001–T004; provenance theo T007; variables theo T009; links theo T010; claims có source/evidence label; có reviewer và resolution log; limitations công khai.

**Không thuộc Done T006:** GAMA chạy, Unity integration, đủ data, 8 dossiers hoàn chỉnh hoặc scientific validation. Đây là deliverables của các task downstream.
