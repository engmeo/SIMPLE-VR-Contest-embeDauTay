# T107 — Asset Specification

## 1. Thông tin và yêu cầu gốc
| Nhóm | Blender/3D – Asset khoa học |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | 3D Asset Specification |

**Mô tả gốc:** Lập danh sách asset theo chức năng khoa học, scale, polygon budget, material và collision needs. Xác định asset nào cần tương tác và asset nào chỉ để hiển thị.

**Nghiệm thu gốc:** Mỗi asset có lý do sử dụng, world object mapping, scale và yêu cầu kỹ thuật. Không tạo asset không phục vụ trải nghiệm hoặc diễn giải.

## 2. Mục tiêu
T107 là bước đặc tả trước khi dựng model. Asset (tài sản 3D) phải phục vụ một chức năng: biểu diễn đối tượng khoa học, giúp người chơi nhận biết trạng thái, hỗ trợ tương tác hoặc tạo bối cảnh cần thiết. Không dựng asset chỉ vì đẹp nếu không đóng góp vào mục tiêu.

## 3. Trường specification
Asset ID/name; world; scientific/gameplay purpose; object/state mapping; source/reference; dimensions/scale; pivot/origin; polygon budget; material/shader; texture size; collision requirement; LOD levels; interaction type; export format; license; priority.

## 4. Quy trình
1. Thu thập nhu cầu từ world dossier và Unity scene architecture.
2. Phân loại asset: scientific object, environment, UI/interaction, decorative.
3. Gắn asset với world object/variable hoặc mission.
4. Xác định kích thước thật/scale trong Unity và origin/pivot.
5. Đặt polygon/texture budget theo target hardware.
6. Quyết định collider, LOD và tương tác.
7. Xác định nguồn: tự dựng, asset library hay dữ liệu GIS; kiểm tra license.
8. Ưu tiên asset bắt buộc trước asset trang trí.
9. Review danh sách để loại asset trùng lặp/không dùng.

## 5. Tiêu chí nghiệm thu
- [ ] Mỗi asset có mục đích rõ.
- [ ] Có world/object mapping.
- [ ] Có scale, pivot, poly/texture budget.
- [ ] Có yêu cầu material/collision/LOD.
- [ ] Có nguồn và license.
- [ ] Phân biệt asset tương tác với asset chỉ hiển thị.
- [ ] Không có asset ngoài scope không có lý do.

## 6. Phụ thuộc
T107 nhận nhu cầu từ T103/T104 và world tasks; cung cấp specification cho T108/T109.
