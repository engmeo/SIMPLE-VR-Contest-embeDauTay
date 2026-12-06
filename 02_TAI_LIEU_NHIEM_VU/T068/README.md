# T068 — Waste Composition Dataset

## 1. Thông tin và yêu cầu gốc
| Nhóm | OMEGA – Chất thải & tuần hoàn |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Waste Composition Dataset |

**Mô tả gốc:** Xây dựng thành phần rác theo nhóm hữu cơ, giấy, nhựa, kim loại, thủy tinh, chất thải nguy hại và phần còn lại. Thu thập tỷ lệ theo nguồn và năm.

**Nghiệm thu gốc:** Có tỷ lệ, đơn vị, nguồn và năm. Phân biệt dữ liệu đo với giả định. Tổng thành phần được kiểm tra nhất quán.

## 2. Mục tiêu
Waste composition (thành phần chất thải) cho biết dòng rác gồm những nhóm vật liệu nào và tỷ lệ từng nhóm. Thành phần thay đổi theo địa bàn, mùa, nguồn phát sinh và phương pháp lấy mẫu; không dùng một tỷ lệ chung cho mọi nơi nếu không có căn cứ.

## 3. Nhóm thành phần
Organic; paper/cardboard; plastics (có thể cần tách polymer); metals; glass; hazardous/special waste; textiles; inert/other/residual. Quy định rõ wet weight hay dry weight, khối lượng hay tỷ lệ phần trăm.

## 4. Quy trình
1. Chọn địa bàn, nguồn phát sinh và năm.
2. Thu thập khảo sát/thành phần rác có phương pháp lấy mẫu.
3. Ghi số mẫu, mùa, khu vực, phân loại và cơ sở tính tỷ lệ.
4. Chuẩn hóa taxonomy; ghi mapping giữa hệ phân loại khác nhau.
5. Kiểm tra tổng tỷ lệ có bằng 100% trong sai số làm tròn hay không.
6. Phân biệt dữ liệu cân đo với số liệu tham khảo/giả định.
7. Nếu thiếu dữ liệu, ghi range hoặc illustrative scenario có nhãn.
8. Xuất dataset có nguồn và metadata.

## 5. Tiêu chí nghiệm thu
- [ ] Có thành phần theo nhóm và tỷ lệ/đơn vị.
- [ ] Có nguồn, năm, địa bàn và phương pháp lấy mẫu.
- [ ] Có wet/dry basis rõ.
- [ ] Tổng thành phần được kiểm tra.
- [ ] Dữ liệu đo phân biệt với giả định.
- [ ] Có giới hạn đại diện theo mùa/địa bàn.

## 6. Phụ thuộc
T067 xác định boundary; T070 dùng composition để chọn công nghệ; T071 lập cân bằng vật liệu; T073 mô phỏng hành vi.
