# T065 — Climate Forcing Interface

## 1. Thông tin và yêu cầu gốc
| Nhóm | INFERNO – Khí hậu & rủi ro |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Climate Forcing Interface |

**Mô tả gốc:** Xác định biến khí hậu nào được truyền sang AQUA, TERRA, GAIA, NOVA và ENERGIA. Quy định cách tổng hợp không gian, thời gian và chuyển đổi đơn vị.

**Nghiệm thu gốc:** Có variable mapping, units, spatial/temporal aggregation và quy tắc xử lý dữ liệu thiếu. Các thế giới nhận đúng biến và đúng thời điểm.

## 2. Mục tiêu
T065 là hợp đồng dữ liệu giữa INFERNO và các thế giới nhận. Climate forcing không phải một con số chung “khí hậu”; từng consumer cần biến, đơn vị, không gian và timestep riêng. Ví dụ AQUA có thể cần mưa/nhiệt độ; TERRA cần forcing thủy văn; GAIA cần nhiệt/khô hạn; NOVA cần nắng nóng/mưa cực đoan; ENERGIA có thể cần biến khí tượng ảnh hưởng phát điện.

## 3. Interface mapping
Mỗi link ghi producer/consumer; variable; source model/SSP/member; unit; grid/CRS; spatial aggregation; timestep; temporal aggregation; transformation; missing-data policy; uncertainty; schema version; test case.

## 4. Quy trình
1. Thu thập yêu cầu biến từ từng world dossier.
2. Map canonical variables theo T009.
3. Kiểm tra đơn vị và phép chuyển đổi.
4. Xác định spatial mapping: grid cell → catchment, zone, forest patch hoặc energy region.
5. Xác định temporal mapping: hourly/daily/monthly/seasonal; ghi cách aggregate.
6. Giữ provenance, SSP, model/member và uncertainty.
7. Quy định missing values, out-of-domain và thời gian không đồng bộ.
8. Tạo test payload và kiểm tra consumer đọc đúng giá trị.

## 5. Tiêu chí nghiệm thu
- [ ] Có mapping cho AQUA/TERRA/GAIA/NOVA/ENERGIA.
- [ ] Mỗi biến có unit và canonical name.
- [ ] Có spatial/temporal aggregation rõ.
- [ ] Có policy cho missing/out-of-domain.
- [ ] Giữ SSP/model/ensemble provenance và uncertainty.
- [ ] Consumer nhận đúng biến, thời điểm và đơn vị.

## 6. Phụ thuộc
T009/T010 quy định data/protocol; T060–T062 tạo climate data/indicators; T113 triển khai adapter; T120/T126 xử lý propagation/provenance.
