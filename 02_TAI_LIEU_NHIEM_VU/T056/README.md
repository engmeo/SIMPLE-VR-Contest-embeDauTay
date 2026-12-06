# T056 — Exposure Assessment

## 1. Thông tin và yêu cầu gốc
| Nhóm | ATMOS – Khí quyển & ô nhiễm |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Exposure Assessment |

**Mô tả gốc:** Liên kết nồng độ chất ô nhiễm với dân cư, trường học, bệnh viện hoặc nhóm dễ tổn thương. Xác định khu vực và nhóm người có thể chịu phơi nhiễm cao.

**Nghiệm thu gốc:** Có phương pháp chồng lớp hoặc tính phơi nhiễm, nguồn dữ liệu dân cư và giới hạn diễn giải. Không đồng nhất nồng độ môi trường với liều hấp thụ cá nhân.

## 2. Phân biệt concentration và exposure
Ambient concentration (nồng độ môi trường) là lượng chất ô nhiễm trong một thể tích không khí tại vị trí/thời điểm. Exposure (phơi nhiễm) liên quan việc con người tiếp xúc với nồng độ đó theo thời gian và hoạt động. Dose (liều hấp thụ) còn phụ thuộc hô hấp, thời lượng, hoạt động và các yếu tố cá nhân. T056 chỉ được kết luận ở mức dữ liệu cho phép.

## 3. Dữ liệu cần có
Concentration surface/time series; population distribution; schools/hospitals/sensitive locations; land use; time-activity pattern nếu có; source/version; spatial resolution; privacy/license constraints.

## 4. Quy trình
1. Chọn chất và nồng độ từ T053/T055.
2. Chọn dân cư/đối tượng và vùng nghiên cứu.
3. Kiểm tra độ phân giải, năm và CRS giữa concentration và population.
4. Chọn phương pháp overlay hoặc exposure metric; mô tả phép tính.
5. Tách nhóm dân cư nếu dữ liệu cho phép và hợp pháp.
6. Không suy ra liều cá nhân từ bản đồ nồng độ nếu không có mô hình hoạt động/hô hấp.
7. Ghi vùng thiếu dữ liệu, sai số không gian và giả định thời gian.
8. Bảo vệ dữ liệu nhạy cảm; chỉ dùng dữ liệu tổng hợp phù hợp.

## 5. Tiêu chí nghiệm thu
- [ ] Có phương pháp liên kết concentration với population/receptors.
- [ ] Có nguồn dân cư và nguồn nồng độ.
- [ ] Có CRS, resolution, thời gian và unit.
- [ ] Phân biệt nồng độ, phơi nhiễm và liều.
- [ ] Có giới hạn và uncertainty.
- [ ] Không tiết lộ dữ liệu cá nhân hoặc kết luận quá mức.

## 6. Phụ thuộc
T053–T055 cung cấp chất, inventory và concentration; T058 so sánh exposure giữa các kịch bản.
