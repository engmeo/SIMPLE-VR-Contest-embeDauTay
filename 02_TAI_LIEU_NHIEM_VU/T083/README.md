# T083 — GAML Fundamentals

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/GAML – Mô phỏng Agent |
| Owner | Nguyễn Ngọc Kim Ngân |
| Trạng thái | Đang làm |
| Đầu ra | GAML Fundamentals Exercise Repository |

**Mô tả gốc:** Đọc và thực hành các thành phần species, agents, attributes, init, reflex, action, aspect, skills và architecture. Xây một model nhỏ để hiểu vòng đời agent.

**Nghiệm thu gốc:** Có model nhỏ chạy được; giải thích được vai trò từng thành phần và có README hướng dẫn chạy.

## 2. GAML/GAMA là gì?
GAMA là nền tảng mô phỏng đa tác tử; GAML là ngôn ngữ mô tả model/agent trong GAMA. Species định nghĩa một loại agent; agents là các cá thể được tạo từ species; attributes là trạng thái/thuộc tính; init khởi tạo; reflex là quy tắc tự kích hoạt; action là hành động có thể gọi; aspect quyết định cách hiển thị; skills cung cấp năng lực/hành vi hỗ trợ.

## 3. Bài thực hành bắt buộc
Tạo model tối giản có một species agent, một số attributes, khởi tạo nhiều agent, cập nhật trạng thái theo reflex/action và hiển thị qua aspect. Bài tập phải có đầu vào, quy tắc và kết quả quan sát được; không chỉ là file compile.

## 4. Quy trình
1. Ghi phiên bản GAMA và môi trường chạy.
2. Tạo project/model tối thiểu, đặt tên rõ.
3. Khai báo species và attributes có kiểu dữ liệu.
4. Viết init để tạo agent và gán trạng thái ban đầu.
5. Viết reflex/action có điều kiện và tác động xác định.
6. Viết aspect để hiển thị state dễ kiểm tra.
7. Chạy model, quan sát lifecycle và log lỗi.
8. Thử thay đổi tham số và kiểm tra kết quả.
9. Viết README: cài đặt, mở project, chạy experiment, expected behavior và lỗi thường gặp.

## 5. Tiêu chí nghiệm thu
- [ ] Model mở và chạy được trên phiên bản GAMA đã ghi.
- [ ] Có species, agent, attributes, init, reflex/action và aspect.
- [ ] Giải thích được chức năng từng phần.
- [ ] Có kết quả quan sát được và test thay đổi tham số.
- [ ] README đủ để thành viên khác chạy lại.

## 6. Phụ thuộc
T083 là nền tảng cho T084–T088 và các model thế giới T022/T031/T041/T049/T057/T064/T073/T081.
