# T053 — Pollutant Species Dictionary

## 1. Thông tin và yêu cầu gốc
| Nhóm | ATMOS – Khí quyển & ô nhiễm |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Pollutant Species Dictionary |

**Mô tả gốc:** Chọn các chất ô nhiễm cần nghiên cứu như PM2.5, PM10, NO₂, SO₂, CO, O₃ hoặc các chất liên quan. Xác định nguồn phát thải và đặc tính cần thiết.

**Nghiệm thu gốc:** Mỗi chất có định nghĩa, đơn vị, nguồn phát sinh và chỉ số liên quan. Phân biệt chất phát thải trực tiếp với chất hình thành thứ cấp.

## 2. Mục tiêu
Pollutant species dictionary là từ điển định nghĩa các chất/nhóm chất được mô hình hóa. Primary pollutant (chất ô nhiễm sơ cấp) được phát thải trực tiếp; secondary pollutant (chất ô nhiễm thứ cấp) hình thành trong khí quyển qua phản ứng hóa học. Ozone tầng đối lưu là ví dụ chất thứ cấp; không thể xem nó đơn giản như một chất được xả trực tiếp từ ống khói.

## 3. Các chất cần xem xét
PM2.5/PM10 (bụi theo dải kích thước khí động học); NO₂; SO₂; CO; O₃; các tiền chất liên quan nếu câu hỏi yêu cầu. Với bụi, phân biệt khối lượng hạt và thành phần hóa học nếu dữ liệu cho phép.

## 4. Trường dữ liệu
Species ID; canonical name; definition; primary/secondary; phase/size class; unit; emission sources; formation/removal processes; health/ecological indicator; measurement method; source; time/spatial scale; limitations.

## 5. Quy trình
1. Chọn câu hỏi ATMOS và mô hình ứng viên.
2. Chọn tập chất phù hợp, không cố mô phỏng mọi chất.
3. Ghi định nghĩa và dạng hóa học/nhóm kích thước.
4. Xác định nguồn phát thải trực tiếp hoặc tiền chất hình thành thứ cấp.
5. Chọn đơn vị emission và concentration; không dùng chung.
6. Ghi chỉ số liên quan và giới hạn diễn giải.
7. Rà soát consistency với T054 emission inventory và T056 exposure.

## 6. Tiêu chí nghiệm thu
- [ ] Mỗi chất có định nghĩa, unit và ID.
- [ ] Có nguồn phát sinh và cơ chế hình thành nếu là thứ cấp.
- [ ] Phân biệt emission rate/load với ambient concentration.
- [ ] Có chỉ số liên quan và phương pháp đo.
- [ ] Có giới hạn, nguồn và uncertainty.

## 7. Phụ thuộc
T053 là đầu vào cho T054–T058, data dictionary T009 và cross-world protocol T010.
