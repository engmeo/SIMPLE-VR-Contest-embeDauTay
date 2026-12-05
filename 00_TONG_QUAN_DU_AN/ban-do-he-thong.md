# Bản đồ hệ thống

## Luồng chức năng mục tiêu

```mermaid
flowchart LR
  A[Scientific data & GIS] --> B[GAMA / GAML simulation]
  B <--> C[Integration & data exchange]
  C <--> D[Unity + SIMPLE Plugin]
  D <--> E[XR / VR experience]
  F[ORION AI Guide] -. contextual guidance .-> D
  B --> G[Cross-world causal analysis]
  G --> C
```

## Mô tả lớp
| Lớp | Trách nhiệm | Cần kiểm chứng |
|---|---|---|
| Scientific data/GIS | Nguồn dữ liệu, CRS, raster/vector | Nguồn, giấy phép, độ phân giải, thời điểm |
| GAMA/GAML | Tác nhân, quy tắc, thời gian, mô phỏng | Đơn vị, giả định, hiệu chỉnh và validation |
| Integration | Chuyển trạng thái/sự kiện | Schema, giao thức, tần suất, lỗi và đồng bộ |
| Unity/SIMPLE | 3D, game logic, hiển thị và tương tác | API/plugin compatibility, lifecycle |
| XR/VR | Nhập vai và input/output | Thiết bị mục tiêu, hiệu năng, comfort |
| ORION | Hướng dẫn theo ngữ cảnh | Nguồn tri thức, quyền hạn, an toàn, latency |

## Nguyên tắc kiến trúc
1. Mỗi luồng dữ liệu phải có schema và đơn vị rõ ràng.
2. Tách trạng thái mô phỏng khỏi cách hiển thị trong Unity.
3. Có version cho schema và ghi lại provenance của dữ liệu.
4. Ghi rõ cơ chế xử lý lỗi, mất kết nối và dữ liệu stale.
5. Không chốt giao thức tích hợp trước khi có prototype kiểm chứng.
