# T115 — Functional QA

## 1. Thông tin và yêu cầu gốc
| Nhóm | QA, Learning Design & Documentation |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Functional Test Report |

**Mô tả gốc:** Test launch/stop/pause, join/leave, interaction, state update và recovery. Kiểm tra luồng người chơi từ đầu đến cuối.

**Nghiệm thu gốc:** Test cases có expected/actual result và severity. Lỗi nghiêm trọng được xử lý hoặc ghi rõ chưa xử lý.

## 2. Mục tiêu
Functional QA kiểm tra hệ thống có thực hiện đúng hành vi được yêu cầu hay không. Test case phải có precondition, steps, expected result, actual result, status và evidence. Không ghi PASS nếu chỉ chạy một lần mà không lưu bằng chứng.

## 3. Phạm vi test
Launch/scene loading; model start/stop/pause; player join/leave; XR input; action round-trip; state update; world switching; data validation; disconnect/reconnect; error recovery; reset/end session.

## 4. Quy trình
1. Lấy yêu cầu từ T001 và architecture T004.
2. Tạo test cases theo user journey và component.
3. Ghi build/commit, Unity/GAMA/plugin versions và thiết bị.
4. Chuẩn bị preconditions/dataset/seed.
5. Chạy test; ghi expected vs actual.
6. Chụp log/video/screenshot có ID liên hệ.
7. Phân severity: blocker, critical, major, minor, cosmetic.
8. Tạo bug report có reproduction steps, environment và evidence.
9. Retest sau fix và regression test luồng liên quan.
10. Ghi test coverage và known issues.

## 5. Tiêu chí nghiệm thu
- [ ] Có test cases cho launch/stop/pause/join/leave/interaction/state/recovery.
- [ ] Mỗi test có expected/actual result.
- [ ] Có severity và evidence.
- [ ] Lỗi nghiêm trọng được sửa hoặc ghi blocker.
- [ ] Có retest/regression status.
- [ ] Có environment/version và build tested.

## 6. Phụ thuộc
T089–T113 cung cấp tích hợp; T101–T106 cung cấp Unity/XR; T128 kiểm thử liên thế giới end-to-end.
