# T101 — Unity Project Setup

## 1. Thông tin và yêu cầu gốc
| Nhóm | Unity/XR – Môi trường & tương tác |
| Owner | Nguyễn Anh Tuấn |
| Trạng thái | Đã hoàn thành |
| Đầu ra | Unity Project Setup Log |

**Mô tả gốc:** Cài Unity đúng phiên bản SIMPLE hỗ trợ, Android Build Support nếu cần và mở Unity Template. Kiểm tra package và scene mẫu.

**Nghiệm thu gốc:** Template mở được, package resolve và scene mẫu chạy. Phiên bản được ghi lại để cả nhóm dùng thống nhất.

## 2. Mục tiêu
T101 tạo môi trường Unity thống nhất để mọi thành viên mở cùng project mà không lệch phiên bản editor/package. Package resolve nghĩa Unity tìm và tải được các package mà project khai báo; mở được project không đồng nghĩa scene hoặc build đã chạy đúng.

## 3. Thông tin cần khóa
Unity Editor version; render pipeline; target platform; XR plugin/runtime; SIMPLE plugin version; package manifest/lock; Android Build Support và SDK/NDK/OpenJDK nếu build Android; operating system; graphics API; template source.

## 4. Quy trình
1. Xác nhận phiên bản Unity tương thích với SIMPLE/plugin.
2. Cài đúng editor và module platform cần thiết.
3. Mở project từ đúng thư mục gốc, không mở một bản copy cũ.
4. Chờ Package Manager resolve; ghi package lỗi hoặc version conflict.
5. Kiểm tra Project Settings, XR settings và target platform.
6. Mở scene mẫu, kiểm tra Console và chạy Play Mode.
7. Nếu cần Android, kiểm tra SDK/NDK/JDK và build một scene thử.
8. Ghi hướng dẫn setup để máy khác tái lập.
9. Không tự nâng Unity/package giữa chừng nếu chưa kiểm tra tương thích.

## 5. Tiêu chí nghiệm thu
- [ ] Template mở được trên editor version đã ghi.
- [ ] Package resolve không có lỗi blocking.
- [ ] Scene mẫu chạy trong Play Mode.
- [ ] Có log/screenshot version và package.
- [ ] Platform modules cần thiết được cài.
- [ ] Có README setup và known issues.

## 6. Bằng chứng
Bảng nguồn ghi Đã hoàn thành; cần liên kết setup log và xác nhận scene mẫu chạy. Không suy ra build headset thành công nếu chưa có build/test evidence.
