# T040 — Sediment Export Interface

## 1. Thông tin và yêu cầu gốc
| Nhóm | TERRA – Đất & lưu vực |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Sediment Export Interface |

**Mô tả gốc:** Xây dựng đầu ra runoff/sediment yield để truyền sang AQUA. Xác định vị trí dòng chảy đi vào sông/hồ, đơn vị tải lượng và timestep.

**Nghiệm thu gốc:** Có đơn vị, timestep, vị trí nhận, mapping không gian và uncertainty. AQUA có thể đọc dữ liệu mà không nhầm sediment load với concentration.

## 2. Mục tiêu
T040 là hợp đồng đầu ra từ TERRA sang AQUA. Runoff là dòng chảy mặt; sediment yield là lượng trầm tích được tạo/đưa ra khỏi đơn vị không gian theo định nghĩa mô hình; sediment load là khối lượng trầm tích đi qua mặt cắt trong một đơn vị thời gian. Concentration là khối lượng trên thể tích nước. Bốn khái niệm không được dùng thay thế nhau.

## 3. Đặc tả interface
Link ID; producer model; receiver AQUA reach/lake; variable; value; unit; spatial ID/geometry; timestep; simulation time; aggregation; source class; uncertainty; schema version; missing-data flag.

## 4. Quy trình
1. Xác định output thực sự có từ mô hình TERRA/SWAT+/erosion model.
2. Chốt biến và định nghĩa; phân biệt soil loss, sediment yield, sediment load, concentration.
3. Xác định vị trí outlet hoặc điểm nhập sông/hồ.
4. Mapping sub-basin/outlet sang reach AQUA; ghi CRS và phương pháp.
5. Chuẩn hóa đơn vị và thời gian; nếu cần chuyển đổi, ghi công thức.
6. Xác định timestep của TERRA và AQUA; quy tắc aggregate/resample.
7. Gắn provenance, uncertainty và trạng thái dữ liệu.
8. Tạo test payload và đối chiếu giá trị trước/sau mapping.
9. Kiểm tra missing, out-of-range, duplicated message và vùng không có receiver.

## 5. Tiêu chí nghiệm thu
- [ ] Có định nghĩa rõ biến truyền.
- [ ] Có unit và timestep.
- [ ] Có vị trí nhận và spatial mapping.
- [ ] Có uncertainty/provenance.
- [ ] Không nhầm sediment load với concentration.
- [ ] Có schema/version và test.
- [ ] AQUA đọc được payload hoặc có test parser độc lập.

## 6. Phụ thuộc
T037 xác định watershed/outlet; T039 hoặc mô hình xói mòn cung cấp output; T010/T009 định nghĩa protocol/variable; T113 triển khai adapter; AQUA nhận ở T018/T024.
