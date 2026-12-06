# T054 — Emission Inventory

## 1. Thông tin và yêu cầu gốc
| Nhóm | ATMOS – Khí quyển & ô nhiễm |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Emission Inventory |

**Mô tả gốc:** Lập danh mục nguồn phát thải từ giao thông, công nghiệp, năng lượng, xây dựng và đốt sinh khối. Ước tính tải lượng theo dữ liệu có sẵn hoặc giả định có ghi chú.

**Nghiệm thu gốc:** Có nguồn, vị trí, loại nguồn, thời gian và tải lượng hoặc giả định. Có thể truy xuất nguồn gốc từng nhóm phát thải.

## 2. Mục tiêu
Emission inventory (kiểm kê phát thải) ghi lượng chất ô nhiễm phát ra từ các nguồn trong không gian và thời gian xác định. Emission rate/load khác ambient concentration: inventory mô tả lượng phát ra; nồng độ mô tả mức chất ô nhiễm trong không khí tại nơi nhận.

## 3. Nhóm nguồn
Giao thông; nhà máy/công nghiệp; nhà máy điện/năng lượng; xây dựng/bụi đường; đốt sinh khối. Phân biệt point source, line source và area source vì cách định vị/nhập mô hình khác nhau.

## 4. Trường inventory
Source ID/type; geometry/location; activity data; pollutant species; emission factor; emission rate/total mass; unit; time profile; stack parameters nếu nguồn điểm; data source; estimation method; uncertainty; evidence class; owner.

## 5. Quy trình
1. Chọn domain T051 và pollutant list T053.
2. Liệt kê nguồn theo loại và vị trí.
3. Thu thập activity data (lưu lượng xe, nhiên liệu, sản lượng…) nếu có.
4. Ghi emission factor và nguồn; nếu nhân activity × factor, lưu công thức và đơn vị.
5. Xác định temporal profile và spatial allocation.
6. Nếu không có dữ liệu, ghi assumption/illustrative, không trình bày như kiểm kê thực.
7. Kiểm tra tổng hợp theo chất, nguồn, vùng và thời gian.
8. Xuất inventory theo định dạng phù hợp mô hình phát tán.

## 6. Tiêu chí nghiệm thu
- [ ] Có nguồn, vị trí, loại nguồn và thời gian.
- [ ] Có pollutant và tải lượng/đơn vị hoặc assumption rõ.
- [ ] Có activity data/emission factor và phương pháp.
- [ ] Có uncertainty/provenance.
- [ ] Có phân loại point/line/area source.
- [ ] Truy xuất được từng nhóm phát thải.

## 7. Phụ thuộc
T053 xác định species; T055 chọn mô hình; T057 thay đổi emission qua chính sách; T058 so sánh kịch bản.
