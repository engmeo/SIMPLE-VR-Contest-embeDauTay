# T085 — Agent Decision Rules

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/GAML – Mô phỏng Agent |
| Owner | Nguyễn Ngọc Kim Ngân |
| Trạng thái | Đang làm |
| Đầu ra | Agent Behavior Model |

**Mô tả gốc:** Xây dựng state machine hoặc reflex rules cho agent. Xác định điều kiện, hành động và cách cập nhật trạng thái.

**Nghiệm thu gốc:** Có sơ đồ trạng thái/quyết định và test case. Agent chỉ thực hiện hành động khi điều kiện đã định nghĩa được thỏa mãn.

## 2. Khái niệm
Decision rule là quy tắc biến trạng thái/quan sát thành hành động. State machine (máy trạng thái) mô tả tập trạng thái hữu hạn và điều kiện chuyển giữa chúng. Reflex rule là quy tắc phản ứng được kích hoạt khi điều kiện đúng. Quy tắc phải rõ điều kiện, hành động, thứ tự ưu tiên và trạng thái sau hành động.

## 3. Quy trình
1. Xác định mục tiêu hành vi và state variables.
2. Liệt kê trạng thái hợp lệ và điều kiện vào/ra.
3. Vẽ state transition diagram hoặc decision table.
4. Viết rule với điều kiện cụ thể, action và side effect.
5. Xác định thứ tự khi nhiều rule cùng đúng.
6. Quy định xử lý missing/invalid input.
7. Viết test cho từng transition và trường hợp không được phép.
8. Chạy model và đối chiếu expected/actual state.
9. Ghi nguồn hoặc assumption cho hành vi.

## 4. Tiêu chí nghiệm thu
- [ ] Có sơ đồ state/decision.
- [ ] Mỗi rule có điều kiện và action rõ.
- [ ] Có thứ tự ưu tiên hoặc xử lý xung đột.
- [ ] Có test case cho transition hợp lệ/không hợp lệ.
- [ ] Agent không hành động ngoài điều kiện.
- [ ] Có nguồn/giả định và README.

## 5. Phụ thuộc
T083 GAML fundamentals; T086 dùng rule trong tương tác; T088 đánh giá hành vi mô hình.
