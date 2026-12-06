# T093 — Player Interaction

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAMA/SIMPLE – Tích hợp VR |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Interaction Round-trip Demo |

**Mô tả gốc:** Nhận player movement/interaction từ Unity và ánh xạ thành action trong GAMA. Gửi kết quả cập nhật ngược lại Unity.

**Nghiệm thu gốc:** Một hành động trong Unity làm thay đổi state GAMA và phản hồi được hiển thị trở lại. Có log kiểm tra hai chiều.

## 2. Mục tiêu
Round-trip interaction (tương tác khứ hồi) nghĩa là input từ Unity đi tới GAMA, làm thay đổi trạng thái mô phỏng, rồi kết quả quay lại Unity để hiển thị. Chỉ việc Unity gửi được message hoặc GAMA nhận được message là chưa đủ; phải chứng minh state đã đổi và phản hồi khớp.

## 3. Hợp đồng action/state
Mỗi action cần action ID, player/session ID, action type, target ID, parameters, timestamp/simulation tick và schema version. Response cần request/action ID tương ứng, success/failure, updated state/event và simulation time. Không dùng message không định danh khiến khó ghép request với response.

## 4. Quy trình
1. Chọn một interaction tối thiểu có hiệu ứng nhìn thấy được.
2. Xác định object/agent target và state GAMA cần đổi.
3. Tạo input trong Unity; gắn player ID và action ID.
4. Validate message trước khi áp dụng.
5. GAMA kiểm tra điều kiện và thực hiện action.
6. Ghi state trước/sau và phát response/event.
7. Unity nhận response và cập nhật UI/visualization.
8. Test action hợp lệ, action không hợp lệ, message lặp, timeout và disconnect.
9. Ghi log hai phía với cùng action/session ID.

## 5. Tiêu chí nghiệm thu
- [ ] Unity gửi được action có định danh.
- [ ] GAMA nhận và validate message.
- [ ] Action làm đổi đúng state theo rule.
- [ ] Response quay lại Unity và hiển thị đúng.
- [ ] Có log hai chiều để truy vết.
- [ ] Có test lỗi/timeout/duplicate.
- [ ] Demo có thể chạy lại theo README.

## 6. Phụ thuộc
T090 linker; T091 player lifecycle; T092 object/geometry mapping; T110 schema và T112 transport; T115 functional QA.
