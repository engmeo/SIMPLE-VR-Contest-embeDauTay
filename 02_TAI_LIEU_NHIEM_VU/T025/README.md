# T025 — Forest Ecosystem Baseline

## 1. Thông tin và yêu cầu gốc
| Nhóm | GAIA – Rừng & đa dạng sinh học |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | Forest Ecosystem Baseline |

**Mô tả gốc:** Xác định hệ sinh thái rừng, kiểu sinh cảnh, ranh giới vùng lõi/vùng đệm và trạng thái nền. Thu thập bản đồ hiện trạng rừng, lớp phủ đất và thông tin sinh thái khu vực.

**Nghiệm thu gốc:** Có phân loại sinh cảnh, phạm vi nghiên cứu, năm dữ liệu và nguồn tham khảo. Phân biệt được rừng tự nhiên, rừng trồng và các dạng lớp phủ khác nếu dữ liệu cho phép.

## 2. Mục tiêu
Forest ecosystem baseline (đường cơ sở hệ sinh thái rừng) là mô tả trạng thái tham chiếu trước khi áp dụng can thiệp. Nó giúp so sánh rừng giữa các kịch bản mà không nhầm biến động tự nhiên với tác động của quyết định. Baseline phải gắn với khu vực và năm dữ liệu cụ thể.

## 3. Nội dung cần kiểm kê
- Ranh giới vùng nghiên cứu, vùng lõi và vùng đệm.
- Phân loại lớp phủ: rừng tự nhiên, rừng trồng, cây bụi, đất nông nghiệp, đất xây dựng, mặt nước và lớp khác.
- Kiểu sinh cảnh và trạng thái suy thoái/phục hồi nếu có dữ liệu.
- Đường giao thông, khu dân cư, sông suối và các áp lực bên ngoài.
- Năm ảnh/dataset, độ phân giải, CRS, phương pháp phân loại và độ chính xác nếu có.

## 4. Quy trình thực hiện
1. Chốt khu vực và câu hỏi sinh thái.
2. Thu thập bản đồ rừng/lớp phủ đất và nguồn sinh thái chính thức.
3. Kiểm tra năm dữ liệu, CRS, độ phân giải và license.
4. Phân loại rừng theo khả năng dữ liệu; không tự gán “rừng tự nhiên” nếu nguồn chỉ ghi lớp cây.
5. Tách vùng lõi, vùng đệm và vùng chuyển tiếp bằng tiêu chí được nêu rõ.
6. Đối chiếu với tài liệu kiểm kê hoặc ảnh khác nếu có; ghi sai số/phần không chắc chắn.
7. Tạo bản đồ và bảng diện tích theo lớp; lưu phương pháp tính.
8. Ghi rõ phần không thể phân loại hoặc thiếu dữ liệu.

## 5. Tiêu chí nghiệm thu
- [ ] Có ranh giới và năm baseline.
- [ ] Có phân loại sinh cảnh/lớp phủ với định nghĩa.
- [ ] Phân biệt rừng tự nhiên, rừng trồng khi nguồn cho phép.
- [ ] Có CRS, độ phân giải, nguồn và license.
- [ ] Có vùng lõi/vùng đệm hoặc giải thích vì sao không dùng.
- [ ] Có bảng diện tích và phương pháp tính.
- [ ] Có hạn chế phân loại và dữ liệu thiếu.

## 6. Phụ thuộc và bàn giao
Là đầu vào cho T026–T033, đặc biệt habitat requirements, fragmentation và scenario comparison. Bàn giao GIS layer, bản đồ xuất, bảng diện tích, metadata và mô tả baseline; không coi ảnh nền đẹp là baseline khoa học.
