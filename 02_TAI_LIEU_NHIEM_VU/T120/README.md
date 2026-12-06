# T120 — Cross-world Impact Propagation Model

## 1. Thông tin và yêu cầu gốc
| Nhóm | Liên kết 8 thế giới & đánh giá đánh đổi |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Cross-world Impact Propagation Module |

**Mô tả gốc:** Triển khai cơ chế truyền tác động giữa các mô hình. Khi một thế giới thay đổi trạng thái, adapter phải chuyển các biến liên quan sang thế giới nhận. Xử lý đơn vị, thời gian, vị trí và thứ tự cập nhật.

**Nghiệm thu gốc:** Ít nhất một chuỗi liên kết chạy được từ thế giới nguồn đến thế giới nhận. Có test dữ liệu đầu vào/đầu ra, chuyển đổi đơn vị và timestep. Không chỉ vẽ mũi tên kết nối trên giao diện.

## 2. Mục tiêu
T120 biến causal link thành luồng dữ liệu thực thi. Khi state của producer thay đổi, module phải tạo payload đúng schema, chuyển đổi đơn vị/không gian/thời gian và cập nhật consumer theo thứ tự xác định. Mục tiêu tối thiểu là một link end-to-end chạy được, không cần tích hợp tất cả cặp world cùng lúc.

## 3. Kiến trúc module
Trigger/source update; producer output reader; schema validator; unit converter; spatial mapper; temporal aligner; uncertainty/provenance handler; consumer updater; acknowledgement/logging. Mỗi bước phải có input/output và lỗi xác định.

## 4. Quy trình triển khai
1. Chọn edge từ T119 và interface T010.
2. Chốt variable schema T009/T110.
3. Xác định trigger và thời điểm phát dữ liệu.
4. Implement producer extraction và consumer update.
5. Thực hiện unit conversion, spatial mapping và timestep alignment.
6. Bảo toàn source class/uncertainty.
7. Xử lý duplicate, stale, missing và out-of-order messages.
8. Tạo test input/output với giá trị biết trước.
9. Chạy end-to-end và ghi log tại producer, adapter, consumer.
10. Kiểm tra vòng lặp phản hồi ngoài ý muốn và thứ tự cập nhật.

## 5. Tiêu chí nghiệm thu
- [ ] Ít nhất một chuỗi liên kết chạy end-to-end.
- [ ] Có schema/unit/spatial/time mapping.
- [ ] Có test đầu vào/đầu ra và conversion.
- [ ] Có log/acknowledgement và error handling.
- [ ] Có provenance/uncertainty.
- [ ] Không chỉ là mũi tên UI hoặc dữ liệu hard-code.

## 6. Phụ thuộc
T010/T009/T110–T113 và causal map T119; kiểm thử toàn chuỗi tại T128.
