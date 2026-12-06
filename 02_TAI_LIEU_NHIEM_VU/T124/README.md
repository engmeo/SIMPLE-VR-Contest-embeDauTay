# T124 — Baseline & Intervention Experiment Protocol

## 1. Thông tin và yêu cầu gốc
| Nhóm | Liên kết 8 thế giới & đánh giá đánh đổi |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Experiment Protocol & Scenario Results |

**Mô tả gốc:** Chuẩn hóa cách chạy thí nghiệm: baseline, can thiệp, thông số cố định, thông số thay đổi và cách đo kết quả. Khi phù hợp, chạy nhiều lần hoặc kiểm tra độ nhạy.

**Nghiệm thu gốc:** Mỗi kết quả có baseline để đối chiếu; ghi rõ tham số thay đổi, điều kiện cố định và cách tính chỉ số. Có thể tái lập thí nghiệm.

## 2. Mục tiêu
T124 tạo protocol để các scenario được so sánh công bằng và tái lập. Baseline là trường hợp tham chiếu; intervention là thay đổi được thử. Nếu mỗi lần chạy thay cả dữ liệu, thời gian, tham số và phương án thì không biết nguyên nhân nào tạo khác biệt.

## 3. Experiment record
Experiment ID; research question; baseline definition; intervention; changed parameters; fixed parameters; data/model versions; initial state; random seed; timestep/duration; indicators/formulas; run repetitions; outputs; uncertainty; limitations.

## 4. Quy trình
1. Viết câu hỏi thí nghiệm.
2. Đóng băng baseline, boundary, dataset và model version.
3. Chỉ định rõ tham số thay đổi và thông số giữ cố định.
4. Định nghĩa indicators, units và cách tính trước khi chạy.
5. Chọn số lần lặp/seed nếu mô hình ngẫu nhiên.
6. Chạy baseline và intervention cùng điều kiện.
7. Lưu config, logs, outputs và run IDs.
8. So sánh chênh lệch tuyệt đối/tương đối phù hợp; không che dữ liệu gốc bằng phần trăm.
9. Chạy sensitivity khi tham số có ảnh hưởng lớn.
10. Ghi kết quả không ổn định, failed runs và limitations.

## 5. Tiêu chí nghiệm thu
- [ ] Có baseline rõ.
- [ ] Có intervention và tham số thay đổi.
- [ ] Có điều kiện cố định.
- [ ] Có indicator/unit/formula.
- [ ] Có version, seed và run ID.
- [ ] Có lặp/sensitivity khi phù hợp.
- [ ] Người khác có thể tái lập kết quả.

## 6. Phụ thuộc
T118–T123 cung cấp indicators, impacts, options và constraints; T125 dùng kết quả để thiết kế mission; T128 kiểm tra tích hợp.
