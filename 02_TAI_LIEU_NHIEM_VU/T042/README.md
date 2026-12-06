# T042 — TERRA Intervention Scenarios

## 1. Thông tin và yêu cầu gốc
| Nhóm | TERRA – Đất & lưu vực |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | TERRA Intervention Scenarios |

**Mô tả gốc:** Mô phỏng tác động của che phủ đất, canh tác theo đường đồng mức, vùng đệm, phục hồi đất hoặc quản lý phân bón. So sánh lượng runoff, soil loss và sediment trước/sau.

**Nghiệm thu gốc:** Có baseline và intervention; so sánh cùng điều kiện đầu vào; thể hiện kết quả và giới hạn. Nếu liên kết AQUA, phải kiểm tra được thay đổi sediment/runoff truyền sang AQUA.

## 2. Mục tiêu
T042 kiểm tra các biện pháp quản lý đất có làm thay đổi dòng chảy mặt, lượng đất mất và tải lượng trầm tích hay không. Baseline là trạng thái tham chiếu; intervention là phương án thay đổi có chủ đích. So sánh chỉ có ý nghĩa khi giữ cùng boundary, dữ liệu khí tượng và phương pháp tính.

## 3. Nhóm biện pháp
- Soil cover: tăng che phủ đất/cây che phủ để giảm đất trống.
- Contour farming: canh tác theo đường đồng mức để giảm dòng chảy dọc sườn.
- Riparian buffer: vùng đệm ven sông để giữ lại một phần bùn cát/dinh dưỡng.
- Soil restoration: cải thiện hữu cơ/cấu trúc đất khi có cơ sở.
- Nutrient management: điều chỉnh lượng/thời điểm bón phân để giảm thất thoát.
Chỉ chọn biện pháp có cơ chế và tham số mô hình hóa được; không gán hiệu quả cố định khi chưa có nguồn.

## 4. Thiết kế kịch bản
1. Chốt baseline land cover, soil, DEM, rainfall và watershed.
2. Chọn intervention, vùng áp dụng, thời điểm và mức thay đổi.
3. Xác định tham số thay đổi (ví dụ C/P factor hoặc quy tắc land-use) và nguồn.
4. Giữ các yếu tố khác cố định; nếu thay đổi nhiều yếu tố thì phải tách tác động hoặc giải thích.
5. Chạy mô hình theo cùng thời đoạn và cùng cấu hình.
6. So sánh runoff, soil loss, sediment yield/export; không đồng nhất các đại lượng.
7. Ghi chi phí, đất, lao động và tác động tới sinh kế nếu dữ liệu cho phép.
8. Nếu truyền sang AQUA, kiểm tra vị trí outlet, đơn vị, timestep và giá trị nhận qua T040/T113.
9. Thực hiện sensitivity/uncertainty cho tham số quan trọng nếu khả thi.

## 5. Bảng kết quả
Scenario ID; baseline/intervention; vùng áp dụng; tham số thay đổi; dữ liệu/model version; runoff; soil loss; sediment export; unit; cost/resource; AQUA receiver; uncertainty; run ID; limitations.

## 6. Tiêu chí nghiệm thu
- [ ] Có baseline và intervention rõ.
- [ ] So sánh cùng boundary, forcing và phương pháp.
- [ ] Runoff, soil loss và sediment được phân biệt.
- [ ] Có kết quả trước/sau và đơn vị.
- [ ] Có chi phí/nguồn lực và giới hạn.
- [ ] Nếu tích hợp AQUA, có test dữ liệu đầu ra/đầu vào và mapping.
- [ ] Không tuyên bố dự báo thực tế nếu chưa calibration/validation.

## 7. Phụ thuộc và bàn giao
Dựa trên T034–T041; T040/T113 truyền sediment/runoff sang AQUA; T124 chuẩn hóa thí nghiệm liên thế giới. Bàn giao cấu hình, dữ liệu, run logs, bảng so sánh và hướng dẫn tái lập.