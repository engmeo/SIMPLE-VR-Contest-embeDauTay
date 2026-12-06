# T100 — Data Packaging

## 1. Thông tin và yêu cầu gốc
| Nhóm | GIS & Remote Sensing – Dữ liệu không gian |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | GIS Data Delivery Package |

**Mô tả gốc:** Xuất GeoPackage/GeoTIFF/CSV/NetCDF và metadata cho GAMA/Unity pipeline. Chuẩn hóa CRS, units và nodata.

**Nghiệm thu gốc:** Có schema, CRS, units, nodata và license. Các file được mở thử ở công cụ nhận dữ liệu.

## 2. Mục tiêu
T100 biến kết quả GIS thành gói dữ liệu có thể nạp vào module nhận. File tồn tại không có nghĩa pipeline đọc đúng; package phải kèm schema, metadata, CRS, unit, nodata và license.

## 3. Định dạng thường dùng
GeoPackage cho vector và bảng không gian; GeoTIFF cho raster; CSV cho bảng/chuỗi tọa độ có schema rõ; NetCDF cho dữ liệu khoa học đa chiều/time series. Chọn định dạng theo cấu trúc dữ liệu và khả năng đọc của consumer.

## 4. Quy trình
1. Liệt kê consumer: GAMA, Unity, adapter hoặc công cụ phân tích.
2. Chốt schema/field names, type, unit và canonical variable.
3. Chuẩn hóa CRS và geometry/raster grid.
4. Định nghĩa nodata/null và encoding.
5. Ghi metadata: source, date, license, resolution, timestep, processing, provenance.
6. Xuất file và kiểm tra integrity.
7. Mở thử trong công cụ nhận hoặc chạy parser/ingestion test.
8. So sánh số feature/cell, sample values và bounding box với nguồn.
9. Gói README, manifest, version và checksum nếu cần.

## 5. Tiêu chí nghiệm thu
- [ ] Có schema, CRS, unit, nodata và license.
- [ ] File đúng định dạng/encoding.
- [ ] Metadata và provenance đầy đủ.
- [ ] Được mở thử ở công cụ nhận.
- [ ] Có kiểm tra số lượng/giá trị mẫu/bounds.
- [ ] Có version và hướng dẫn nạp.

## 6. Phụ thuộc
T094–T099 cung cấp dữ liệu đã xử lý/QA; T111 ingestion adapter và T092 geometry output dùng package này.
