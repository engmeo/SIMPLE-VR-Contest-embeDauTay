# T006 — Đặc tả khoa học cho tám thế giới

Version 1.0.0 | 2026-12-09 | Status: SPECIFICATION_BASELINE, pending domain review.

Bộ tài liệu chuyển mô tả chủ đề thành hệ thống khoa học có câu hỏi nghiên cứu, biên hệ thống, cơ chế nhân quả, biến trạng thái, dữ liệu, mô hình, can thiệp, KPI, liên kết liên thế giới và giới hạn ngoại suy.

| World | Câu hỏi ưu tiên | Hồ sơ |
|---|---|---|
| AQUA | Mưa, dòng chảy và tải dinh dưỡng ảnh hưởng thế nào tới trạng thái nước và rủi ro thiếu oxy? | [AQUA](AQUA_SCIENTIFIC_SPEC.md) |
| GAIA | Thay đổi sử dụng đất ảnh hưởng thế nào tới diện tích, chất lượng và tính liên tục sinh cảnh? | [GAIA](GAIA_SCIENTIFIC_SPEC.md) |
| TERRA | Địa hình, đất, thảm phủ và mưa điều khiển runoff và xói mòn ra sao? | [TERRA](TERRA_SCIENTIFIC_SPEC.md) |
| NOVA | Đô thị hóa và mưa tương tác với bề mặt không thấm, thoát nước và phơi nhiễm thế nào? | [NOVA](NOVA_SCIENTIFIC_SPEC.md) |
| ATMOS | Khí tượng và phát thải điều khiển nồng độ/chuyển vận chất ô nhiễm ra sao? | [ATMOS](ATMOS_SCIENTIFIC_SPEC.md) |
| INFERNO | Thời tiết, nhiên liệu và địa hình ảnh hưởng tới nguy cơ, lan truyền và hậu quả cháy ra sao? | [INFERNO](INFERNO_SCIENTIFIC_SPEC.md) |
| OMEGA | Dòng vật liệu/chất thải qua tiêu dùng, thu gom, xử lý và thu hồi tài nguyên thế nào? | [OMEGA](OMEGA_SCIENTIFIC_SPEC.md) |
| ENERGIA | Cơ cấu nguồn điện, nhu cầu và phát thải thay đổi thế nào theo kịch bản chuyển dịch? | [ENERGIA](ENERGIA_SCIENTIFIC_SPEC.md) |

## Trạng thái và giới hạn

Các hồ sơ đạt mức BASELINE_SPECIFIED: đủ để định hướng nghiên cứu và thiết kế kỹ thuật. Chưa có AOI (Area of Interest), kỳ thời gian, dataset cụ thể được chọn, tham số hiệu chỉnh, kết quả kiểm định hoặc sign-off chuyên gia. OMEGA còn cần xác nhận phạm vi chính thức; bản này dùng municipal waste + material-flow accounting làm baseline đề xuất.

Không được hiểu “specification complete” là “scientifically approved”, “model implemented” hoặc “validated”.

## Tiêu chí hoàn thành

- [x] Câu hỏi, biên, cơ chế, biến, mô hình, dữ liệu và giới hạn cho cả tám world.
- [x] Can thiệp, KPI và liên kết liên thế giới.
- [ ] Chốt AOI/thời kỳ và use case cụ thể.
- [ ] Chốt canonical Variable IDs trong T009 và contract schema trong T010.
- [ ] Domain scientist review từng dossier.
- [ ] Calibration/validation nếu dự án tuyên bố kết quả định lượng.

Tham chiếu: [T006 template](../T006_World_Scientific_Dossier_Template.md), [T007 Dataset Catalog](../../T007/DATASET_CATALOG/README.md), [Data Architecture](../../T007/DATA_ARCHITECTURE/README.md), [Cross-world contracts](../../T007/DATA_ARCHITECTURE/CROSS_WORLD_CONTRACTS.md).
