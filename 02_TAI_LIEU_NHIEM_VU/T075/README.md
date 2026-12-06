# T075 — Power System Boundary

## 1. Thông tin và yêu cầu gốc
| Nhóm | ENERGIA – Hệ thống năng lượng |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Power System Boundary Diagram |

**Mô tả gốc:** Xác định ranh giới hệ thống điện: phụ tải, nguồn phát, lưới truyền tải/phân phối, lưu trữ và trao đổi điện. Xác định khu vực và thời gian nghiên cứu.

**Nghiệm thu gốc:** Có thành phần, công suất, thời gian và vùng địa lý. Phân biệt nguồn phát, phụ tải, lưới và storage.

## 2. Mục tiêu
Power system boundary (ranh giới hệ thống điện) xác định các thành phần được tính trong bài toán cung-cầu điện và các trao đổi đi qua biên. Nếu boundary không rõ, cân bằng công suất/năng lượng và giới hạn truyền tải sẽ không thể kiểm tra.

## 3. Thành phần
Generation: nhà máy/nguồn tái tạo; load: nhóm phụ tải; network: bus, line, transformer; storage: battery hoặc dạng lưu trữ khác; import/export: trao đổi ngoài hệ; control/dispatch: đơn vị vận hành. Ghi rõ công suất MW và năng lượng MWh là hai đại lượng khác nhau.

## 4. Quy trình
1. Chọn vùng địa lý, thời gian và câu hỏi hệ thống.
2. Vẽ sơ đồ nguồn phát, phụ tải, bus, đường dây, storage và điểm trao đổi.
3. Ghi công suất định mức, công suất khả dụng và giới hạn nếu có.
4. Xác định timestep và loại bài toán: dispatch theo giờ hay planning dài hạn.
5. Chỉ rõ phần lưới được mô hình hóa và phần tương đương hóa.
6. Ghi dữ liệu thực tế, dữ liệu tổng hợp và giả định.
7. Kiểm tra topology và cân bằng tổng cung-cầu ở mức boundary.
8. Nêu thành phần ngoài phạm vi.

## 5. Tiêu chí nghiệm thu
- [ ] Có vùng địa lý và thời gian.
- [ ] Có generation, load, grid, storage và import/export nếu áp dụng.
- [ ] Có unit và công suất/năng lượng phân biệt.
- [ ] Có sơ đồ kết nối và giới hạn boundary.
- [ ] Có nguồn/assumption và phạm vi bỏ qua.
- [ ] Có kiểm tra logic cung-cầu.

## 6. Phụ thuộc
T075 định hướng T076–T082 và cung cấp ranh giới cho bài toán tối ưu T080.
