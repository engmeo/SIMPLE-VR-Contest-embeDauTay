# T033 — GAIA Scenario Comparison

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAIA – Rừng & đa dạng sinh học |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | GAIA Scenario Comparison |

**Mô tả gốc:** So sánh các kịch bản bảo vệ hành lang, phục hồi vùng lõi và duy trì hiện trạng. Đánh giá thay đổi habitat, connectivity, chất lượng sinh cảnh và các chi phí liên quan.

**Nghiệm thu gốc:** Có baseline và các kịch bản can thiệp; chỉ số được tính theo cùng phương pháp; thể hiện lợi ích và giới hạn của từng lựa chọn.

## 2. Mục tiêu
T033 so sánh phương án quản lý rừng trên cùng một nền tham chiếu để người xem hiểu mỗi quyết định đem lại lợi ích gì, tốn nguồn lực nào và còn hạn chế gì. Connectivity là tính kết nối giữa các mảng sinh cảnh; habitat quality là chất lượng sinh cảnh theo tiêu chí đã chọn. Không dùng bản đồ màu khác nhau thay cho phân tích định lượng.

## 3. Kịch bản tối thiểu
- Baseline / business as usual: duy trì điều kiện hiện trạng theo giả định đã nêu.
- Corridor protection/restoration: bảo vệ hoặc phục hồi hành lang kết nối.
- Core habitat restoration: ưu tiên vùng lõi hoặc vùng suy thoái có giá trị.
Có thể thêm phương án khác nếu dữ liệu và thời gian cho phép; không đổi nhiều yếu tố cùng lúc nếu không thể tách tác động.

## 4. Quy trình so sánh
1. Chốt baseline T025 và các chỉ số T027/T028.
2. Chọn intervention từ T030; nêu vùng, thời gian, nguồn lực và cơ chế.
3. Giữ chung boundary, thời gian, dataset và phương pháp tính giữa các phương án.
4. Chạy từng kịch bản với cùng model version và ghi run ID.
5. So sánh diện tích habitat, core area, patch/connectivity metrics và chỉ số cấu trúc phù hợp.
6. Ghi chi phí, thời gian phục hồi, rủi ro và nhóm chịu tác động.
7. Phân tích đánh đổi: phương án có thể cải thiện kết nối nhưng tốn đất/chi phí hoặc ảnh hưởng sinh kế.
8. Ghi uncertainty, giả định và chỉ số không thể đánh giá.
9. Trình bày kết quả cùng đơn vị và cùng thang đo; không cộng các chỉ số khác bản chất thành một điểm tổng nếu chưa có phương pháp.

## 5. Bảng kết quả cần có
Scenario ID; intervention; spatial extent; start/end; model/data version; indicators; baseline value; scenario value; difference; cost/resource; beneficiaries/affected groups; uncertainty; limitations; run evidence.

## 6. Tiêu chí nghiệm thu
- [ ] Có baseline và tối thiểu các kịch bản đã nêu trong yêu cầu.
- [ ] Các kịch bản dùng cùng phương pháp và điều kiện so sánh.
- [ ] Chỉ số habitat/connectivity có định nghĩa và đơn vị.
- [ ] Có lợi ích, chi phí, rủi ro và giới hạn.
- [ ] Có bằng chứng chạy/tính lại được.
- [ ] Phân biệt kết quả mô phỏng với dự báo đã xác thực.
- [ ] Không tạo điểm tổng tùy tiện từ các chỉ số không cùng bản chất.

## 7. Phụ thuộc và bàn giao
Dựa trên T025–T032: baseline, habitat, structure, fragmentation, causal graph, intervention catalogue, stakeholder ABM và process model. Bàn giao scenario package, bảng so sánh, bản đồ, cấu hình, run ID và hướng dẫn tái lập.