# T009 — World State Data Dictionary

**Version:** 0.1.1 | **Status:** DRAFT / DOMAIN REVIEW REQUIRED

## Mục tiêu và ranh giới
T009 tạo từ điển biến chuẩn cho input, state và output của các World Module. Mỗi biến có ID/tên duy nhất, định nghĩa, kiểu dữ liệu, đơn vị, quantity kind, miền giá trị hoặc điều kiện kiểm tra, temporal/spatial semantics và update cadence.

T009 không tạo phương trình khoa học, không xác nhận dữ liệu/model đã đúng, không chọn prototype, và không tự cấp quyền trao đổi biến giữa các world. T010 chịu trách nhiệm producer/consumer, causal mapping, unit conversion, spatial mapping và time alignment. T110 chịu trách nhiệm JSON Schema runtime cho state/event/intervention/cross-world payload.

## Thứ bậc nguồn
1. Concept Note: chủ đề world, gameplay, can thiệp, simulation feedback, world-state update và Impact Passport.
2. Team Task Breakdown: yêu cầu và tiêu chí nghiệm thu T009.
3. T007: evidence class, provenance, assumption, uncertainty, missing-data semantics.
4. T006: candidate domain variables, subject to scope/domain review.
5. Dataset candidates ở T007 chưa phải dataset đã được phê duyệt.

**Scope alignment:** INFERNO follows THE CHANGING CLIMATE in the Concept Note (climate change, temperature, drought, ice melt and long-term climate scenarios). The corrective T006 dossier is in PR #14. The dictionary does not use wildfire variables as canonical INFERNO variables.

OMEGA scope remains provisional; current OMEGA variables are proposals pending owner sign-off.

## TERRA → AQUA sediment interface candidate
AQUA.SEDIMENT.RECEIVED_MASS is a proposed receiving-boundary event/period mass (t), paired only as a candidate with TERRA.SEDIMENT.OUTLET_LOAD (t per matching event/period). It is deliberately not a concentration, turbidity, water discharge, water level or microplastic measurement. The variable exists to make the interface typed and traceable; its presence does not prove the Concept Note mission includes sediment transport, nor approve routing, retention or implementation. Both variables remain PROPOSED.

## Quy ước
- variable_id: ID bất biến dạng WORLD.DOMAIN.CONCEPT.
- variable_name: lowercase snake_case, world-prefixed.
- semantic_role: INPUT, STATE, OUTPUT. Multiple roles are allowed only when justified by model context.
- quantity_kind distinguishes state, concentration, mass, mass_rate, volume, volume_rate, depth, area, temperature, temperature_difference, fraction, index, count, category, energy and power.
- Never merge concentration/load/stock/flow/rate/cumulative total/index.
- Do not invent numeric ranges when the source/definition does not support them.
- Update frequency is the model/application cadence, not necessarily the measurement cadence of a source dataset.
- Spatial support must identify station/point, reach/line, catchment/polygon, raster cell/grid, facility, network segment or region.
- Temporal support must identify instant, interval mean/sum, event total, period statistic or climate/scenario period.

## Missing, provenance and uncertainty
T007 evidence classes: OBSERVED, MODEL_OUTPUT, DERIVED, ASSUMPTION, ILLUSTRATIVE. Every actual value still needs a Data ID or Assumption ID. NOT_REPORTED means the source does not report it; NOT_ASSESSED means the team has not assessed it; NOT_APPLICABLE means it does not apply; blank means not entered. Runtime null requires missing_reason; zero is a real value, not a missing sentinel.

## CSV and JSON Schema normalization
The CSV is the authoring format. Empty allowed_min/allowed_max/source_data_ids cells mean “not specified”. Before validating a row as JSON against T009_Dictionary_Record_Schema.json, convert blank optional numeric bounds to JSON null and blank optional identifiers to null; do not pass empty strings for numeric/null fields. The JSON Schema validates one normalized dictionary record, not the CSV file directly and not runtime World State messages.

## Deliverables
- T009_World_State_Data_Dictionary.csv — canonical variable registry.
- T009_Dictionary_Record_Schema.json — JSON Schema for one normalized dictionary record.
- T009_World_State_Envelope.md — semantic envelope and responsibility split T007/T009/T010/T110.
- T009_Variable_Entry_Template.csv — entry template.
- validate_t009_dictionary.py and tests — structural validation only.

## Acceptance checklist
- [ ] Each variable has unique ID/name.
- [ ] Definition, type, unit, quantity kind and role are explicit.
- [ ] Range or validation rule exists; unknown values are not invented.
- [ ] Spatial/temporal semantics and update cadence exist.
- [ ] Missing/evidence/provenance/uncertainty semantics follow T007.
- [ ] Names/meanings do not conflict; version/deprecation policy exists.
- [ ] Domain owners review, especially INFERNO and OMEGA.
- [ ] T010 maps only causally supported links.
- [ ] T110 creates runtime schemas and validation tests.

**Status:** All current dictionary records are PROPOSED (24 records, including one conditional AQUA sediment-interface endpoint). Domain expert sign-off, selected dataset IDs, calibration and validation remain pending. Eight-world coverage is for architecture and does not imply eight playable worlds in the first prototype.

**Next task:** T010 — Cross-world Interface Specification.
