# T106 — Performance Optimization

## 1. Thông tin và yêu cầu gốc
| Nhóm | Unity/XR – Môi trường & tương tác |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Performance Report |

**Mô tả gốc:** Tối ưu draw calls, LOD, texture size, mesh complexity, occlusion và frame rate. Đo trên thiết bị mục tiêu.

**Nghiệm thu gốc:** Đạt target frame rate trên thiết bị mục tiêu đã xác định. Các lỗi hiệu năng và giới hạn phần cứng được ghi nhận.

## 2. Mục tiêu
T106 đảm bảo trải nghiệm chạy ổn định trên thiết bị mục tiêu. Frame rate là số khung hình mỗi giây; frame time là thời gian tạo một frame. Với VR, frame time và độ ổn định quan trọng vì giật/độ trễ có thể gây khó chịu. Không thể xác nhận hiệu năng chỉ bằng máy phát triển mạnh hơn thiết bị mục tiêu.

## 3. Hạng mục tối ưu
Draw calls/batching; mesh polygon count; LOD (Level of Detail — mức chi tiết theo khoảng cách); texture resolution/compression; materials/shaders; occlusion culling; lighting/shadows; physics/colliders; garbage allocation; CPU/GPU time; memory; network update frequency.

## 4. Quy trình
1. Chốt headset/PC/target platform và target frame rate theo yêu cầu thiết bị.
2. Tạo baseline performance capture trước tối ưu.
3. Xác định bottleneck CPU, GPU, memory, rendering hay network.
4. Tối ưu từng nhóm một để biết tác động.
5. Tạo LOD và collider phù hợp; không giảm chất lượng tới mức mất thông tin cần học.
6. Kiểm tra texture/mesh/material budgets.
7. Chạy scene đại diện nặng nhất và luồng end-to-end.
8. Đo frame time, frame rate, memory và stutter sau tối ưu.
9. So sánh before/after trên cùng thiết bị/cấu hình.
10. Ghi giới hạn không thể xử lý.

## 5. Tiêu chí nghiệm thu
- [ ] Có target device và target frame rate.
- [ ] Có baseline measurement.
- [ ] Có profiler evidence và bottleneck analysis.
- [ ] Có before/after cùng điều kiện.
- [ ] Đạt target hoặc ghi rõ gap/blocker.
- [ ] Có giới hạn phần cứng và scene kiểm thử.

## 6. Phụ thuộc
T103/T105 tạo tải hình ảnh; T107–T109 cung cấp asset; T104 cung cấp tương tác; QA ở T115.
