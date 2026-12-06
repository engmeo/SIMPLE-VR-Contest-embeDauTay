# T014 — Water Balance

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | Water Balance Causal Diagram |

**Mô tả gốc:** Lập cân bằng nước gồm mưa, dòng chảy mặt, dòng chảy ngầm, bốc thoát hơi và thay đổi trữ lượng. Xác định yếu tố nào làm tăng hoặc giảm lượng nước trong hệ thống.

**Nghiệm thu gốc:** Có sơ đồ quan hệ, biến, đơn vị và giả định. Các thành phần không bị cộng/trừ sai chiều hoặc trùng lặp.

## 2. Water balance là gì?
Water balance (cân bằng nước) là kiểm kê lượng nước đi vào, đi ra và thay đổi lượng nước được lưu trữ trong một vùng/hệ thống trong một khoảng thời gian. Nguyên tắc là bảo toàn khối lượng: phần nước còn lại bằng đầu vào trừ đầu ra, cộng/trừ các thay đổi lưu trữ theo quy ước dấu. Đây là sơ đồ định lượng/nhân quả, không phải chỉ danh sách các yếu tố thời tiết.

## 3. Thành phần cần xem xét
- Precipitation P: lượng mưa đi vào.
- Surface runoff Qs: dòng chảy mặt rời khỏi vùng hoặc đi vào sông.
- Groundwater flow: dòng nước ngầm đi vào/ra.
- Evapotranspiration ET: bốc hơi từ mặt nước/đất và thoát hơi thực vật.
- Storage change ΔS: thay đổi trữ lượng trong đất, hồ, sông hoặc tầng chứa nước.
- Transfers: nước chuyển giữa các tiểu vùng nếu boundary có chia vùng.

Không cộng trùng runoff với discharge nếu chúng đang mô tả cùng một dòng nước tại hai vị trí khác nhau. Xác định rõ đơn vị là mm/period, m³/period hay m³/s.

## 4. Cách thực hiện
1. Dùng boundary T013 xác định vùng tính và thời đoạn.
2. Vẽ control volume (thể tích kiểm soát) và đánh dấu mọi dòng qua ranh giới.
3. Phân loại mỗi dòng là inflow hay outflow theo cùng một góc nhìn.
4. Chọn đơn vị nhất quán; nếu đổi mm sang m³ phải dùng diện tích vùng.
5. Xác định thành phần nào có dữ liệu đo, thành phần nào suy diễn hoặc giả định.
6. Viết quan hệ cân bằng và giải thích từng số hạng; không tự đặt hệ số nếu không có nguồn.
7. Kiểm tra cân bằng bằng một bộ dữ liệu thử; phần sai lệch phải được ghi là residual/closure error.
8. Nêu các quá trình bỏ qua và điều kiện khiến giả định không còn phù hợp.

## 5. Sản phẩm cần có
Sơ đồ causal/balance; bảng biến gồm định nghĩa, đơn vị, dấu, nguồn và timestep; công thức cân bằng áp dụng cho boundary; giả định; ví dụ tính thử; giải thích residual và giới hạn.

## 6. Tiêu chí nghiệm thu
- [ ] Ranh giới và khoảng thời gian trùng T013.
- [ ] Có đủ inflow, outflow và storage change phù hợp khu vực.
- [ ] Mỗi dòng có đơn vị và quy ước dấu.
- [ ] Không đếm trùng dòng chảy hoặc trộn flux với storage.
- [ ] Nêu rõ dữ liệu quan trắc, suy diễn và giả định.
- [ ] Có kiểm tra cân bằng và giải thích sai lệch.
- [ ] Sơ đồ chỉ rõ yếu tố làm tăng/giảm lượng nước.

## 7. Phụ thuộc
T013 cung cấp boundary; T015 mô tả vận chuyển; T017–T018 mô tả tải ô nhiễm; T021 quyết định mô hình hóa. Kết quả có thể cung cấp biến cho các liên kết TERRA/INFERNO.
