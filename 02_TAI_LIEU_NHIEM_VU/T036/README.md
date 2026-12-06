# T036 — Hydrologically Conditioned DEM

## 1. Thông tin và yêu cầu gốc
| Nhóm | TERRA – Đất & lưu vực |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Hydrologically Conditioned DEM |

**Mô tả gốc:** Thu thập DEM, kiểm tra CRS, độ phân giải, xử lý sink phù hợp và trích xuất flow direction/flow accumulation. Lưu lại quy trình xử lý.

**Nghiệm thu gốc:** Có metadata, CRS, cell size, quy trình tái lập và kiểm tra lỗi địa hình. Không dùng DEM chưa kiểm tra để phân định lưu vực.

## 2. DEM và conditioning
DEM (Digital Elevation Model — mô hình số độ cao) là raster biểu diễn cao độ bề mặt. Hydrologically conditioned DEM là DEM đã được kiểm tra/chỉnh sửa có chủ đích để mô hình hóa dòng chảy bề mặt. Sink/depression là vùng trũng khép kín; một số là lỗi dữ liệu, một số là địa hình thật nên không được tự động lấp toàn bộ.

## 3. Quy trình
1. Chọn DEM phù hợp độ phân giải, vùng phủ và mục tiêu.
2. Kiểm tra CRS, vertical datum, cell size, nodata, seam và nguồn.
3. So sánh với sông/hồ/địa hình tham chiếu nếu có.
4. Phát hiện sink/depression; phân loại lỗi dữ liệu và vùng trũng thật.
5. Chọn fill/breach hoặc phương pháp conditioning phù hợp; ghi tham số và lý do.
6. Tạo flow direction và flow accumulation theo thuật toán đã chọn.
7. Kiểm tra hướng dòng có đổ về nơi hợp lý, không bị đứt ở ranh giới.
8. Lưu script/model, thông số, log và raster output; không chỉ lưu file cuối.
9. Ghi tác động của cell size và conditioning tới kết quả.

## 4. Sản phẩm
DEM gốc; DEM đã condition; flow direction; flow accumulation; metadata; CRS/cell size; báo cáo sink; quy trình/script; bản đồ kiểm tra; limitations.

## 5. Tiêu chí nghiệm thu
- [ ] Nguồn, CRS, vertical reference và cell size rõ.
- [ ] Có kiểm tra nodata, seam và lỗi địa hình.
- [ ] Sink được xử lý có lý do; không lấp tràn lan.
- [ ] Có flow direction/accumulation.
- [ ] Quy trình có thể tái lập.
- [ ] Có kiểm tra trực quan và logic dòng chảy trước khi delineation.

## 6. Phụ thuộc
Đầu vào cho T037 watershed delineation và T035 LS factor; cần metadata T007/T009.
