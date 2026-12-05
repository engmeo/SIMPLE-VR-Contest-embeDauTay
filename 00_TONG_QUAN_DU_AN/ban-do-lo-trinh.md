# Bản đồ điều hướng lộ trình

Sơ đồ dưới đây thể hiện luồng phụ thuộc chính. Chọn liên kết ở danh sách bên dưới để mở hồ sơ từng giai đoạn.

```mermaid
flowchart TD
  P1["01 · Khóa thiết kế"] --> P2["02 · Làm chủ GAMA"]
  P1 --> P3["03 · Dữ liệu GIS"]
  P2 --> P4["04 · Prototype AQUA"]
  P3 --> P4
  P4 --> P5["05 · GAMA ↔ Unity/SIMPLE"]
  P5 --> P6["06 · Môi trường VR"]
  P6 --> P7["07 · Mở rộng 7 thế giới"]
  P7 --> P8["08 · Tích hợp liên thế giới"]
  P8 --> P9["09 · Kiểm thử & bàn giao"]
```

## Mở hồ sơ giai đoạn

1. [GĐ01 — Khóa thiết kế dự án](../01_CAC_GIAI_DOAN/GIAI_DOAN_01_KHOA_THIET_KE/README.md) · T004–T011
2. [GĐ02 — Làm chủ GAMA/GAML](../01_CAC_GIAI_DOAN/GIAI_DOAN_02_LAM_CHU_GAMA/README.md) · T083–T088
3. [GĐ03 — Dữ liệu không gian GIS](../01_CAC_GIAI_DOAN/GIAI_DOAN_03_DU_LIEU_KHONG_GIAN_GIS/README.md) · T094, T099, T095–T100
4. [GĐ04 — Thế giới mẫu AQUA](../01_CAC_GIAI_DOAN/GIAI_DOAN_04_THE_GIOI_AQUA/README.md) · T013–T024
5. [GĐ05 — Kết nối GAMA–Unity/SIMPLE](../01_CAC_GIAI_DOAN/GIAI_DOAN_05_KET_NOI_GAMA_UNITY/README.md) · T091–T093, T110–T113
6. [GĐ06 — Hoàn thiện môi trường VR](../01_CAC_GIAI_DOAN/GIAI_DOAN_06_MOI_TRUONG_VR/README.md) · T101–T109
7. [GĐ07 — Mở rộng 7 thế giới](../01_CAC_GIAI_DOAN/GIAI_DOAN_07_MO_RONG_7_THE_GIOI/README.md) · T025–T082
8. [GĐ08 — Tích hợp liên thế giới](../01_CAC_GIAI_DOAN/GIAI_DOAN_08_TICH_HOP_LIEN_THE_GIOI/README.md) · T118–T128
9. [GĐ09 — Kiểm thử và bàn giao](../01_CAC_GIAI_DOAN/GIAI_DOAN_09_KIEM_THU_BAN_GIAO/README.md) · T114–T117

## Task reports và deliverables

- [Danh mục nhiệm vụ](../05_QUAN_LY_DU_AN/danh-muc-nhiem-vu.md) là nguồn điều hướng theo Task ID.
- [Mẫu báo cáo nhiệm vụ](../02_TAI_LIEU_NHIEM_VU/_TEMPLATE/bao-cao-nhiem-vu.md) dùng để tạo từng báo cáo.
- Mỗi task report sẽ liên kết tới deliverable, bằng chứng, commit và tiêu chí nghiệm thu tương ứng.

**Lưu ý về tính đầy đủ:** chưa tạo hàng loạt thư mục T004–T128 vì cần đối chiếu danh mục 128 nhiệm vụ gốc để không tạo nhầm ID hoặc bỏ sót task. Khi danh mục nguồn được đồng bộ, có thể sinh chính xác các trang báo cáo và liên kết tương ứng.
