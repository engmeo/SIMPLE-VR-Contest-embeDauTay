# T109 — Optimization & Export

## 1. Thông tin và yêu cầu gốc
| Nhóm | Blender/3D – Asset khoa học |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Optimized Asset Package |

**Mô tả gốc:** Thực hiện UV, texture baking, LOD, collision mesh và export FBX/GLTF. Kiểm tra import trong Unity.

**Nghiệm thu gốc:** Asset import đúng scale/material; poly/texture budget được ghi; collision và LOD hoạt động theo yêu cầu.

## 2. Mục tiêu
T109 chuẩn hóa asset để chạy realtime. UV là ánh xạ bề mặt 3D sang không gian 2D của texture; baking chuyển chi tiết/material thành texture; LOD là các mức chi tiết khác nhau theo khoảng cách; collision mesh là hình học phục vụ va chạm thay vì hiển thị.

## 3. Quy trình
1. Kiểm tra asset nguồn và specification T107.
2. Apply transforms và xác nhận scale/origin.
3. Tạo UV unwrap, kiểm tra seam và texture resolution.
4. Bake texture nếu cần; kiểm tra material output.
5. Tạo LOD theo mức chi tiết và khoảng cách sử dụng.
6. Tạo collider đơn giản, không nhất thiết dùng mesh render phức tạp.
7. Export FBX/GLTF với axis, scale, smoothing, material và animation settings rõ.
8. Import vào Unity; kiểm tra dimensions, pivot, normals, material, texture và collider.
9. Đo polygon/texture/memory budget; ghi giới hạn và cấu hình export.

## 4. Tiêu chí nghiệm thu
- [ ] UV/texture đúng và không lỗi nghiêm trọng.
- [ ] Scale/pivot/orientation đúng trong Unity.
- [ ] LOD chuyển mức đúng khi cần.
- [ ] Collider hoạt động và phù hợp mục đích.
- [ ] Export FBX/GLTF import đúng material/geometry.
- [ ] Poly/texture budget được ghi.
- [ ] Có file nguồn, optimized package và README.

## 5. Phụ thuộc
T108 cung cấp model; T107 quy định budget; T103/T104/T106 kiểm tra hiển thị, tương tác và hiệu năng.
