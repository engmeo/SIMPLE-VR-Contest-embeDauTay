# T091 — Player Lifecycle

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/SIMPLE – Tích hợp VR |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Player Lifecycle Implementation |

**Mô tả gốc:** Cài đặt create_player/remove_player và lưu state theo từng player ID. Kiểm tra join/leave và khởi tạo lại phiên chơi.

**Nghiệm thu gốc:** Join/leave không tạo agent trùng hoặc để lại state rác. Mỗi player có trạng thái riêng và được giải phóng đúng cách.

## 2. Mục tiêu
Player lifecycle (vòng đời người chơi) quản lý từ lúc một người chơi tham gia, được cấp ID, khởi tạo trạng thái, hoạt động, rời phiên đến khi tài nguyên được giải phóng. Player ID là định danh ổn định trong một session; không dùng vị trí người chơi làm định danh.

## 3. State cần quản lý
Player ID; session ID; connection status; spawn/location; pose/input state; selected object; interaction state; join time; last update; cleanup status. Chỉ lưu dữ liệu cần thiết và không để state cũ của session trước bị tái sử dụng ngoài ý muốn.

## 4. Quy trình
1. Xác định callback/API create_player/remove_player theo đúng plugin version.
2. Định nghĩa player registry và cấu trúc state.
3. Khi join, kiểm tra ID/session, tạo đúng một agent/player record.
4. Xử lý join lặp: trả lại record hiện có hoặc từ chối có thông báo, không tạo duplicate.
5. Khi nhận movement/input, cập nhật đúng player ID.
6. Khi leave/disconnect, đánh dấu trạng thái và giải phóng agent/tài nguyên theo chính sách.
7. Xử lý timeout/disconnect bất thường và reconnect.
8. Test hai player đồng thời, join/leave lặp và restart session.
9. Ghi log player/session ID nhưng không lưu thông tin cá nhân không cần thiết.

## 5. Tiêu chí nghiệm thu
- [ ] Join tạo đúng một player state.
- [ ] Mỗi player có state riêng.
- [ ] Leave giải phóng agent/state đúng cách.
- [ ] Join lặp không tạo duplicate.
- [ ] Disconnect/reconnect có hành vi xác định.
- [ ] Test nhiều player và restart session.
- [ ] Có log và test report.

## 6. Phụ thuộc
T090 cung cấp experiment/linker; T093 dùng player ID cho interaction; T115 kiểm thử luồng join/leave.
