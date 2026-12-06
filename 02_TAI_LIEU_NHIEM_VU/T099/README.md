# T099 — Spatial Data Quality

## 1. Thông tin và yêu cầu gốc
| Nhóm | GIS & Remote Sensing – Dữ liệu không gian |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Spatial Data QA Report |

**Mô tả gốc:** Kiểm tra resolution, temporal mismatch, missing data, positional accuracy và scale. Lập danh sách lỗi và hướng xử lý.

**Nghiệm thu gốc:** Có bảng lỗi, mức độ ảnh hưởng, cách xử lý và giới hạn sử dụng.

## 2. Mục tiêu
Spatial data quality assurance (QA — đảm bảo chất lượng dữ liệu không gian) kiểm tra dữ liệu có phù hợp mục đích phân tích hay không. Dữ liệu có thể mở được nhưng vẫn sai CRS, quá thô, lệch thời gian hoặc vị trí không chính xác.

## 3. Nhóm kiểm tra
CRS/datum; spatial resolution; temporal coverage/mismatch; completeness/missing; positional accuracy; thematic accuracy; geometry validity/topology; scale/fitness-for-purpose; license/provenance.

## 4. Quy trình
1. Lập inventory toàn bộ dataset và intended use.
2. Chạy kiểm tra metadata, CRS, extent, resolution và timestamp.
3. Kiểm tra missing/nodata, duplicate, invalid geometry và attribute consistency.
4. Đánh giá positional accuracy/thematic accuracy theo reference nếu có.
5. Đánh giá mismatch thời gian giữa các lớp; không ghép dữ liệu khác năm như cùng một trạng thái.
6. Xếp lỗi theo severity: critical, major, minor, informational.
7. Với mỗi lỗi ghi ảnh hưởng, cách xử lý, người phụ trách và trạng thái.
8. Chạy lại QA sau xử lý và lưu report/version.

## 5. Tiêu chí nghiệm thu
- [ ] Có QA checklist và kết quả cho từng dataset.
- [ ] Có resolution, temporal mismatch, missing, positional accuracy và scale.
- [ ] Lỗi có severity, ảnh hưởng và hướng xử lý.
- [ ] Có bằng chứng kiểm tra và trạng thái sau sửa.
- [ ] Giới hạn sử dụng được ghi rõ.

## 6. Phụ thuộc
T099 rà soát dữ liệu T094–T098 trước khi đóng gói T100 và import vào mô hình.
