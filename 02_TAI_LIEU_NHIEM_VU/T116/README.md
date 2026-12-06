# T116 — Usability & Learning QA

## 1. Thông tin và yêu cầu gốc
| Nhóm | QA, Learning Design & Documentation |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | User Test Report |

**Mô tả gốc:** Test người dùng có hiểu mục tiêu, thao tác được và nhận ra quan hệ nhân quả hay không. Đặc biệt kiểm tra người chơi có giải thích được quyết định ở một thế giới đã gây tác động sang thế giới nào và ai chịu chi phí/rủi ro hay không.

**Nghiệm thu gốc:** Có task completion, errors, feedback và learning evidence. Có bằng chứng người chơi hiểu quan hệ nguyên nhân → thế giới nhận tác động → hậu quả, không chỉ biết bấm nút.

## 2. Mục tiêu
Usability QA đánh giá người chơi có sử dụng được trải nghiệm; Learning QA đánh giá họ có hiểu nội dung cần học. Một người bấm đúng nút chưa chắc hiểu cơ chế. Bài test phải yêu cầu họ giải thích hoặc dự đoán hậu quả, không chỉ hoàn thành thao tác.

## 3. Thiết kế test
Chọn người thử phù hợp và ghi bối cảnh; giao nhiệm vụ không hướng dẫn từng click; quan sát lỗi, thời gian, điểm dừng và yêu cầu trợ giúp. Sau nhiệm vụ, hỏi người chơi giải thích: quyết định nào đã thực hiện; thế giới nào thay đổi; cơ chế truyền tác động; ai hưởng lợi; ai chịu chi phí/rủi ro; có độ trễ/đánh đổi nào.

## 4. Chỉ số
Task completion; time on task; error count; assistance requests; navigation failures; comprehension answers; confidence/feedback; ability to identify cause, receiving world and affected group. Ghi rõ cách chấm và không suy rộng từ mẫu nhỏ thành kết luận cho toàn bộ người chơi.

## 5. Quy trình
1. Chuyển learning objectives T002 thành câu hỏi đo được.
2. Chọn mission và task test.
3. Viết script, câu hỏi trước/sau và rubric chấm.
4. Chạy pilot để phát hiện câu hỏi mơ hồ.
5. Quan sát người chơi mà không dẫn dắt.
6. Ghi task completion, errors, feedback và câu trả lời giải thích.
7. Phân tích nhầm lẫn: UI khó dùng hay cơ chế học chưa rõ.
8. Đề xuất sửa interaction/story/visualization.
9. Retest phiên bản sửa và ghi thay đổi.

## 6. Tiêu chí nghiệm thu
- [ ] Có test task và rubric gắn T002.
- [ ] Có task completion, errors và feedback.
- [ ] Có bằng chứng hiểu chuỗi nguyên nhân → thế giới nhận → hậu quả.
- [ ] Có phân biệt usability failure và learning failure.
- [ ] Có giới hạn mẫu và phương pháp.
- [ ] Có action items và retest.

## 7. Phụ thuộc
T002 learning objectives; T104 interaction; T105 visualization; T125 mission design; T127 causal feedback UI.
