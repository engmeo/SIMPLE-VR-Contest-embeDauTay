# T108 — 3D Modeling

## 1. Thông tin và yêu cầu gốc
| Nhóm | Blender/3D – Asset khoa học |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | 3D Asset Library |

**Mô tả gốc:** Dựng terrain props, vegetation, buildings, organisms và infrastructure assets theo danh sách ưu tiên.

**Nghiệm thu gốc:** Naming, scale, pivot, topology và license rõ ràng. Asset đúng vai trò và không gây lỗi khi import.

## 2. Mục tiêu
T108 tạo thư viện asset theo specification T107. Modeling cần đảm bảo hình học có thể sử dụng trong realtime Unity, tỷ lệ nhất quán và nguồn/license rõ. Với asset khoa học, hình dạng phải hỗ trợ nhận diện đúng đối tượng; không được thêm chi tiết gây hiểu sai dữ liệu.

## 3. Quy trình
1. Chọn asset theo priority và specification.
2. Tạo file nguồn Blender có collection/object names rõ.
3. Dựng mesh với topology phù hợp mục đích và budget.
4. Đặt scale, origin/pivot và orientation theo quy ước.
5. Tách mesh/material khi cần thay đổi trạng thái trong Unity.
6. Tạo UV/material cơ bản và texture theo budget.
7. Kiểm tra normals, non-manifold geometry, duplicate faces và transforms.
8. Ghi nguồn tham chiếu và license; không dùng asset không rõ quyền.
9. Tạo preview và test import sớm trước khi hoàn thiện toàn bộ thư viện.

## 4. Tiêu chí nghiệm thu
- [ ] Có file nguồn và asset ID.
- [ ] Naming, scale, pivot/origin và orientation đúng.
- [ ] Topology/normals không có lỗi nghiêm trọng.
- [ ] Material/texture phù hợp.
- [ ] Asset đúng vai trò trong T107.
- [ ] License/nguồn được ghi.
- [ ] Import thử Unity không lỗi.

## 5. Phụ thuộc
T107 specification; T109 tối ưu/export; T103 dùng asset trong environment.
