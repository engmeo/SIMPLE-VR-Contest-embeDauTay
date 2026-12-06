# T084 — Spatial Agents

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/GAML – Mô phỏng Agent |
| Owner | Nguyễn Ngọc Kim Ngân |
| Trạng thái | Đang làm |
| Đầu ra | Spatial Agent Demo |

**Mô tả gốc:** Tạo agent từ shapefile/CSV; gán geometry, attributes và quan hệ không gian. Kiểm tra việc chuyển dữ liệu GIS thành agent trong GAMA.

**Nghiệm thu gốc:** Import được dữ liệu, tạo agent và hiển thị đúng tọa độ; thuộc tính không bị mất hoặc gán sai.

## 2. Mục tiêu
Spatial agent là agent có vị trí/hình học trong không gian GIS. T084 kiểm tra pipeline từ file địa lý/bảng thuộc tính sang đối tượng GAMA: CRS, geometry, ID và thuộc tính phải được giữ đúng. Import thành công không có nghĩa dữ liệu không gian đã đúng.

## 3. Quy trình
1. Chọn dataset nhỏ có geometry và thuộc tính biết trước.
2. Kiểm tra CRS, geometry type, encoding, field names và null.
3. Import shapefile/CSV theo định dạng hỗ trợ; với CSV tọa độ phải xác định CRS và thứ tự x/y.
4. Tạo agent tương ứng; lưu source ID để đối chiếu.
5. Kiểm tra tọa độ/geometry bằng bản đồ tham chiếu.
6. So sánh số lượng record với số agent được tạo.
7. Kiểm tra một số thuộc tính mẫu và giá trị null.
8. Thử spatial query/neighbor/distance nếu phù hợp.
9. Ghi lỗi chuyển đổi, projection và dữ liệu không hợp lệ.

## 4. Tiêu chí nghiệm thu
- [ ] Import được dataset có nguồn và CRS rõ.
- [ ] Số agent khớp record hợp lệ hoặc có giải thích.
- [ ] Geometry hiển thị đúng vị trí.
- [ ] Attributes được giữ đúng và không lệch hàng.
- [ ] Có kiểm tra CRS, null và geometry validity.
- [ ] README có bước chạy và dữ liệu test.

## 5. Phụ thuộc
T083 cung cấp GAML cơ bản; T094–T100 cung cấp quy trình GIS/data packaging; dùng trong các model có không gian.
