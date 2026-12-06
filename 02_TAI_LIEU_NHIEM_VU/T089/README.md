# T089 — SIMPLE Plugin Setup

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/SIMPLE – Tích hợp VR |
| Owner | Nguyễn Anh Tuấn |
| Trạng thái | Đã hoàn thành |
| Đầu ra | Installation Verification Log |

**Mô tả gốc:** Cài GAMA đúng phiên bản yêu cầu và SIMPLE Unity plugin. Kiểm tra menu UnityVR, plugin API và khả năng tương thích giữa các phiên bản.

**Nghiệm thu gốc:** Có screenshot/log phiên bản; model mẫu compile được; không có lỗi plugin/API chưa được xử lý.

## 2. Mục tiêu
T089 xác nhận toolchain tích hợp tối thiểu gồm GAMA, Unity và SIMPLE plugin được cài đúng phiên bản và có thể được project nhận diện. Plugin API là tập hàm/điểm giao tiếp mà plugin cung cấp; menu xuất hiện không đủ chứng minh toàn bộ API hoạt động.

## 3. Thông tin phải khóa
GAMA version/build; Unity editor version; SIMPLE plugin release/commit; package/source location; operating system; scripting/runtime dependencies; project version; installation method. Ghi rõ phiên bản tương thích theo tài liệu plugin, không tự suy đoán.

## 4. Quy trình kiểm tra
1. Ghi phiên bản GAMA và Unity đang dùng.
2. Cài plugin theo đúng hướng dẫn của phiên bản đó.
3. Kiểm tra menu UnityVR/plugin components xuất hiện.
4. Mở sample/minimal model; compile và đọc toàn bộ lỗi/warning.
5. Kiểm tra namespace/API và dependency được resolve.
6. Chạy smoke test (kiểm tra nhanh chức năng cốt lõi), không chỉ compile.
7. Ghi log, screenshot và các lỗi còn tồn tại.
8. Kiểm tra lại sau khi mở project trên máy khác nếu có thể.

## 5. Tiêu chí nghiệm thu
- [ ] Có phiên bản GAMA, Unity và plugin.
- [ ] Có screenshot/log chứng minh cài đặt.
- [ ] Menu/API được nhận diện.
- [ ] Model mẫu compile và chạy smoke test.
- [ ] Không có lỗi API/plugin chưa xử lý bị che giấu.
- [ ] Có hướng dẫn tái lập cài đặt.

## 6. Bằng chứng
Bảng nguồn ghi Đã hoàn thành; cần gắn log/screenshot thực tế và commit/tài liệu cài đặt. Không coi trang này là bằng chứng cài đặt nếu chưa đính kèm kết quả.
