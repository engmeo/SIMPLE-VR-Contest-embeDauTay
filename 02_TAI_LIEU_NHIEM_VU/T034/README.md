# T034 — Soil Properties Dataset

## 1. Thông tin và yêu cầu gốc
| Nhóm | TERRA – Đất & lưu vực |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | Soil Property Dataset |

**Mô tả gốc:** Phân loại nhóm đất, tầng đất, kết cấu, độ thấm, dung trọng và hàm lượng hữu cơ. Thu thập dữ liệu theo khu vực và độ sâu nếu có.

**Nghiệm thu gốc:** Có đơn vị, độ sâu, nguồn, độ phân giải và độ tin cậy. Không gán một bộ thuộc tính đất cho toàn khu vực nếu dữ liệu thể hiện sự khác biệt.

## 2. Mục tiêu
T034 tạo bộ thuộc tính đất theo không gian và độ sâu để phục vụ xói mòn, thấm, dòng chảy và mô hình lưu vực. Soil texture (thành phần cơ giới) mô tả tỷ lệ cát, limon và sét; bulk density (dung trọng) là khối lượng đất khô trên thể tích; soil organic matter/carbon mô tả thành phần hữu cơ. Các thuộc tính này không thể thay thế lẫn nhau.

## 3. Trường dữ liệu
Soil unit/class; horizon/depth range; sand/silt/clay fraction; bulk density; organic matter/carbon; saturated hydraulic conductivity/permeability; available water capacity nếu có; pH nếu cần; geometry/grid; unit; source; date; resolution; uncertainty; method.

## 4. Quy trình
1. Chốt boundary TERRA và độ sâu cần mô tả.
2. Thu thập bản đồ đất, hồ sơ phẫu diện, dữ liệu kiểm kê hoặc nguồn phù hợp.
3. Kiểm tra CRS, độ phân giải, năm, depth interval và đơn vị.
4. Chuẩn hóa phân loại đất; lưu mapping giữa hệ phân loại nếu nguồn khác nhau.
5. Không gán giá trị của một phẫu diện cho toàn khu vực nếu không có phương pháp nội suy/đại diện.
6. Ghi dữ liệu thiếu và độ tin cậy; không tự lấp bằng giá trị trung bình mà không đánh dấu.
7. Tạo bảng thuộc tính liên kết với polygon/raster cell.
8. Kiểm tra giá trị vật lý, tổng tỷ lệ thành phần cơ giới và tính nhất quán độ sâu.

## 5. Tiêu chí nghiệm thu
- [ ] Có phân loại đất và depth interval.
- [ ] Mỗi thuộc tính có đơn vị, nguồn và phương pháp.
- [ ] Có CRS, độ phân giải và phạm vi.
- [ ] Có uncertainty/quality flag.
- [ ] Không gán đồng nhất thuộc tính khi dữ liệu cho thấy khác biệt.
- [ ] Có kiểm tra miền giá trị và dữ liệu thiếu.

## 6. Phụ thuộc
T034 là đầu vào cho T035 (xói mòn), T039 (SWAT+), T041/T042 (sử dụng đất và can thiệp). Metadata phải tuân T007/T009.
