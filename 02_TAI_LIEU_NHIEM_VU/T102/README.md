# T102 — Scene Architecture

## 1. Thông tin và yêu cầu gốc
| Nhóm | Unity/XR – Môi trường & tương tác |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Unity Scene Architecture |

**Mô tả gốc:** Tạo cấu trúc scene, GameManager, ConnectionManager, world loading và UI navigation. Thiết kế để có thể tải các thế giới theo cấu hình thay vì hard-code từng world.

**Nghiệm thu gốc:** Scene tách bạch; có luồng tải/chuyển thế giới; không hard-code logic riêng cho một thế giới làm hỏng khả năng mở rộng.

## 2. Mục tiêu
T102 thiết kế cách Unity chia scene và quản lý vòng đời trải nghiệm. GameManager quản lý trạng thái tổng thể; ConnectionManager quản lý kết nối với GAMA/backend; World Loader tải cấu hình/scene/asset của thế giới; UI navigation điều hướng người chơi. Tách trách nhiệm giúp sửa một world mà không làm hỏng các world khác.

## 3. Kiến trúc scene cần xác định
Bootstrap/Startup; Main Menu; World Selection; shared environment/runtime; world-specific scenes hoặc prefabs; pause/settings; end-of-game/result. Quyết định additive loading hay single-scene loading theo yêu cầu bộ nhớ và lifecycle. Ghi scene nào bắt buộc nằm trong Build Profile/Build Settings hoặc shared scene list của phiên bản Unity.

## 4. Quy trình
1. Kiểm kê scene hiện có và chức năng thật.
2. Vẽ scene transition flow: startup → menu → world → mission → result.
3. Định nghĩa GameManager state machine và quyền sở hữu state.
4. Định nghĩa ConnectionManager lifecycle: connect, disconnect, retry, error.
5. Thiết kế World Config chứa world ID, scene/prefab, asset references, model endpoint và UI metadata.
6. Tạo cơ chế load/unload; tránh hard-code chuỗi tên scene ở nhiều script.
7. Tạo navigation và back/reset flow.
8. Kiểm tra scene được khai báo trong active Build Profile/scene list; tránh lỗi load scene không được đưa vào build.
9. Test chuyển world, load fail, reset và quay về menu.

## 5. Tiêu chí nghiệm thu
- [ ] Có sơ đồ scene và trách nhiệm từng manager.
- [ ] Có luồng tải/chuyển world.
- [ ] World được chọn theo config/ID, không hard-code logic từng world.
- [ ] Có xử lý load failure và reset.
- [ ] Scene cần thiết được khai báo trong build profile.
- [ ] Test được chuyển world và quay lại.

## 6. Phụ thuộc
T101 setup; T103 environment; T104 interaction; T105 visualization; T115 functional QA.
