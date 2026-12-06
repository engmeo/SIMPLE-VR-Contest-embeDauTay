# T043 — Urban Morphology Baseline

## 1. Thông tin và yêu cầu gốc
| Nhóm | NOVA – Thế giới đô thị |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Urban Morphology Baseline |

**Mô tả gốc:** Xác định cấu trúc đô thị: mật độ xây dựng, mặt phủ không thấm, không gian xanh, mạng giao thông và khu dân cư dễ tổn thương. Thu thập lớp GIS và xác định phạm vi đô thị nghiên cứu.

**Nghiệm thu gốc:** Có lớp dữ liệu, chỉ tiêu định lượng, nguồn và năm dữ liệu. Phân biệt được khu xây dựng, mặt phủ không thấm và không gian xanh.

## 2. Mục tiêu
Urban morphology (hình thái đô thị) mô tả cách công trình, đường sá, mặt phủ và không gian mở phân bố trong đô thị. Đây là baseline không gian để nghiên cứu ngập, nhiệt đô thị, khả năng tiếp cận hạ tầng xanh và nhóm dân cư dễ tổn thương.

## 3. Lớp dữ liệu cần có
Boundary đô thị; building footprints/density; impervious surface; vegetation/green space; road network; water bodies; land-use zones; population/exposure nếu có dữ liệu phù hợp. Không coi footprint công trình đồng nghĩa toàn bộ diện tích không thấm; mái, sân, đường và bề mặt thấm cần phân biệt.

## 4. Quy trình
1. Chốt khu vực và năm baseline.
2. Thu thập GIS/vector/raster từ nguồn có thể truy xuất.
3. Kiểm tra CRS, resolution, date, license và độ phủ.
4. Phân loại built-up, impervious, vegetation, bare soil, water.
5. Tính chỉ tiêu: tỷ lệ mặt phủ không thấm, mật độ xây dựng, diện tích xanh, mật độ đường hoặc chỉ số khác có định nghĩa.
6. Xác định khu dân cư/đối tượng dễ tổn thương chỉ khi có dữ liệu phù hợp và quyền sử dụng.
7. Kiểm tra chồng lớp, missing area và khác biệt năm dữ liệu.
8. Lưu phương pháp phân loại, công thức và bảng chỉ tiêu theo zone/grid.

## 5. Tiêu chí nghiệm thu
- [ ] Có boundary và năm dữ liệu.
- [ ] Có lớp xây dựng, không thấm, xanh và giao thông.
- [ ] Có định nghĩa, đơn vị và phương pháp chỉ tiêu.
- [ ] Có nguồn, CRS, resolution và license.
- [ ] Không nhầm built-up với impervious.
- [ ] Có QA và vùng thiếu dữ liệu.

## 6. Phụ thuộc
T043 là đầu vào cho T044–T050; liên kết TERRA/AQUA qua runoff và hạ tầng xanh. Bàn giao GIS layers, metadata, bảng chỉ tiêu và bản đồ baseline.
