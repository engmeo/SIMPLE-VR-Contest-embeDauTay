# T128 — Cross-world Integration, Science & Learning Acceptance

## 1. Thông tin và yêu cầu gốc
| Nhóm | Liên kết 8 thế giới & đánh giá đánh đổi |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Cross-world Acceptance Report |

**Mô tả gốc:** Kiểm thử toàn bộ chuỗi liên thế giới. Kiểm tra mapping biến, đơn vị, timestep, không gian, cân bằng vật chất/năng lượng khi phù hợp, vòng lặp ngoài ý muốn và tính đúng đắn của diễn giải. Sau đó kiểm tra người chơi có hiểu được trade-off hay không.

**Nghiệm thu gốc:** Các chuỗi tích hợp có test case và kết quả. Không có lỗi nghiêm trọng về đơn vị, thời gian, vị trí hoặc truyền dữ liệu. Phân biệt được kiểm định khoa học với kiểm tra logic. Người chơi thử nghiệm giải thích được thế giới nào hưởng lợi và thế giới nào chịu chi phí/rủi ro.

## 2. Mục tiêu
T128 là cổng nghiệm thu cuối cho tích hợp liên thế giới, không phải kiểm tra một sơ đồ. Nó xác minh chuỗi dữ liệu có chạy đúng; ý nghĩa vật lý/đơn vị/thời gian/không gian có được giữ; kết quả có được diễn giải đúng; và người chơi có hiểu đánh đổi. Phải tách ba lớp: kỹ thuật, khoa học và học tập.

## 3. Ba lớp nghiệm thu
**A. Integration/technical verification:** message/schema, mapping biến, unit conversion, CRS/spatial mapping, timestep, order of updates, reconnect/error handling, duplicate/stale data.

**B. Scientific verification/validation:** causal mechanism, mass/energy balance khi phù hợp, plausibility, reference data/literature/expert review, uncertainty, domain of validity. Chỉ gọi validation khi có đối chiếu phù hợp; test logic không thay thế validation.

**C. Learning acceptance:** người chơi giải thích được quyết định, chuỗi nguyên nhân, world nhận tác động, lợi ích, chi phí/rủi ro, độ trễ và nhóm chịu ảnh hưởng.

## 4. Quy trình kiểm thử end-to-end
1. Chọn các chuỗi liên kết đã triển khai ở T120; không test link chỉ tồn tại trên sơ đồ.
2. Đóng băng code, schema, dataset, model version và configuration.
3. Tạo test case cho payload hợp lệ/không hợp lệ, unit conversion, spatial mapping và timestep.
4. Chạy từ producer đến consumer; ghi giá trị tại từng chặng.
5. Kiểm tra conservation/mass balance/energy balance nếu cơ chế yêu cầu.
6. Test missing data, stale data, duplicate message, timeout và reconnect.
7. Kiểm tra vòng lặp phản hồi và thứ tự cập nhật.
8. Đối chiếu output với nguồn/quan trắc/chuyên gia nếu có; ghi rõ mức kiểm chứng.
9. Chạy mission với người dùng và thu learning evidence T116.
10. Ghi lỗi, severity, quyết định chấp nhận/không chấp nhận và người ký.

## 5. Báo cáo acceptance
Test ID; chain/link ID; precondition; input; expected; actual; unit; spatial/time mapping; evidence; technical status; scientific status; learning result; severity; issue owner; retest status.

## 6. Tiêu chí nghiệm thu
- [ ] Mỗi chuỗi tích hợp có test case và kết quả.
- [ ] Không có lỗi nghiêm trọng về schema, unit, time, space hoặc message delivery.
- [ ] Mapping producer-consumer được đối chiếu.
- [ ] Cân bằng vật chất/năng lượng được kiểm tra khi phù hợp.
- [ ] Vòng lặp ngoài ý muốn và thứ tự cập nhật được kiểm tra.
- [ ] Phân biệt verification với scientific validation.
- [ ] Uncertainty/provenance được giữ.
- [ ] Người chơi giải thích được world hưởng lợi, world chịu chi phí/rủi ro.
- [ ] Lỗi còn mở có severity, owner và kế hoạch xử lý.

## 7. Phụ thuộc
T119–T127; T114 scientific QA; T115 functional QA; T116 learning QA; T117 technical handover. Đây là điều kiện để tuyên bố chuỗi liên thế giới đã được nghiệm thu, không phải mặc định toàn bộ tám thế giới đều hoàn chỉnh.
