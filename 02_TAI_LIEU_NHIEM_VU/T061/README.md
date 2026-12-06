# T061 — Downscaling & Bias Correction

## 1. Thông tin và yêu cầu gốc
| Nhóm | INFERNO – Khí hậu & rủi ro |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Downscaling Methodology Note |

**Mô tả gốc:** Đánh giá có cần hiệu chỉnh sai lệch (bias correction) hoặc thu nhỏ quy mô (downscaling) cho vùng nghiên cứu hay không. Nếu cần, chọn phương pháp và dữ liệu quan trắc tham chiếu.

**Nghiệm thu gốc:** Nêu phương pháp, dữ liệu tham chiếu, giả định và giới hạn. Không coi dữ liệu GCM thô là dự báo địa phương có độ chính xác cao.

## 2. Khái niệm
Downscaling (thu nhỏ quy mô) chuyển thông tin khí hậu từ lưới mô hình thô sang quy mô khu vực/địa phương bằng phương pháp động lực hoặc thống kê. Bias correction (hiệu chỉnh sai lệch) điều chỉnh phân bố mô phỏng dựa trên dữ liệu tham chiếu trong giai đoạn hiệu chỉnh. Hai kỹ thuật không giống nhau và không tự tạo ra độ chính xác vật lý mới.

## 3. Quy trình quyết định
1. So sánh độ phân giải GCM với quy mô câu hỏi T059.
2. Kiểm tra có dữ liệu quan trắc tham chiếu đủ dài và tương thích không.
3. Xác định biến cần hiệu chỉnh và thống kê sai lệch.
4. Chọn phương pháp phù hợp; ghi giả định và yêu cầu dữ liệu.
5. Tách giai đoạn calibration/reference và evaluation nếu dữ liệu cho phép.
6. Kiểm tra ảnh hưởng tới xu thế, cực trị và tính nhất quán vật lý.
7. Ghi uncertainty phát sinh và giới hạn khi áp dụng ngoài vùng/thời kỳ.
8. Nếu không đủ dữ liệu, giữ GCM ở mức regional/global và không tuyên bố local forecast.

## 4. Tiêu chí nghiệm thu
- [ ] Có quyết định cần/không cần downscaling/bias correction.
- [ ] Có phương pháp, nguồn tham chiếu và giả định.
- [ ] Có đánh giá sai lệch trước/sau nếu đã thực hiện.
- [ ] Có kiểm tra xu thế/cực trị và tính nhất quán.
- [ ] Ghi rõ giới hạn và uncertainty.
- [ ] Không gọi GCM thô là dự báo địa phương chính xác.

## 5. Phụ thuộc
T060 cung cấp GCM/SSP; T062 dùng dữ liệu đã chọn để tính chỉ số; T065 truyền forcing sang các thế giới.
