# T105 — Simulation Visualization

## 1. Thông tin và yêu cầu gốc
| Nhóm | Unity/XR – Môi trường & tương tác |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Simulation Visualization Adapter |

**Mô tả gốc:** Viết adapter hiển thị agents, geometry, terrain, water và trạng thái biến từ GAMA. Xác định cách biểu diễn biến số thành màu sắc, đồ thị hoặc trạng thái trực quan.

**Nghiệm thu gốc:** Giá trị state được hiển thị đúng; cập nhật không gây giật đáng kể; có thể kiểm tra dữ liệu hiển thị với dữ liệu mô hình.

## 2. Mục tiêu
Visualization adapter chuyển state/event/geometry từ GAMA sang biểu diễn Unity. Adapter phải giữ đúng ID, unit, timestamp và mapping; UI không tự diễn giải hoặc đổi đơn vị âm thầm. Người chơi cần hiểu giá trị đang xem là gì và nó đến từ đâu.

## 3. Mapping dữ liệu → hình ảnh
Agent state → vị trí/màu/animation; geometry → mesh/line/polygon; scalar variable → color ramp/bar/label; time series → chart; event → notification/highlight. Mỗi encoding cần legend, unit, range và missing-data style. Không dùng màu tùy ý làm người chơi hiểu nhầm mức độ.

## 4. Quy trình
1. Chốt schema/state variables từ T009/T110.
2. Xác định producer/consumer và payload từ GAMA.
3. Tạo mapping ID từ agent/geometry sang Unity object.
4. Chọn visual encoding theo loại dữ liệu và dải giá trị.
5. Xử lý update frequency, interpolation và stale data.
6. Tách state thật, model output và illustrative values.
7. Test known input values và đối chiếu UI với payload/log.
8. Đo update latency/frame impact và tối ưu batch/object pooling nếu cần.
9. Ghi lỗi mapping và cách tái hiện.

## 5. Tiêu chí nghiệm thu
- [ ] Đúng object/agent và đúng state.
- [ ] Unit, timestamp và range được giữ.
- [ ] Có legend/label và xử lý missing.
- [ ] UI hiển thị khớp payload mẫu.
- [ ] Cập nhật không gây giật đáng kể theo target.
- [ ] Có log/test đối chiếu.

## 6. Phụ thuộc
T092 geometry, T093 interaction, T110 schema, T112 transport và T103 rendering.
