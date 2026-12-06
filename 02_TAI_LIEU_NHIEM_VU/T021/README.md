# T021 — AQUA Model Architecture

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | AQUA Model Architecture |

**Mô tả gốc:** Phân chia phần nào cần mô hình thủy văn/thủy lực/chất lượng nước định lượng, phần nào có thể dùng GAMA/ABM để mô phỏng hành vi con người hoặc phản ứng sinh thái.

**Nghiệm thu gốc:** Nêu rõ đầu vào, đầu ra và trách nhiệm từng mô hình. ABM không bị dùng thay thế mô hình thủy văn hoặc hóa học nước khi các quá trình đó cần mô hình chuyên ngành.

## 2. Nguyên tắc phân vai
Hydrological model (mô hình thủy văn) mô tả dòng nước và cân bằng nước; hydraulic model (mô hình thủy lực) mô tả mực nước/vận tốc/phân bố dòng; water-quality model mô tả nồng độ, tải lượng và biến đổi chất. Agent-based model (ABM — mô hình dựa trên tác tử) mô tả quyết định và tương tác của tác nhân như hộ dân, nhà máy, cơ quan quản lý hoặc nhóm sinh thái. ABM không tự động thay thế phương trình vật lý/hóa học chuyên ngành.

## 3. Kiến trúc mô hình cần quyết định
- Water quantity: dùng dữ liệu/mô hình thủy văn hay cân bằng đơn giản?
- Flow routing: có cần mô hình thủy lực hay chỉ nhận discharge/water level?
- Water quality: chất nào cần mô hình định lượng, chất nào chỉ là indicator đầu vào?
- Human pressure: hành vi nào thực sự làm thay đổi abstraction/discharge/compliance?
- Ecological response: dùng response function hay agent sinh thái?
- Coupling: biến nào truyền giữa các module, timestep và không gian nào?

## 4. Quy trình
1. Chốt câu hỏi, boundary và mức prototype từ T003/T013.
2. Liệt kê các quá trình vật lý, hóa học, sinh thái và hành vi.
3. Với từng quá trình, chọn mô hình chuyên ngành, phương trình đơn giản, ABM hoặc dữ liệu đầu vào.
4. Vẽ component diagram; mỗi module có trách nhiệm riêng, input/output và owner.
5. Định nghĩa interface theo T009/T010.
6. Ghi giả định, độ phân giải, timestep, điều kiện biên và giới hạn.
7. Xác định module nào chạy ngoài GAMA và GAMA nhận/trả dữ liệu gì.
8. Thiết kế test riêng cho module và test tích hợp.
9. Rà soát để không tính trùng cùng một quá trình ở hai module.

## 5. Ma trận trách nhiệm
Mỗi module ghi: process; model type; input; output; unit; spatial/temporal resolution; owner; source; validation method; limitation; integration link. Ghi rõ “not modeled” khi quá trình nằm ngoài prototype.

## 6. Tiêu chí nghiệm thu
- [ ] Phân vai rõ thủy văn, thủy lực, chất lượng nước, hành vi và sinh thái.
- [ ] Mỗi module có input/output và đơn vị.
- [ ] Có căn cứ chọn mô hình và mức đơn giản hóa.
- [ ] ABM không thay thế sai mô hình vật lý/hóa học.
- [ ] Có interface và timestep.
- [ ] Không tính trùng quá trình.
- [ ] Có validation/test plan và limitations.

## 7. Phụ thuộc
T013–T020 cung cấp boundary, biến và cơ chế; T022/T023 triển khai ABM; T024 tạo kịch bản. T004/T010 quy định tích hợp tổng thể.
