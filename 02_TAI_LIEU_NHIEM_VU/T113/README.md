# T113 — Cross-world Data Adapter

## 1. Thông tin và yêu cầu gốc
| Nhóm | Data/Backend – Dữ liệu & kết nối |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Cross-world Data Adapter |

**Mô tả gốc:** Triển khai trao đổi TERRA sediment/runoff → AQUA water quality hoặc liên kết đã chọn. Xử lý unit conversion, spatial mapping, timestep alignment và uncertainty.

**Nghiệm thu gốc:** Có unit conversion, spatial mapping, timestep alignment và test. Giá trị truyền đi và giá trị nhận được có thể đối chiếu.

## 2. Mục tiêu
T113 hiện thực hóa một liên kết liên thế giới đã được đặc tả trong T010. Adapter phải bảo toàn ý nghĩa của biến qua chuyển đổi đơn vị, vị trí và thời gian. Ví dụ TERRA xuất sediment/runoff, AQUA nhận tải lượng tại reach/catchment phù hợp; không chỉ chuyển một con số qua socket.

## 3. Pipeline
Producer output → schema validation → unit conversion → spatial mapping → temporal alignment → uncertainty/provenance propagation → consumer payload → acknowledgement/log. Mỗi bước phải có test riêng.

## 4. Quy trình
1. Chọn link ID và consumer/producer cụ thể.
2. Đọc interface contract T010 và variable definition T009.
3. Kiểm tra payload theo T110.
4. Chuyển đơn vị bằng công thức có kiểm tra thứ nguyên.
5. Map source geometry/sub-basin/outlet sang receiver geometry; ghi CRS và rule.
6. Align timestep; quy định aggregation/interpolation/lag.
7. Truyền provenance, uncertainty và source class.
8. Xử lý missing/out-of-range/unknown location; không tự thay bằng giá trị mặc định không an toàn.
9. Gửi payload và ghi acknowledgement.
10. Đối chiếu giá trị producer/adapter/consumer và chạy test end-to-end.

## 5. Tiêu chí nghiệm thu
- [ ] Có link cụ thể và producer/consumer.
- [ ] Unit conversion có công thức và test.
- [ ] Spatial mapping có CRS/rule.
- [ ] Timestep alignment rõ.
- [ ] Uncertainty/provenance được giữ.
- [ ] Giá trị trước/sau có thể đối chiếu.
- [ ] Có test valid/invalid và log end-to-end.

## 6. Phụ thuộc
T009/T010/T110; T040 là ví dụ TERRA→AQUA; T112 transport; T120 propagation; T126 provenance propagation.
