# T035 — Erosion Model Specification

## 1. Thông tin và yêu cầu gốc
| Nhóm | TERRA – Đất & lưu vực |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Erosion Model Specification |

**Mô tả gốc:** Chọn mô hình/khung đánh giá xói mòn phù hợp. Nếu dùng RUSLE, xác định R, K, LS, C và P; giải thích ý nghĩa từng thành phần và dữ liệu đầu vào.

**Nghiệm thu gốc:** Nêu rõ RUSLE ước tính lượng đất mất trung bình dài hạn trong phạm vi giả định của mô hình; không mô tả RUSLE như mô hình đầy đủ cho mọi cơ chế vận chuyển bùn cát.

## 2. Phạm vi khoa học
Erosion (xói mòn) là quá trình tách và di chuyển đất khỏi vị trí ban đầu. RUSLE (Revised Universal Soil Loss Equation — phương trình mất đất phổ dụng cải tiến) thường được dùng để ước tính lượng đất mất trung bình dài hạn do xói mòn tấm/rãnh nhỏ trong phạm vi giả định. RUSLE không tự mô phỏng đầy đủ xói mòn rãnh sâu, sạt lở, vận chuyển trong lòng sông hoặc lượng sediment thực sự tới cửa xả.

## 3. Thành phần RUSLE
A = R × K × LS × C × P.
- R: rainfall erosivity — khả năng gây xói mòn của mưa.
- K: soil erodibility — tính dễ bị xói mòn của đất.
- LS: slope length/steepness — ảnh hưởng chiều dài và độ dốc sườn.
- C: cover-management — lớp phủ và quản lý đất.
- P: support practice — biện pháp canh tác/bảo tồn.
Phải ghi đơn vị/quy ước theo phiên bản phương pháp và nguồn sử dụng; không trộn bộ factor từ các nghiên cứu khác điều kiện mà không giải thích.

## 4. Quy trình chọn và đặc tả
1. Xác định câu hỏi: soil loss tại sườn, sediment yield tại lưu vực hay sediment export tới AQUA.
2. Chọn phương pháp phù hợp câu hỏi và dữ liệu.
3. Nếu RUSLE, lập bảng nguồn/phương pháp cho từng factor.
4. Tính LS từ DEM đã kiểm tra T036; K từ T034; C/P từ lớp phủ và quản lý đất; R từ dữ liệu mưa phù hợp.
5. Xác định scale, thời đoạn và giới hạn áp dụng.
6. Không gọi A là sediment load tới sông nếu chưa có sediment delivery/routing.
7. Lập sensitivity/uncertainty cho factor có ảnh hưởng lớn.
8. Kiểm tra đơn vị, miền giá trị và bản đồ factor.

## 5. Tiêu chí nghiệm thu
- [ ] Có lý do chọn mô hình.
- [ ] Nếu dùng RUSLE, giải thích đủ R/K/LS/C/P và nguồn từng factor.
- [ ] Nêu rõ output là soil loss estimate, không phải tự động là sediment export.
- [ ] Có scale, thời đoạn, giả định và giới hạn.
- [ ] Có kiểm tra factor và uncertainty.
- [ ] Có đường dẫn dữ liệu đầu vào và quy trình tái lập.

## 6. Phụ thuộc
T034 cung cấp đất; T036 cung cấp DEM; T038 cung cấp forcing mưa; T040 xử lý sediment export sang AQUA.
