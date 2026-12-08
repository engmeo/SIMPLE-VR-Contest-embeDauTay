# Kiến trúc tích hợp

## Baseline runtime GAMA–Unity

- [ARCH-INT-GU-001 — Kiến trúc tích hợp runtime GAMA–Unity](ARCH_GAMA_UNITY_RUNTIME_INTEGRATION.md)

Tài liệu trên chốt baseline cho state ownership, Unity command catalog, GAMA output contract, Gateway, message schema, simulation clock, reconnect/recovery, GIS/CRS transform, security, observability, folder placement, test plan và Definition of Done.

**Trạng thái:** BASELINE ĐỀ XUẤT — chưa được coi là đã triển khai hoặc VERIFIED. Mọi thay đổi giao thức/ownership phải được ghi thành Architecture Decision Record (ADR) và cập nhật schema/test tương ứng.

## Quy tắc

- Producer/consumer và state ownership phải được chỉ rõ.
- Mọi message phải có version, session, tick/sequence và correlation khi phù hợp.
- Unity không được tự sửa authoritative simulation state.
- Gateway–GAMA connection phải độc lập với Unity client connection.
- Reconnect, replay, snapshot và recovery phải có test.
- Mọi dữ liệu không gian phải có CRS, units, transform và origin metadata.
