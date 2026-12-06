# T023 — AQUA Ecological ABM

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | AQUA Ecological ABM Prototype |

**Mô tả gốc:** Thiết kế agent hoặc đối tượng sinh thái tối thiểu để biểu diễn phản ứng của sinh vật trước chất lượng nước và thay đổi habitat. Nếu quan hệ sinh thái có thể biểu diễn bằng một hàm phản ứng đơn giản thì không cần tạo ABM phức tạp.

**Nghiệm thu gốc:** Có agent/state/rule rõ ràng, có căn cứ sinh thái và nêu được mức đơn giản hóa. Kết quả không mâu thuẫn với các quy tắc đã định nghĩa ở T020.

## 2. Chọn ABM hay response function?
T023 không bắt buộc mọi sinh vật phải là agent. Dùng response function (hàm phản ứng) nếu nhóm sinh vật phản ứng chủ yếu theo biến môi trường và không cần tương tác cá thể. Dùng ABM nếu vị trí, di chuyển, tương tác, cạnh tranh hoặc quyết định ở cấp agent làm thay đổi kết quả. Lựa chọn phải dựa trên câu hỏi và dữ liệu, không dựa trên độ hấp dẫn của kỹ thuật.

## 3. Đối tượng và trạng thái
Chọn functional groups từ T019. Trạng thái có thể gồm abundance, biomass, occupancy, habitat suitability hoặc stress class, nhưng phải định nghĩa đơn vị và cách diễn giải. Mỗi agent (nếu có) cần vị trí/habitat, trạng thái, điều kiện tồn tại, quy tắc phản ứng và tương tác.

## 4. Cách thực hiện
1. Chọn nhóm sinh vật và quan hệ từ T019/T020.
2. Chốt biến môi trường tác động: DO, nhiệt độ, dinh dưỡng, độc chất, độ đục hoặc habitat.
3. Quyết định response function hay ABM; ghi lý do.
4. Định nghĩa state, update rule, spatial behavior và interaction nếu có.
5. Gắn mỗi rule với nguồn hoặc assumption ID.
6. Xác định timestep và cách liên kết với biến chất lượng nước.
7. Kiểm tra phản ứng đúng chiều và có giới hạn; không để abundance tăng vô hạn.
8. Chạy test giá trị thấp/cao, dữ liệu thiếu và thay đổi đột ngột.
9. So sánh output với quy tắc T020 và ghi mức đơn giản hóa.

## 5. Tiêu chí nghiệm thu
- [ ] Có lý do dùng ABM hoặc hàm phản ứng.
- [ ] Agent/state/rule và interaction được định nghĩa nếu dùng ABM.
- [ ] Quy tắc có căn cứ hoặc ghi rõ giả định.
- [ ] Kết quả nhất quán với T020.
- [ ] Có timestep, spatial scale và giới hạn.
- [ ] Có test trường hợp biên và kiểm tra logic.
- [ ] Không tuyên bố dự báo sinh thái thực tế nếu chưa validation.

## 6. Phụ thuộc
T019 cung cấp nhóm sinh vật; T020 cung cấp response rules; T016/T018 cung cấp áp lực nước; T021 định nghĩa kiến trúc. Kết quả dùng trong T024 và được rà soát ở T114.
