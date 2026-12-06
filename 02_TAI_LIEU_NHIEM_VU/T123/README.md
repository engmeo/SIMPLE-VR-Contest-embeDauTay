# T123 — Budget & Resource Constraints

## 1. Thông tin và yêu cầu gốc
| Nhóm | Liên kết 8 thế giới & đánh giá đánh đổi |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Resource Constraint Model |

**Mô tả gốc:** Đưa giới hạn tiền, đất, nước, năng lượng, vật liệu và thời gian vào bài toán quyết định. Ví dụ: ngân sách có hạn nên không thể đồng thời nâng cấp mọi nhà máy xử lý, mở rộng lưới điện và phục hồi toàn bộ rừng.

**Nghiệm thu gốc:** Các ràng buộc được định nghĩa bằng biến và đơn vị. Phương án được đề xuất phải thỏa mãn giới hạn đã đặt hoặc chỉ rõ phần vượt giới hạn.

## 2. Mục tiêu
T123 đưa tính khan hiếm vào quyết định liên thế giới. Resource constraint (ràng buộc nguồn lực) giới hạn tổng tiền, đất, nước, năng lượng, vật liệu, nhân lực hoặc thời gian mà các phương án có thể sử dụng. Không được đề xuất mọi can thiệp cùng lúc nếu chúng dùng chung một ngân sách/tài nguyên hữu hạn.

## 3. Cách biểu diễn
Resource ID; total availability; unit; time period; spatial allocation; current use; committed use; remaining capacity; source; constraint equation; priority rule; exceedance policy. Tách stock (trữ lượng) và flow (dòng sử dụng theo thời gian).

## 4. Quy trình
1. Chọn quyết định/scenario cần ràng buộc.
2. Liệt kê nguồn lực liên quan và đơn vị.
3. Xác định tổng khả dụng, thời gian và khu vực.
4. Tính nhu cầu của từng intervention.
5. Viết constraint, ví dụ tổng chi phí không vượt ngân sách hoặc tổng nước khai thác không vượt giới hạn.
6. Xác định phân bổ theo world/sector và thứ tự ưu tiên nếu thiếu.
7. Ghi nguồn dữ liệu và assumption.
8. Kiểm tra phương án khả thi; nếu vượt, báo phần vượt và nguyên nhân.
9. Test tình huống nguồn lực giảm/tăng và sensitivity.

## 5. Tiêu chí nghiệm thu
- [ ] Ràng buộc có biến, unit và period.
- [ ] Có tổng nguồn lực và nhu cầu từng phương án.
- [ ] Có quy tắc phân bổ/ưu tiên.
- [ ] Phương án được kiểm tra feasible hoặc báo exceedance.
- [ ] Có nguồn/assumption.
- [ ] Có test khi nguồn lực thay đổi.

## 6. Phụ thuộc
T118–T122 xác định mục tiêu và trade-offs; T124 dùng constraint trong experiment; T125 biến giới hạn thành lựa chọn của người chơi.
