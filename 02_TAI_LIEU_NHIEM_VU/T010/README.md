# T010 — Cross-world Protocol

**Version:** 0.1.1 | **Status:** SEMANTICALLY CROSS-REFERENCED / CAUSAL REVIEW REQUIRED

## Đầu ra
- T010_Cross_World_Interface_Specification.md: giao thức, lifecycle, unit/time/space mapping, provenance, uncertainty và failure behavior.
- T010_Interface_Contract_Schema.json: JSON Schema Draft 2020-12 cho hợp đồng thiết kế.
- T010_Contract_Template.json: mẫu hợp đồng.
- T010_Candidate_Link_Register.csv: danh sách liên kết và blocker.

## Ranh giới
T006 cung cấp cơ chế khoa học; T007 quản lý nguồn và provenance; T009 định nghĩa biến chuẩn; T010 xác định cách trao đổi; T110+ định nghĩa runtime message và adapter. T010 không tự cấp quyền kết nối và không thay thế domain review.

## Trạng thái ban đầu
Chỉ giữ một candidate TERRA → AQUA cho sediment transfer vì T010 task brief nêu ví dụ này. Link vẫn PROPOSED: T009 chưa có biến nhận sediment load ở AQUA, chưa xác nhận mission có sediment transport, chưa có mapping outlet/reach/time. Không được gửi sediment load vào discharge, water level hoặc microplastic concentration.

Các liên kết khác từ PR #11 chỉ là giả thuyết; chưa đưa vào register nếu chưa có mission-specific causal evidence và cặp biến T009 tương thích.

## Acceptance
- [ ] Producer/consumer variables đều tồn tại trong T009.
- [ ] Causal mechanism truy ngược về mission và T006.
- [ ] Units/quantity kinds/sign convention tương thích.
- [ ] Temporal support, interval, timezone/calendar, aggregation và lag rõ.
- [ ] Spatial support, CRS, geometry mapping và resolution rõ.
- [ ] Provenance/uncertainty được giữ lại.
- [ ] Failure behavior deterministic.
- [ ] Schema và positive/negative test vectors có.
- [ ] Domain reviewer và owner sign-off.
- [ ] Runtime adapter và integration test nghiệm thu riêng.

**Kết quả hiện tại:** Có baseline tài liệu và schema thiết kế; chưa có link nào APPROVED, IMPLEMENTED hoặc VERIFIED.
