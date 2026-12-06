# T104 — XR Interaction

## 1. Thông tin và yêu cầu gốc
| Nhóm | Unity/XR – Môi trường & tương tác |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Interaction Prototype |

**Mô tả gốc:** Tích hợp teleport, ray select, grab, UI panels và tương tác theo nhiệm vụ. Cho phép người chơi lựa chọn giải pháp và xem thông tin tác động.

**Nghiệm thu gốc:** Người dùng thao tác được bằng XR simulator và/hoặc headset mục tiêu. Các thao tác chính có phản hồi rõ ràng.

## 2. Mục tiêu
XR interaction là cách người chơi dùng controller, tay hoặc thiết bị mô phỏng để di chuyển và tác động tới thế giới ảo. Mỗi thao tác phải có affordance (dấu hiệu cho biết vật thể có thể tương tác), phản hồi và trạng thái hợp lệ. Tương tác cần phục vụ nhiệm vụ học tập, không chỉ thêm hiệu ứng.

## 3. Tương tác cần thiết
Teleport: di chuyển tới vị trí hợp lệ; ray select: chọn object/UI bằng tia; grab: nắm/di chuyển object nếu gameplay yêu cầu; UI panels: xem thông tin/chọn intervention; mission interaction: xác nhận quyết định và xem tác động. Chốt thao tác nào dùng simulator, thao tác nào cần headset/controller thật.

## 4. Quy trình
1. Chốt XR runtime, input system và thiết bị mục tiêu từ T101.
2. Xác định action list và mapping input.
3. Thiết kế ray/teleport bounds, layer mask và interaction distance.
4. Thiết kế UI panel có trạng thái focus/selected/disabled.
5. Khi chọn intervention, gửi action có ID tới hệ thống mô phỏng; không tự giả lập kết quả trong UI nếu yêu cầu state từ GAMA.
6. Hiển thị phản hồi thành công/thất bại/loading.
7. Test bằng XR simulator và headset nếu có.
8. Test comfort, accidental selection, UI reachability và accessibility.
9. Ghi input mapping và hướng dẫn điều khiển.

## 5. Tiêu chí nghiệm thu
- [ ] Teleport/ray select/grab/UI hoạt động theo phạm vi.
- [ ] Có phản hồi rõ khi action thành công/thất bại.
- [ ] Người dùng hoàn thành được thao tác nhiệm vụ.
- [ ] Test trên simulator và/hoặc headset mục tiêu.
- [ ] Có xử lý vùng không hợp lệ và input nhầm.
- [ ] Có hướng dẫn controls.

## 6. Phụ thuộc
T101 XR setup; T102 scene flow; T091 player lifecycle; T093 player interaction; T105 visualization.
