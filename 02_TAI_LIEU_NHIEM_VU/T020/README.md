# T020 — Ecological Response Rules

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Ecological Response Rules |

**Mô tả gốc:** Xác định sinh vật phản ứng thế nào trước DO thấp, phú dưỡng, độc chất, nhiệt độ cao hoặc độ đục. Chuyển các quan hệ có căn cứ thành quy tắc hoặc hàm phản ứng đơn giản để mô hình hóa.

**Nghiệm thu gốc:** Quan hệ tác động có nguồn tham khảo hoặc ghi rõ giả định. Không sử dụng ngưỡng tự tạo và trình bày như kết quả đã được xác nhận.

## 2. Mục tiêu
T020 chuyển hiểu biết sinh thái thành quy tắc có thể chạy hoặc kiểm tra. Response rule (quy tắc phản ứng) mô tả biến môi trường thay đổi thì nhóm sinh vật có thể phản ứng thế nào, trong điều kiện nào và với độ trễ ra sao. Quy tắc đơn giản vẫn phải có nguồn hoặc nhãn giả định.

## 3. Các áp lực cần xem xét
- DO thấp: có thể gây stress/hạn chế phân bố tùy loài và thời gian phơi nhiễm.
- Eutrophication (phú dưỡng): tăng dinh dưỡng có thể thúc đẩy tảo, sau đó làm thay đổi DO khi sinh khối phân hủy.
- Toxic substances: tác động phụ thuộc chất, nồng độ, thời gian và độ nhạy sinh vật.
- High temperature: ảnh hưởng trao đổi chất và oxy hòa tan, tùy loài.
- Turbidity: ảnh hưởng ánh sáng, quang hợp và habitat.
Không được áp một ngưỡng duy nhất cho mọi loài và mọi thủy vực.

## 4. Định dạng một rule
Rule ID; functional group; environmental variable; direction/relationship; threshold/range nếu có nguồn; response variable; lag/duration; conditions; reference; evidence class; uncertainty; implementation form; limitations.

## 5. Cách thực hiện
1. Lấy nhóm sinh vật từ T019 và biến nước từ T016.
2. Tìm quan hệ sinh thái có nguồn phù hợp; ghi rõ loài/nhóm, vùng và điều kiện nghiên cứu.
3. Phân biệt tác động trực tiếp với tác động gián tiếp qua thức ăn/habitat.
4. Chuyển thành dạng phù hợp: if/then, lookup table hoặc response function.
5. Nếu dùng threshold, trích nguồn và kiểm tra có áp dụng được cho nhóm/địa điểm không.
6. Nếu thiếu nguồn, dùng rule giả định cho demo và gắn nhãn rõ; không gọi là ngưỡng khoa học.
7. Kiểm tra tính hợp lý ở biên: giá trị thấp/cao, thiếu dữ liệu, thời gian stress.
8. Ghi cách rule được dùng trong T023 và giới hạn của mô hình.

## 6. Tiêu chí nghiệm thu
- [ ] Mỗi rule gắn nhóm sinh vật và biến môi trường.
- [ ] Có cơ chế/quan hệ, điều kiện và độ trễ nếu cần.
- [ ] Có nguồn hoặc nhãn ASSUMPTION/ILLUSTRATIVE.
- [ ] Không tự tạo threshold rồi gọi là tiêu chuẩn.
- [ ] Phân biệt tác động trực tiếp/gián tiếp.
- [ ] Có test giá trị biên và trường hợp thiếu dữ liệu.
- [ ] Rule tương thích với T019 và T023.

## 7. Phụ thuộc
T016 cung cấp chỉ số; T019 cung cấp nhóm sinh vật; T007 quản lý provenance; T023 hiện thực hóa quy tắc; T114 review tính khoa học.
