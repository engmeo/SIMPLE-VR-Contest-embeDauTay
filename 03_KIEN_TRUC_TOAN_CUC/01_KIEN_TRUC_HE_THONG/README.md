# Kiến trúc hệ thống

Ghi lại component, trách nhiệm, ranh giới, dependency, runtime và failure mode.

| Component | Trách nhiệm | Trạng thái |
|---|---|---|
| GAMA/GAML | Agent-based simulation; authoritative simulation state and clock | Baseline ownership đã được định nghĩa; model adapter cần triển khai |
| GIS/data pipeline | Chuẩn hóa dữ liệu không gian, CRS, dataset manifest | Quy tắc WWCRS/Unity local transform đã được định nghĩa; cần kiểm thử dữ liệu thật |
| Integration Gateway | Session orchestration, command validation, event/state stream, reconnect/recovery | Baseline kiến trúc đã được định nghĩa; chưa có implementation được xác minh |
| Unity/SIMPLE | 3D/VR client, input, UI, presentation và interpolation | Client contract đã được định nghĩa; cần pilot scene |
| XR/VR | Trải nghiệm nhập vai, interaction và comfort | Cần kiểm thử thiết bị |
| ORION | AI Guide | Định hướng, cần xác nhận scope |

## Runtime integration

Xem [ARCH-INT-GU-001 — Kiến trúc tích hợp runtime GAMA–Unity](../03_KIEN_TRUC_TICH_HOP/ARCH_GAMA_UNITY_RUNTIME_INTEGRATION.md) để biết state ownership, component boundaries, command/data contracts, clock, recovery và GIS transform.

**Lưu ý trạng thái:** tài liệu kiến trúc không phải bằng chứng hệ thống đã chạy. Chỉ chuyển thành VERIFIED sau khi có end-to-end pilot, test report, recovery test và spatial validation.
