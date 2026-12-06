# T095 — Raster Processing

## 1. Thông tin và yêu cầu gốc
| Nhóm | GIS & Remote Sensing – Dữ liệu không gian |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Raster Processing Pipeline |

**Mô tả gốc:** Thu thập, clip, mosaic, resample và kiểm tra raster/DEM/land cover. Ghi lại quy trình xử lý để tái lập.

**Nghiệm thu gốc:** Có quy trình tái lập, metadata và kiểm tra cell size. Không trộn raster khác độ phân giải mà không ghi nhận.

## 2. Khái niệm
Raster là dữ liệu dạng lưới ô; mỗi cell lưu giá trị. Clip cắt theo vùng; mosaic ghép nhiều tile; resample tính lại lưới ở cell size khác. Resampling có thể làm thay đổi giá trị, vì vậy phương pháp phải phù hợp dữ liệu liên tục hay phân loại.

## 3. Quy trình
1. Kiểm tra CRS, cell size, extent, band, datatype, nodata và date.
2. Clip theo boundary đúng CRS.
3. Mosaic chỉ khi tile tương thích hoặc có quy tắc xử lý seam.
4. Chọn resampling: nearest neighbor cho lớp phân loại; bilinear/cubic thường dùng cho dữ liệu liên tục tùy mục tiêu.
5. Không tự ý resample chỉ để tất cả file cùng kích thước.
6. Ghi source raster, parameters, tool/version và output.
7. Kiểm tra histogram, nodata, seam, cell alignment và pixel size.
8. Đối chiếu một số vị trí với raster nguồn.

## 4. Tiêu chí nghiệm thu
- [ ] Có pipeline/script tái lập.
- [ ] Metadata CRS/cell size/extent/nodata đầy đủ.
- [ ] Resampling method phù hợp loại dữ liệu.
- [ ] Không trộn độ phân giải mà không ghi nhận.
- [ ] Có QA seam, nodata và pixel alignment.
- [ ] Có output và log phiên bản.

## 5. Phụ thuộc
T094 cung cấp CRS; T097 tạo lớp viễn thám; T098 dùng raster cho phân tích; T100 đóng gói.
