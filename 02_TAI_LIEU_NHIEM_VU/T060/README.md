# T060 — Climate Data Selection

## 1. Thông tin và yêu cầu gốc
| Nhóm | INFERNO – Khí hậu & rủi ro |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Climate Data Selection Record |

**Mô tả gốc:** Chọn GCM/ensemble, kịch bản SSP, giai đoạn nền và giai đoạn tương lai. Ghi rõ mô hình khí hậu, độ phân giải và nguồn dữ liệu CMIP6 hoặc nguồn phù hợp.

**Nghiệm thu gốc:** Ghi rõ model, scenario, đơn vị, thời gian, độ phân giải và lý do lựa chọn. Không chỉ chọn một mô hình duy nhất mà bỏ qua bất định nếu có thể dùng ensemble.

## 2. Khái niệm
GCM (Global Climate Model — mô hình khí hậu toàn cầu) mô phỏng hệ thống khí hậu ở quy mô toàn cầu. Ensemble là tập hợp nhiều mô hình/thành viên để thể hiện khác biệt giữa các mô phỏng. SSP (Shared Socioeconomic Pathway — kịch bản phát triển kinh tế-xã hội dùng trong nghiên cứu khí hậu) là các đường phát triển giả định gắn với mức phát thải/forcing; không phải dự đoán chắc chắn.

## 3. Trường lựa chọn
Model ID; institution; CMIP generation; variable; scenario/SSP; historical period; future period; spatial resolution; temporal frequency; calendar; unit; grid; version; source URL; license; ensemble member; known limitations.

## 4. Quy trình
1. Dựa trên câu hỏi T059 để xác định biến và thời đoạn.
2. Chọn tập GCM có biến và coverage phù hợp.
3. Ưu tiên ensemble nếu có thể; giải thích nếu chỉ chọn một model.
4. Chọn SSP phù hợp câu hỏi; không gắn SSP với xác suất chắc chắn.
5. Chọn baseline/future period và ghi rõ.
6. Kiểm tra đơn vị, lịch, missing values, grid và độ phân giải.
7. Ghi cách xử lý ensemble: median/mean/range hoặc từng member.
8. Lưu manifest để tái lập đúng model/version.

## 5. Tiêu chí nghiệm thu
- [ ] Có model/ensemble và lý do chọn.
- [ ] Có SSP, baseline và future period.
- [ ] Có variable, unit, resolution và source.
- [ ] Có cách xử lý ensemble/uncertainty.
- [ ] Không trình bày một member như tương lai chắc chắn.
- [ ] Có manifest tái lập.

## 6. Phụ thuộc
T059 xác định câu hỏi; T061 đánh giá downscaling/bias correction; T062 tính chỉ số.
