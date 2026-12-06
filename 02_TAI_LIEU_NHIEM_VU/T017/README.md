# T017 — Pollution Source Inventory

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Đỗ Gia Linh |
| Trạng thái | Đang làm |
| Đầu ra | Pollution Source Inventory |

**Mô tả gốc:** Lập danh mục nguồn gây ô nhiễm điểm và phi điểm: nước thải đô thị, công nghiệp, nông nghiệp, chăn nuôi và dòng chảy mặt. Xác định vị trí, loại chất thải và tải lượng nếu có dữ liệu.

**Nghiệm thu gốc:** Nguồn thải có vị trí, loại hình và tải lượng hoặc giả định được ghi rõ. Phân biệt nguồn thải thực tế với nguồn minh họa.

## 2. Phân biệt nguồn điểm và phi điểm
Point source (nguồn điểm) là nguồn có vị trí/xả thải xác định tương đối rõ, ví dụ cửa xả nhà máy hoặc trạm xử lý. Non-point source (nguồn phi điểm) phát tán trên diện rộng, ví dụ phân bón/rửa trôi từ đất nông nghiệp hoặc dòng chảy đô thị. Cách biểu diễn hai loại nguồn khác nhau: nguồn điểm có thể là vị trí xả; nguồn phi điểm thường gắn với polygon/ô lưới và điều kiện mưa/sử dụng đất.

## 3. Trường dữ liệu cho từng nguồn
Source ID; loại nguồn; tọa độ/geometry; world/catchment; hoạt động phát sinh; pollutant/species; tải lượng và đơn vị; thời gian/tần suất; phương pháp ước tính; nguồn dữ liệu; uncertainty; trạng thái OBSERVED/DERIVED/ASSUMPTION/ILLUSTRATIVE; điều kiện hoạt động; receiver/reach nhận.

Tải lượng (mass per time) không giống nồng độ (mass per volume). Nếu chỉ có nồng độ mà không có lưu lượng, không thể tự suy ra tải lượng nếu thiếu phép đo/giả định bổ sung.

## 4. Cách thực hiện
1. Dùng boundary T013 và bản đồ sử dụng đất/khu dân cư/công nghiệp.
2. Liệt kê nguồn điểm trước, sau đó xác định vùng phát sinh nguồn phi điểm.
3. Gắn từng nguồn với loại chất ô nhiễm có căn cứ; tránh gán mọi chất cho mọi nguồn.
4. Thu thập vị trí, tải lượng, thời gian hoạt động và nguồn.
5. Nếu không có tải lượng, ghi thiếu; nếu cần demo thì tạo giả định có nhãn và khoảng kiểm tra, không ghi như số đo.
6. Xác định tuyến truyền tới sông/hồ và vùng nhận.
7. Rà trùng nguồn, nguồn đã xử lý và nguồn nằm ngoài boundary.
8. Xuất inventory có thể dùng trong GIS/GAMA.

## 5. Tiêu chí nghiệm thu
- [ ] Có danh mục nguồn điểm và phi điểm.
- [ ] Mỗi nguồn có vị trí/geometry và loại hình.
- [ ] Có pollutant và tải lượng hoặc ghi rõ chưa có.
- [ ] Có đơn vị, thời gian, nguồn và uncertainty.
- [ ] Dữ liệu thực tế phân biệt với giả định/minh họa.
- [ ] Có liên kết tới vùng nhận và đường truyền.
- [ ] Không nhầm tải lượng với nồng độ.

## 6. Phụ thuộc
T013 boundary, T007 provenance, T016 indicator dictionary và T018 fate/transport. Đầu ra dùng cho T021–T024 và liên kết NOVA/TERRA/ATMOS.
