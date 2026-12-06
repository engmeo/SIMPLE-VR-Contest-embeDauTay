# T103 — Environment Rendering

## 1. Thông tin và yêu cầu gốc
| Nhóm | Unity/XR – Môi trường & tương tác |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | World Visual Scene |

**Mô tả gốc:** Tạo terrain, water, vegetation, urban assets và ánh sáng dựa trên dữ liệu mô phỏng. Liên kết đối tượng hình ảnh với world state tương ứng.

**Nghiệm thu gốc:** Visual assets map được với world state. Không đánh đồng hiệu ứng hình ảnh với kết quả khoa học; có thể phân biệt trạng thái trước/sau.

## 2. Mục tiêu
Environment rendering chuyển dữ liệu và trạng thái mô phỏng thành cảnh 3D người chơi quan sát được. Visual asset chỉ là cách biểu diễn; giá trị khoa học phải đến từ state/data source. Ví dụ màu nước có thể ánh xạ tới indicator chất lượng nước, nhưng phải có legend và ngưỡng có căn cứ.

## 3. Thành phần
Terrain/DEM; water surface/river; vegetation/habitat; urban buildings/roads; atmosphere/lighting; visualization legend; state-linked materials. Mỗi object có ID hoặc mapping tới geometry/variable trong model.

## 4. Quy trình
1. Chốt spatial data/geometry từ T092/T100 và asset specification T107.
2. Chọn scale, origin, axis, units và coordinate mapping.
3. Tạo terrain/water/vegetation/urban assets phù hợp vùng.
4. Gắn object ID và data binding với world state.
5. Thiết kế visual encoding: màu, kích thước, animation hoặc overlay.
6. Tạo legend/label để người chơi hiểu ý nghĩa và đơn vị.
7. Tách trạng thái quan trắc/mô hình/minh họa trong giao diện.
8. Test giá trị state thay đổi thì đúng object/visual thay đổi.
9. Kiểm tra clipping, z-fighting, lighting và readability trong XR.

## 5. Tiêu chí nghiệm thu
- [ ] Asset có mapping tới dữ liệu/state.
- [ ] Scale/coordinate phù hợp.
- [ ] Có legend và đơn vị khi biểu diễn biến số.
- [ ] Có thể thấy trạng thái trước/sau.
- [ ] Visual không bị trình bày như dữ liệu khoa học nếu chỉ minh họa.
- [ ] Có test cập nhật state.

## 6. Phụ thuộc
T092 geometry; T100 GIS package; T107–T109 assets; T105 simulation visualization.
