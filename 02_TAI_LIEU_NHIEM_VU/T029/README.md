# T029 — Forest Degradation Causal Graph

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAIA – Rừng & đa dạng sinh học |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | Forest Degradation Causal Graph |

**Mô tả gốc:** Mô tả các nguyên nhân gây suy thoái rừng như khai thác, cháy, chuyển đổi đất, đường giao thông và loài xâm lấn. Xây dựng chuỗi driver → pressure → state → impact → response.

**Nghiệm thu gốc:** Xác định được nguyên nhân, áp lực, trạng thái rừng, hậu quả và biện pháp phản ứng. Các mối quan hệ có nguồn hoặc ghi rõ giả định.

## 2. Khung nhân quả
Driver (động lực nền) là nguyên nhân xã hội/kinh tế; pressure (áp lực) là tác động trực tiếp lên rừng; state (trạng thái) là tình trạng rừng; impact (hậu quả) là ảnh hưởng lên hệ sinh thái/con người; response (phản ứng) là chính sách/can thiệp. Ví dụ: nhu cầu gỗ → khai thác → giảm cấu trúc rừng → mất habitat → tuần tra/phục hồi. Không được nhảy từ driver thẳng sang impact mà thiếu cơ chế.

## 3. Các nhóm nguyên nhân cần xem xét
Khai thác gỗ; cháy rừng; mở đường; chuyển đổi đất; mở rộng nông nghiệp; đô thị hóa; khai thác tài nguyên; loài xâm lấn; biến đổi khí hậu và hạn hán. Chỉ đưa nguyên nhân có liên quan khu vực và có bằng chứng hoặc nhãn giả định.

## 4. Cách xây dựng graph
1. Chọn vấn đề suy thoái cụ thể và boundary.
2. Liệt kê driver, pressure, state, impact, response.
3. Nối từng node bằng quan hệ có cơ chế; ghi dấu tác động và độ trễ nếu biết.
4. Phân biệt quan hệ nhân quả với tương quan.
5. Gắn nguồn cho node/edge; đánh dấu giả thuyết cần kiểm tra.
6. Liên kết node state với chỉ số T027 và habitat T026/T028.
7. Gắn response với catalogue T030.
8. Rà vòng phản hồi, tác động gián tiếp và nguyên nhân chung bị bỏ sót.

## 5. Tiêu chí nghiệm thu
- [ ] Có đủ driver → pressure → state → impact → response.
- [ ] Mỗi cạnh có giải thích cơ chế.
- [ ] Có nguồn hoặc nhãn giả định.
- [ ] Phân biệt tương quan và nhân quả.
- [ ] Có đối tượng/địa điểm chịu tác động.
- [ ] Có liên kết với chỉ số rừng và phương án can thiệp.

## 6. Phụ thuộc
Dựa trên T025–T028; đầu vào cho T030/T031/T033 và bản đồ nhân quả liên thế giới T119.
