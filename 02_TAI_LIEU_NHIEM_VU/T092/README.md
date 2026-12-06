# T092 — Geometry Output

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/SIMPLE – Tích hợp VR |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Geometry-to-Unity Test Model |

**Mô tả gốc:** Định nghĩa unity_property/unity_aspect và gửi geometry, terrain, water payload cần thiết từ GAMA sang Unity.

**Nghiệm thu gốc:** Unity nhận đúng object, tọa độ và thuộc tính. Không bị lệch hệ tọa độ hoặc sai scale.

## 2. Mục tiêu
T092 kiểm tra đường truyền geometry và thuộc tính không gian từ GAMA sang Unity. Unity và GIS/GAMA có thể dùng quy ước trục, đơn vị và gốc tọa độ khác nhau; nếu không quy định mapping, object sẽ lệch vị trí, xoay sai hoặc có kích thước bất thường.

## 3. Thuộc tính cần thống nhất
Object ID/type; geometry type; coordinates; coordinate reference; origin/anchor; axis convention; scale/unit; rotation; material/visual properties; terrain/water parameters; version. unity_property/unity_aspect phải được mô tả theo API của plugin đang cài, không tự đoán chữ ký hàm.

## 4. Quy trình
1. Chọn một geometry đơn giản có tọa độ biết trước.
2. Ghi CRS, unit, origin và axis convention ở GAMA/GIS và Unity.
3. Định nghĩa mapping tọa độ và scale; nếu chuyển CRS phải dùng phép chuyển có căn cứ.
4. Khai báo unity_property/unity_aspect đúng plugin version.
5. Gửi object với ID và thuộc tính tối thiểu.
6. Kiểm tra vị trí, kích thước, hướng và thuộc tính trong Unity.
7. Thử terrain/water payload nếu nằm trong phạm vi.
8. Kiểm tra geometry null/invalid, tọa độ ngoài vùng và payload lớn.
9. Ghi test input, expected transform và actual result.

## 5. Tiêu chí nghiệm thu
- [ ] Unity nhận đúng object và ID.
- [ ] Tọa độ, trục, origin và scale nhất quán.
- [ ] Thuộc tính được truyền không mất/sai kiểu.
- [ ] Có test geometry đơn giản và test biên.
- [ ] Có mapping CRS/unit được ghi.
- [ ] Không có sai lệch transform chưa giải thích.

## 6. Phụ thuộc
T089/T090 cung cấp plugin và linker; T094–T100 cung cấp GIS; T093 xử lý interaction với object.
