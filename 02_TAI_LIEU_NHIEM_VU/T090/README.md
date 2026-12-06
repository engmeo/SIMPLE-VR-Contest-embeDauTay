# T090 — VR_Experiment

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/SIMPLE – Tích hợp VR |
| Owner | Nguyễn Anh Tuấn |
| Trạng thái | Đã hoàn thành |
| Đầu ra | Minimal VR GAML Experiment |

**Mô tả gốc:** Tạo experiment sử dụng kiểu VR_Experiment/unity theo đúng phiên bản plugin. Khởi tạo linker và kiểm tra kết nối với Unity.

**Nghiệm thu gốc:** Experiment chạy và linker được khởi tạo; Unity có thể kết nối theo quy trình của SIMPLE.

## 2. Mục tiêu
T090 tạo experiment tối thiểu trong GAMA để SIMPLE có thể khởi tạo linker (thành phần liên kết dữ liệu/lệnh giữa GAMA và Unity). Experiment là cấu hình chạy model; linker là cầu nối giao tiếp. Phải xác minh theo đúng API của phiên bản plugin đang dùng.

## 3. Quy trình
1. Xác nhận phiên bản GAMA/Unity/plugin từ T089.
2. Tạo model GAML tối thiểu, bỏ các logic môi trường chưa cần.
3. Khai báo experiment theo đúng loại VR_Experiment/unity mà plugin version hỗ trợ.
4. Cấu hình linker theo tài liệu phiên bản; không copy API từ bản plugin khác.
5. Chạy experiment trong GAMA và kiểm tra log khởi tạo.
6. Mở Unity project tương ứng, gọi quy trình kết nối.
7. Kiểm tra trạng thái connect/disconnect và thông báo lỗi.
8. Ghi lại sequence thao tác, log hai phía và kết quả.
9. Tách lỗi cài đặt, lỗi experiment và lỗi transport.

## 4. Tiêu chí nghiệm thu
- [ ] Có file model GAML tối thiểu.
- [ ] Experiment chạy được.
- [ ] Linker khởi tạo không lỗi.
- [ ] Unity kết nối theo đúng quy trình plugin.
- [ ] Có log ở cả GAMA và Unity.
- [ ] Có hướng dẫn tái lập và version matrix.

## 5. Bằng chứng
Bảng nguồn ghi Đã hoàn thành. Cần liên kết model tối thiểu, log khởi tạo linker và bằng chứng Unity kết nối. Không suy ra player interaction đã hoạt động từ việc linker kết nối.
