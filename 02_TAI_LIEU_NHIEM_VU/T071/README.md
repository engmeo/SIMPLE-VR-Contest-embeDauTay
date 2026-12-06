# T071 — Material Flow Analysis

## 1. Thông tin và yêu cầu gốc
| Nhóm | OMEGA – Chất thải & tuần hoàn |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Material Flow Analysis Model |

**Mô tả gốc:** Theo dõi dòng vật liệu từ phát sinh đến thu gom, tái chế, xử lý và thải bỏ. Kiểm tra cân bằng vật chất để tránh tạo ra hoặc làm biến mất khối lượng không có giải thích.

**Nghiệm thu gốc:** Có sơ đồ dòng vật liệu, khối lượng đầu vào/đầu ra và phần thất thoát được giải thích. Có thể truy dấu vật liệu qua các công đoạn.

## 2. Khái niệm
Material Flow Analysis (MFA — phân tích dòng vật liệu) định lượng vật liệu đi qua các công đoạn trong hệ thống và lượng tích lũy/thất thoát. Nguyên tắc cơ bản là cân bằng khối lượng: input = output + change in stock + unexplained residual theo boundary và thời gian đã chọn.

## 3. Quy trình
1. Dùng boundary T067 và composition T068.
2. Vẽ process nodes: generation, sorting, collection, transfer, treatment, recycling, disposal.
3. Định nghĩa material categories và functional unit/time period.
4. Thu thập khối lượng đầu vào/đầu ra tại từng node.
5. Tính tỷ lệ phân loại, thu hồi, reject và residue.
6. Ghi tồn kho/tích lũy nếu có.
7. Kiểm tra mass balance tại từng công đoạn và toàn hệ.
8. Giải thích residual; không ép tổng cân bằng bằng cách tự điều chỉnh số liệu.
9. Truy dấu vật liệu từ nguồn phát sinh đến điểm cuối.
10. Lưu công thức, dataset và version.

## 4. Đầu ra
Sankey/process flow; bảng mass balance; material categories; node input/output; recovery/reject/residue; stock change; residual; data source; uncertainty; assumptions.

## 5. Tiêu chí nghiệm thu
- [ ] Có sơ đồ dòng vật liệu từ phát sinh đến xử lý cuối.
- [ ] Có input/output mass theo cùng đơn vị và thời gian.
- [ ] Có recovery, reject, residue và stock nếu có.
- [ ] Có mass-balance check và giải thích residual.
- [ ] Truy được vật liệu qua công đoạn.
- [ ] Dữ liệu đo phân biệt với giả định.

## 6. Phụ thuộc
T067–T070 cung cấp boundary, composition, collection và technology yields; T072 dùng MFA làm inventory cho LCA; T074 so sánh phương án.
