# T045 — Flood Process Specification

## 1. Thông tin và yêu cầu gốc
| Nhóm | NOVA – Thế giới đô thị |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Flood Process Specification |

**Mô tả gốc:** Xác định cơ chế mưa → dòng chảy → hệ thống thoát nước → quá tải → ngập bề mặt. Phân biệt mô hình thoát nước 1D với mô hình ngập bề mặt 2D nếu sử dụng.

**Nghiệm thu gốc:** Nêu rõ loại mô hình, đầu vào, đầu ra và giới hạn. Không tuyên bố mô phỏng ngập 2D nếu chỉ có mô hình mạng cống 1D.

## 2. Cơ chế
Mưa rơi xuống bề mặt; một phần thấm, phần còn lại tạo runoff; nước được thu vào hệ thống cống/kênh; khi năng lực dẫn/trữ thấp hơn lượng nước đến, nước có thể tràn và gây ngập bề mặt. Địa hình, imperviousness, tắc nghẽn và vận hành công trình có thể ảnh hưởng kết quả.

## 3. Phân biệt 1D và 2D
1D drainage model mô tả dòng trong mạng cống/kênh theo tuyến; 2D surface inundation model mô tả độ sâu/phạm vi nước trên mặt phẳng. Một mô hình 1D không tự động cho bản đồ độ sâu ngập 2D. Coupled 1D–2D cần cơ chế trao đổi nước giữa mạng và mặt đất.

## 4. Quy trình
1. Xác định câu hỏi: quá tải cống, điểm ngập hay phạm vi/độ sâu ngập.
2. Xác định boundary, DEM, rainfall, imperviousness và network.
3. Chọn mức mô hình 1D, 2D hay coupled theo dữ liệu và thời gian.
4. Định nghĩa inflow, infiltration, storage, drainage capacity và overflow.
5. Chọn timestep, điều kiện biên và output.
6. Ghi cách xử lý tắc nghẽn, pump/gate và thiếu dữ liệu.
7. Thiết kế test với trận mưa đơn giản; kiểm tra cân bằng nước và hướng thoát.
8. Nếu có dữ liệu ngập lịch sử, đối chiếu phạm vi/thời điểm; nếu không có, chỉ đánh giá logic.
9. Nêu rõ giới hạn và phần chưa mô phỏng.

## 5. Tiêu chí nghiệm thu
- [ ] Có chuỗi mưa → runoff → drainage → capacity exceedance → surface flooding.
- [ ] Nêu rõ 1D/2D/coupled.
- [ ] Có input/output, unit, timestep và boundary.
- [ ] Không tuyên bố 2D nếu chỉ có network 1D.
- [ ] Có test logic/cân bằng và validation status.
- [ ] Ghi rõ giới hạn dữ liệu.

## 6. Phụ thuộc
T043/T044 cung cấp mặt phủ và mạng thoát; T046 cung cấp rainfall; T050 dùng mô hình đánh giá intervention.
