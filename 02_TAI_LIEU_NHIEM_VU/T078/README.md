# T078 — Grid Topology

## 1. Thông tin và yêu cầu gốc
| Nhóm | ENERGIA – Hệ thống năng lượng |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Network Topology Dataset |

**Mô tả gốc:** Mô hình hóa bus, line, transformer, generator và giới hạn truyền tải ở mức phù hợp. Xác định các điểm nghẽn của lưới.

**Nghiệm thu gốc:** Topology hợp lệ; tham số có nguồn/giả định và đơn vị. Các giới hạn truyền tải được khai báo rõ.

## 2. Khái niệm
Grid topology là cấu trúc kết nối các bus (nút điện), line (đường dây), transformer (máy biến áp), generator và load. Congestion (nghẽn lưới) xảy ra khi dòng truyền bị giới hạn bởi năng lực phần tử. Sơ đồ địa lý đường dây không đủ để mô phỏng điện nếu thiếu thông số cần thiết.

## 3. Dữ liệu
Bus ID/location/voltage; line endpoints/impedance/rating; transformer ratio/rating; generator node/capacity; load node; topology status; source; unit; assumptions. Chọn độ chi tiết theo phạm vi prototype.

## 4. Quy trình
1. Chốt boundary T075.
2. Chọn mức mô hình: network aggregation hay bus-line representation.
3. Thu thập topology và thông số từ nguồn hợp lệ.
4. Gán ID duy nhất và kết nối endpoints.
5. Kiểm tra islanded nodes, disconnected components, duplicate lines và rating.
6. Ghi giới hạn truyền tải và giả định.
7. Kiểm tra cân bằng nút hoặc chạy power-flow nếu công cụ/phạm vi cho phép.
8. Không tuyên bố phân tích ổn định điện nếu chỉ có sơ đồ topology giản lược.

## 5. Tiêu chí nghiệm thu
- [ ] Có bus/line/transformer/generator/load theo phạm vi.
- [ ] Topology kết nối hợp lệ.
- [ ] Có unit, tham số và source/assumption.
- [ ] Có giới hạn truyền tải.
- [ ] Có QA node/link và mô tả mức giản lược.
- [ ] Có test hoặc kiểm tra logic phù hợp.

## 6. Phụ thuộc
T075 xác định boundary; T080 dùng topology và limits; T082 đánh giá nghẽn/curtailment.
