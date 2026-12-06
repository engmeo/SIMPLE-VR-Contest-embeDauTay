# T111 — Data Ingestion Adapter

## 1. Thông tin và yêu cầu gốc
| Nhóm | Data/Backend – Dữ liệu & kết nối |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Data Ingestion Adapter |

**Mô tả gốc:** Viết adapter đọc CSV/GeoJSON/NetCDF hoặc output mô hình và chuyển sang định dạng GAMA cần. Kiểm tra dữ liệu thiếu, sai đơn vị và sai định dạng.

**Nghiệm thu gốc:** Có test dữ liệu thiếu, sai đơn vị và sai định dạng. Dữ liệu sau chuyển đổi được đối chiếu với nguồn.

## 2. Mục tiêu
Data ingestion adapter (bộ tiếp nhận/chuyển đổi dữ liệu) đọc dữ liệu nguồn, kiểm tra và chuyển thành cấu trúc mà GAMA/model tiêu thụ. Adapter không được âm thầm sửa dữ liệu hoặc bỏ lỗi; mọi biến đổi phải có thể truy lại.

## 3. Pipeline
Read → parse → schema validation → CRS/unit validation → missing-data handling → transform/map → output → audit log. CSV thường là bảng; GeoJSON là vector không gian; NetCDF là dữ liệu khoa học đa chiều. Mỗi định dạng cần parser và metadata phù hợp.

## 4. Quy trình
1. Chọn input formats và dataset cụ thể.
2. Định nghĩa expected schema và mapping sang GAMA.
3. Đọc file; kiểm tra encoding, delimiter, field/type và geometry.
4. Validate required fields, units, CRS, timestamp và ranges.
5. Xử lý missing theo policy; không tự thay bằng 0 nếu 0 mang ý nghĩa vật lý.
6. Chuyển đổi unit/CRS/time format; ghi công thức/tham số.
7. Xuất dữ liệu GAMA-ready và metadata.
8. Tạo test cho file đúng, thiếu field, sai unit, malformed geometry, nodata và out-of-range.
9. Đối chiếu sample values và counts với nguồn.
10. Ghi log, error report và version.

## 5. Tiêu chí nghiệm thu
- [ ] Đọc được định dạng đã cam kết.
- [ ] Có schema/mapping rõ.
- [ ] Có validate thiếu dữ liệu, sai đơn vị và sai định dạng.
- [ ] Có xử lý lỗi minh bạch, không âm thầm bỏ dữ liệu.
- [ ] Có test positive/negative.
- [ ] Output đối chiếu được với nguồn.
- [ ] Có README và cách chạy.

## 6. Phụ thuộc
T007 provenance, T009 dictionary, T094–T100 GIS packaging và T110 schema.
