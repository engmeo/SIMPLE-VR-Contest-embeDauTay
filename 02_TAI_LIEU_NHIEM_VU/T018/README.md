# T018 — Pollutant Fate & Transport

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | AQUA – Thế giới nước |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Pollutant Fate-and-Transport Causal Model |

**Mô tả gốc:** Mô tả chất ô nhiễm phát sinh, đi vào nước, pha loãng, lắng đọng, phân hủy và di chuyển như thế nào. Phân biệt chất hòa tan với chất gắn trên hạt bùn cát. Đây là cơ chế để AQUA nhận tác động từ TERRA, NOVA và ATMOS.

**Nghiệm thu gốc:** Có chuỗi nguồn → đường truyền → môi trường nhận → trạng thái ô nhiễm. Phân biệt được tải lượng chất ô nhiễm với nồng độ đo trong nước.

## 2. Ý nghĩa
Fate and transport (quá trình biến đổi và vận chuyển) mô tả chất ô nhiễm đi đâu và thay đổi ra sao sau khi phát thải. Transport là di chuyển theo dòng nước/khuếch tán; fate là các quá trình làm chất biến đổi, phân hủy, lắng, hấp phụ hoặc chuyển pha. Không phải mọi chất đều có cùng cơ chế.

## 3. Cơ chế cần xem xét
- Source/release: nguồn phát thải và thời điểm phát sinh.
- Entry pathway: cửa xả, runoff, deposition hoặc trao đổi với trầm tích.
- Advection: vận chuyển theo dòng nước.
- Dispersion/diffusion: lan truyền do trộn và gradient nồng độ.
- Dilution: pha loãng khi hòa trộn với nước khác.
- Settling/resuspension: lắng xuống và tái huyền phù hạt.
- Sorption/desorption: hấp phụ/giải hấp trên hạt.
- Degradation/transformation: phân hủy hoặc chuyển thành chất khác.
Chỉ đưa quá trình có liên quan đến chất và câu hỏi mô hình; ghi rõ quá trình bỏ qua.

## 4. Chất hòa tan và chất gắn hạt
Dissolved pollutant (chất ô nhiễm hòa tan) di chuyển chủ yếu trong pha nước. Particle-bound pollutant (chất gắn trên hạt) có thể lắng cùng bùn cát và tái huyền phù. Vì vậy cần tách concentration dissolved/particulate nếu dữ liệu và mục tiêu đòi hỏi. Không coi TSS là tải lượng chất ô nhiễm.

## 5. Cách xây causal model
1. Chọn chất/nhóm chất theo T016–T017.
2. Vẽ nguồn → đường truyền → compartment nhận → biến trạng thái.
3. Ghi cơ chế và điều kiện của từng mũi tên.
4. Chọn biến: load, concentration, dissolved fraction, particulate fraction, sediment flux, degradation rate nếu cần.
5. Ghi đơn vị và cân bằng khối lượng; không dùng tải lượng thay cho nồng độ.
6. Xác định dữ liệu/giả định cho từng quá trình.
7. Xác định các interface nhận tác động từ TERRA, NOVA, ATMOS.
8. Đề xuất test mass balance và kiểm tra đơn vị.

## 6. Tiêu chí nghiệm thu
- [ ] Có chuỗi nguồn → pathway → receiver → trạng thái ô nhiễm.
- [ ] Có cơ chế vận chuyển và biến đổi phù hợp với chất được chọn.
- [ ] Phân biệt load và concentration.
- [ ] Phân biệt pha hòa tan và pha hạt khi cần.
- [ ] Có đơn vị, nguồn, giả định và giới hạn.
- [ ] Có link liên thế giới và biến truyền.
- [ ] Có test cân bằng khối lượng/logic nếu mô hình cho phép.

## 7. Phụ thuộc
T014–T017 cung cấp cân bằng, vận chuyển, chỉ số và nguồn thải; T021 quyết định mô hình. Liên kết trực tiếp TERRA/NOVA/ATMOS qua T010 và T113.
