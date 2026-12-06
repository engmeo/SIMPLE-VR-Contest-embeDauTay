# T027 — Forest Structure Indicators

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAIA – Rừng & đa dạng sinh học |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | Forest Structure Indicators |

**Mô tả gốc:** Xác định cấu trúc rừng: tầng tán, độ che phủ, mật độ, cấu trúc tuổi/kích thước và sinh khối. Lựa chọn chỉ số có thể lấy từ ảnh viễn thám hoặc dữ liệu kiểm kê rừng.

**Nghiệm thu gốc:** Mỗi chỉ số có định nghĩa, đơn vị, phương pháp đo, nguồn và giới hạn. Có thể so sánh trạng thái rừng giữa các kịch bản.

## 2. Mục tiêu
Forest structure indicators (chỉ số cấu trúc rừng) mô tả cấu trúc vật lý của thảm rừng, không đồng nghĩa trực tiếp với đa dạng sinh học. Một khu vực có độ che phủ cao chưa chắc có cấu trúc tầng tán, thành phần loài hoặc chất lượng sinh cảnh tốt.

## 3. Nhóm chỉ số
- Canopy cover: tỷ lệ mặt đất được tán cây che phủ, %.
- Canopy height: chiều cao tán, m.
- Stem density: mật độ thân cây, cây/ha.
- Diameter/size structure: phân bố đường kính/kích thước.
- Age structure: cấu trúc tuổi nếu dữ liệu kiểm kê hỗ trợ.
- Above-ground biomass: sinh khối trên mặt đất, đơn vị theo phương pháp/nguồn.
- Vegetation indices: chỉ số phổ viễn thám như NDVI; đây là proxy (đại lượng đại diện), không phải phép đo trực tiếp mọi thuộc tính rừng.

## 4. Quy trình
1. Chốt câu hỏi và quy mô không gian.
2. Kiểm kê dữ liệu ảnh vệ tinh, LiDAR hoặc inventory plots.
3. Chọn chỉ số dựa trên khả năng dữ liệu và ý nghĩa sinh thái.
4. Ghi định nghĩa, đơn vị, độ phân giải, thời gian và phương pháp.
5. Phân biệt đo trực tiếp, ước tính từ mô hình và proxy viễn thám.
6. Nếu dùng chỉ số phổ, ghi mùa, mây, sensor và giới hạn bão hòa/che phủ.
7. Chuẩn hóa để so sánh cùng vùng và cùng phương pháp giữa các kịch bản.
8. Lưu phương pháp tính và phiên bản dữ liệu.

## 5. Tiêu chí nghiệm thu
- [ ] Mỗi chỉ số có định nghĩa, đơn vị và phương pháp.
- [ ] Có nguồn, năm, độ phân giải và giới hạn.
- [ ] Phân biệt đo trực tiếp với proxy/ước tính.
- [ ] Có thể so sánh baseline và intervention.
- [ ] Không diễn giải NDVI hoặc canopy cover thành biodiversity nếu thiếu căn cứ.

## 6. Phụ thuộc
T025 cung cấp baseline; T026 giúp chọn chỉ số liên quan habitat; T028/T032/T033 dùng các chỉ số để phân tích và so sánh kịch bản.
