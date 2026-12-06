# T003 — Scope Baseline

## 1. Thông tin nhiệm vụ
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner theo bảng nguồn | Đỗ Gia Linh |
| Trạng thái theo bảng nguồn | Đã hoàn thành |
| Deadline | Không ghi |
| Deliverable | Scope Baseline: Full Vision vs Prototype |

## 2. Yêu cầu gốc
**Mô tả:** Chia dự án thành hai phạm vi: nghiên cứu và đặc tả khoa học cho cả 8 thế giới; phần prototype thực tế được mô phỏng và tích hợp. Xác định thế giới nào cần mô hình định lượng, thế giới nào chỉ cần dữ liệu đầu vào/đầu ra hoặc mô hình đơn giản.

**Đầu ra:** Scope Baseline: Full Vision vs Prototype

**Nghiệm thu:** Phân biệt rõ phần nghiên cứu, phần mô phỏng, phần minh họa. Không cam kết triển khai hoàn chỉnh 8 thế giới nếu nguồn lực không đáp ứng.

## 3. Ý nghĩa
T003 thiết lập ranh giới giữa tầm nhìn dài hạn và phần thực sự được làm trong prototype. Có hồ sơ khoa học không đồng nghĩa có mô hình chạy; có mô hình GAMA không đồng nghĩa đã tích hợp Unity; có cảnh 3D không đồng nghĩa đã mô phỏng cơ chế khoa học. Baseline là mốc phạm vi được nhóm thống nhất để kiểm soát việc thêm/bớt tính năng.

## 4. Bốn mức độ cần phân biệt
| Mức | Ý nghĩa | Bằng chứng |
|---|---|---|
| Research / specification | Nghiên cứu vấn đề, cơ chế, biến, dữ liệu, giả định | Dossier, tài liệu nguồn, causal diagram |
| Data-ready | Có dữ liệu đầu vào/đầu ra đã mô tả và kiểm tra | Dataset, metadata, data dictionary |
| Simulated | Mô hình hoặc quy tắc agent thực sự chạy | GAMA model, experiment, log, kết quả |
| Integrated prototype | Mô hình trao đổi dữ liệu với hệ thống khác và người chơi quan sát/tương tác được | Adapter, Unity scene/build, end-to-end test |

Một thế giới có thể đạt mức khác nhau ở từng chức năng. Không gắn nhãn “hoàn thành” cho toàn thế giới nếu chỉ có một phần demo.

## 5. Cách thực hiện
1. Lấy yêu cầu T001, mục tiêu học tập T002 và danh sách tám thế giới làm căn cứ.
2. Với mỗi thế giới, xác định câu hỏi mô phỏng, cơ chế, biến trạng thái, dữ liệu và hành động người chơi có thể tác động.
3. Phân loại từng đầu ra thành nghiên cứu, dữ liệu, mô hình định lượng, quy tắc đơn giản, input/output, minh họa hoặc ngoài prototype.
4. Đánh giá tính khả thi theo giá trị học tập, dữ liệu, độ khó khoa học, độ khó kỹ thuật, thời gian/nhân lực và khả năng kiểm thử.
5. Chọn lát cắt end-to-end có quan hệ nhân quả rõ, thay vì cố triển khai nông cả tám thế giới.
6. Ghi giả định giảm độ phức tạp, ví dụ chọn một lưu vực đại diện hoặc một số nhóm chức năng sinh thái.
7. Lập danh sách ngoài phạm vi để giữ lại ý tưởng nhưng không biến thành cam kết.
8. Chốt baseline; mọi thay đổi sau đó phải ghi lý do, tác động lên task, thời gian và rủi ro.

## 6. Ma trận phạm vi bắt buộc
Mỗi dòng là một chức năng/đầu ra cụ thể, không chỉ là tên thế giới:
- World/subsystem và câu hỏi khoa học.
- Cơ chế cần thể hiện.
- Dữ liệu cần có và tình trạng sẵn sàng.
- Mức mô hình: định lượng, agent rule, input/output hay minh họa.
- Có chạy trong GAMA không; có kết nối Unity không.
- Người chơi thấy/thay đổi được điều gì.
- Tiêu chí nghiệm thu và bằng chứng.
- Phần loại khỏi prototype, lý do và điều kiện mở lại.

## 7. Trạng thái đề xuất
PROPOSED (đề xuất), RESEARCHED (đã nghiên cứu), SPECIFIED (đã đặc tả), DATA_READY (dữ liệu sẵn sàng), IMPLEMENTED (đã lập trình), INTEGRATED (đã tích hợp), VERIFIED (đã kiểm tra đạt), BLOCKED (bị chặn). Đây là các mức khác nhau; không gộp thành một chữ “done”.

## 8. Tiêu chí nghiệm thu
- [ ] Có ma trận cho đủ AQUA, GAIA, TERRA, NOVA, ATMOS, INFERNO, OMEGA, ENERGIA.
- [ ] Phân biệt nghiên cứu, mô phỏng, tích hợp và minh họa.
- [ ] Nêu rõ thế giới nào cần mô hình định lượng và vì sao.
- [ ] Nêu rõ nơi chỉ cần input/output hoặc mô hình đơn giản và lý do.
- [ ] Có căn cứ về dữ liệu, nhân lực, thời gian và rủi ro.
- [ ] Có phần ngoài prototype và điều kiện xem xét lại.
- [ ] Có version, ngày chốt và người xác nhận.
- [ ] Không cam kết hoàn chỉnh tám thế giới nếu nguồn lực không đáp ứng.

## 9. Phụ thuộc và bàn giao
T003 dựa trên T001/T002; định hướng T004, T006, T011, các task mô hình T013–T082, tích hợp T089–T113 và đánh giá liên thế giới T118–T128. Bảng nguồn ghi Đã hoàn thành và mã T003 ở cột nộp file; cần gắn liên kết tài liệu baseline thật, phiên bản/ngày chốt, người xác nhận, danh sách ngoài prototype và lịch sử thay đổi.
