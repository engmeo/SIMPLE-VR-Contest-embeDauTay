# T055 — Dispersion Model Selection

## 1. Thông tin và yêu cầu gốc
| Nhóm | ATMOS – Khí quyển & ô nhiễm |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Dispersion Model Method Note |

**Mô tả gốc:** Đánh giá khả năng sử dụng AERMOD, CALPUFF hoặc phương pháp khác theo quy mô và loại nguồn phát thải. Chỉ chọn mô hình khi có đủ dữ liệu khí tượng, nguồn phát thải và thông tin địa hình cần thiết.

**Nghiệm thu gốc:** Có lý do lựa chọn, yêu cầu dữ liệu, phạm vi áp dụng và giới hạn. Không dùng tên mô hình để tạo cảm giác chính xác khi chưa có đầu vào phù hợp.

## 2. Mục tiêu
Dispersion model (mô hình phát tán) ước tính cách chất ô nhiễm lan truyền trong khí quyển dựa trên nguồn phát thải, khí tượng, địa hình và giả định của mô hình. AERMOD thường phục vụ đánh giá phát tán nguồn gần/ổn định trong điều kiện áp dụng của nó; CALPUFF là mô hình puff không ổn định theo thời gian/không gian cho các ứng dụng phù hợp. Không chọn theo độ nổi tiếng.

## 3. Tiêu chí chọn
Scale/domain; point/line/area source; terrain complexity; meteorological data availability; pollutant chemistry; temporal variability; receptor resolution; licensing/installation; computational cost; validation data.

## 4. Quy trình
1. Chốt câu hỏi và nguồn từ T054.
2. Xác định pollutant và yêu cầu hóa học từ T053.
3. Đánh giá forcing T052 và địa hình/domain T051.
4. So sánh các mô hình theo giả định, loại nguồn, scale và dữ liệu bắt buộc.
5. Lập data-readiness checklist; đánh dấu đầu vào thiếu.
6. Chọn mô hình hoặc kết luận chưa đủ điều kiện.
7. Nếu thử nghiệm, lưu version, configuration, sample input và log.
8. Ghi rõ output nào là screening/illustrative và output nào có thể đối chiếu.
9. Không tuyên bố độ chính xác khi chưa validation.

## 5. Tiêu chí nghiệm thu
- [ ] Có so sánh phương án mô hình.
- [ ] Có lý do chọn/không chọn.
- [ ] Có danh sách input bắt buộc và mức sẵn sàng.
- [ ] Có scale, source type, assumptions và limitations.
- [ ] Không dùng tên mô hình thay cho bằng chứng phù hợp.
- [ ] Có kế hoạch kiểm tra/validation hoặc nêu rõ thiếu dữ liệu.

## 6. Phụ thuộc
T051/T052 cung cấp domain/forcing; T053/T054 cung cấp chất và nguồn; T056 dùng kết quả nồng độ để đánh giá phơi nhiễm.
