# T110 — World JSON Schema

**Status:** SCHEMA BASELINE IMPLEMENTED / RUNTIME ADAPTERS NOT IMPLEMENTED

## 1. Yêu cầu
T110 tạo JSON Schema cho World State, domain event, intervention request/result, cross-world message, session/handshake/control và error response. Mỗi message có version, required fields, types, units/semantic references và validation rules.

## 2. Deliverables
- `schemas/common-envelope.schema.json`
- `schemas/world-state.schema.json`
- `schemas/domain-event.schema.json`
- `schemas/intervention.schema.json`
- `schemas/cross-world-message.schema.json`
- `schemas/session-control.schema.json`
- `schemas/error-response.schema.json`
- `T110_SCHEMA_CATALOG.md`
- `validate_t110_schemas.py`, `test_t110_schemas.py`, `requirements.txt`

## 3. Quy tắc thiết kế
1. JSON Schema Draft 2020-12.
2. Mỗi message phân biệt simulation clock với wall-clock timestamp.
3. World State variable record tham chiếu canonical T009 variable ID, unit, temporal/spatial support, evidence/provenance, uncertainty và quality.
4. Null không phải zero; null value bắt buộc có missing_reason.
5. Cross-world payload phải mang T010 link ID/version, producer/consumer, variable ID, unit, temporal/spatial mapping và provenance.
6. Schema chỉ xác nhận cấu trúc; runtime policy vẫn phải kiểm tra T009 status, T010 approval, đơn vị, miền giá trị và quyền điều khiển.

## 4. Kiểm chứng
CI chạy Draft 2020-12 schema checks, kiểm tra local references và positive/negative fixtures. Lệnh local xem trong T110_SCHEMA_CATALOG.md.

## 5. Ranh giới nghiệm thu
**Đã có:** machine-readable schema baseline và automated structural tests.  
**Chưa có:** T111–T113 adapters, kết nối GAMA/WebPlatform/Unity thật, security/performance/recovery test, scientific/domain sign-off. Không coi T110 schema PASS là runtime integration PASS.
