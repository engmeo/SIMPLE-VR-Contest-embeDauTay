# T096 — Vector Processing

## 1. Thông tin và yêu cầu gốc
| Nhóm | GIS & Remote Sensing – Dữ liệu không gian |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Vector Geodatabase |

**Mô tả gốc:** Chuẩn hóa shapefile/GeoPackage, topology, geometry validity và attributes. Kiểm tra lỗi hình học và trường dữ liệu.

**Nghiệm thu gốc:** Không có lỗi hình học trọng yếu; schema nhất quán; lớp dữ liệu có thể đọc được trong công cụ tiếp theo.

## 2. Mục tiêu
Vector processing chuẩn hóa dữ liệu điểm/đường/polygon để phân tích và import vào GAMA/Unity. Geometry validity là tính hợp lệ của hình học; topology mô tả quan hệ không gian như nối mạng, không chồng lấn hoặc nằm trong ranh giới.

## 3. Quy trình
1. Kiểm tra CRS, geometry type, encoding và attribute schema.
2. Chuẩn hóa field names, types, units, IDs và null values.
3. Kiểm tra invalid geometry, self-intersection, duplicate, gap/overlap và multipart.
4. Sửa lỗi bằng phương pháp có ghi log; không xóa/snap geometry tùy tiện.
5. Kiểm tra topology theo mục tiêu: đường phải nối, polygon không chồng, điểm nằm đúng vùng.
6. Chuẩn hóa sang GeoPackage nếu phù hợp; giữ bản nguồn.
7. Test mở trong công cụ đích và kiểm tra số feature/attributes.
8. Ghi quy trình và ngoại lệ chưa xử lý.

## 4. Tiêu chí nghiệm thu
- [ ] Có schema và ID ổn định.
- [ ] Geometry hợp lệ hoặc lỗi còn lại được liệt kê.
- [ ] Topology đúng yêu cầu lớp.
- [ ] Attributes/units/null được chuẩn hóa.
- [ ] File mở được ở công cụ nhận.
- [ ] Có log và nguồn dữ liệu.

## 5. Phụ thuộc
T094 CRS; T098 spatial analysis; T100 packaging.
