# T009 — World State Data Dictionary

**Version:** 0.1.0 | **Status:** DRAFT / DOMAIN REVIEW REQUIRED

## Mục tiêu và ranh giới

T009 tạo từ điển biến chuẩn cho input, state và output của các World Module. Mỗi biến có ID/tên duy nhất, định nghĩa, kiểu dữ liệu, đơn vị, quantity kind, miền giá trị hoặc điều kiện kiểm tra, temporal/spatial semantics và update cadence.

T009 không tạo phương trình khoa học, không xác nhận dữ liệu/model đã đúng, không chọn prototype, và không tự cấp quyền trao đổi biến giữa các world. T010 chịu trách nhiệm producer/consumer, causal mapping, unit conversion, spatial mapping và time alignment. T110 chịu trách nhiệm JSON Schema runtime cho state/event/intervention/cross-world payload.

## Thứ bậc nguồn

1. Concept Note: chủ đề world, gameplay, can thiệp, simulation feedback, world-state update và Impact Passport.
2. Team Task Breakdown: yêu cầu và tiêu chí nghiệm thu T009.
3. T007: evidence class, provenance, assumption, uncertainty, missing-data semantics.
4. T006: candidate domain variables, subject to scope/domain review.
5. Dataset candidates ở T007 chưa phải dataset đã được phê duyệt.

**Scope correction cần theo dõi:** Concept Note định nghĩa INFERNO — THE CHANGING CLIMATE: climate change, temperature, drought, melting ice và long-term climate scenarios. PR #11's merged INFERNO dossier lại mô tả wildfire/fire spread. Từ điển này theo Concept Note; không dùng wildfire variables làm canonical INFERNO variables. Dossier cần correction có tracking riêng.

OMEGA dossier tự ghi municipal solid waste/MFA baseline là scope-review-required; các biến OMEGA ở đây chỉ là đề xuất.

## Quy ước

- variable_id: ID bất biến dạng WORLD.DOMAIN.CONCEPT, ví dụ AQUA.WATER.DISCHARGE.
- variable_name: lowercase snake_case, world-prefixed, ví dụ aqua_discharge.
- semantic_role: INPUT, STATE, OUTPUT. Một biến có thể có nhiều role trong các model context khác nhau.
- quantity_kind: phân biệt state, concentration, mass, mass_rate, volume, volume_rate, depth, area, temperature, temperature_difference, fraction, index, count, category, energy và power.
- Không gộp concentration/load/stock/flow/rate/cumulative total/index.
- Không tự đặt numeric range nếu nguồn/định nghĩa không hỗ trợ.
- Update frequency là cadence của model/application, không nhất thiết là tần suất đo của dataset.
- Spatial support phải nêu rõ station/point, reach/line, catchment/polygon, raster cell/grid, facility, network segment hoặc region.
- Temporal support phải nêu instant, interval mean/sum, event total, period statistic hoặc climate/scenario period.

## Missing, provenance và uncertainty

Dùng T007 evidence classes: OBSERVED, MODEL_OUTPUT, DERIVED, ASSUMPTION, ILLUSTRATIVE. Mỗi giá trị thực tế vẫn cần Data ID/Assumption ID riêng. NOT_REPORTED = nguồn không báo cáo; NOT_ASSESSED = nhóm chưa đánh giá; NOT_APPLICABLE = không áp dụng; blank = chưa nhập. Null phải có missing_reason; zero là giá trị thực, không phải sentinel.

## Bộ bàn giao

- T009_World_State_Data_Dictionary.csv — canonical variable registry.
- T009_Dictionary_Record_Schema.json — JSON Schema kiểm tra một dictionary record, không phải runtime World State schema.
- T009_World_State_Envelope.md — semantic envelope và ranh giới trách nhiệm T007/T009/T010/T110.
- T009_Variable_Entry_Template.csv — mẫu thêm biến mới.

## Acceptance checklist

- [ ] Mỗi biến có ID/tên duy nhất.
- [ ] Có definition, type, unit, quantity kind, role.
- [ ] Có range hoặc validation rule; unknown không bị bịa.
- [ ] Có spatial/temporal semantics và update cadence.
- [ ] Có missing/evidence/provenance/uncertainty semantics theo T007.
- [ ] Tên/ý nghĩa không xung đột; có version/deprecation policy.
- [ ] Domain owners review, đặc biệt INFERNO và OMEGA.
- [ ] T010 chỉ map causal links đã có căn cứ.
- [ ] T110 tạo runtime schemas và validation tests.

**Status note:** Các biến trong CSV hiện là PROPOSED, chưa được domain expert sign-off, chưa có selected dataset IDs, chưa xác nhận calibration/validation. Danh mục bao phủ 8 world để phục vụ architecture, không đồng nghĩa prototype phải triển khai đủ 8 world.

**Next task theo lộ trình: T010 — Cross-world Interface Specification.**
