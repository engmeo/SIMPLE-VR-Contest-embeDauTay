# T058 — ATMOS Scenario Comparison

## 1. Thông tin và yêu cầu gốc
| Nhóm | ATMOS – Khí quyển & ô nhiễm |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | ATMOS Scenario Comparison |

**Mô tả gốc:** So sánh các kịch bản giảm giao thông, kiểm soát nguồn thải, thay đổi hoạt động công nghiệp hoặc điều kiện khí tượng. Theo dõi thay đổi phát thải, nồng độ và vùng phơi nhiễm.

**Nghiệm thu gốc:** Có baseline và kịch bản can thiệp; ghi rõ nguồn dữ liệu, mô hình và giới hạn. Không trình bày dữ liệu CAMS/ERA5 như dự báo phát tán cục bộ đã được kiểm chứng.

## 2. Mục tiêu
T058 so sánh phát thải, nồng độ mô hình và vùng phơi nhiễm giữa baseline và phương án can thiệp. Cần tách tác động do emission change khỏi thay đổi khí tượng. Dữ liệu CAMS/ERA5 có thể làm dữ liệu nền/forcing tùy mục đích, nhưng không tự chứng minh nồng độ cục bộ tại từng con phố.

## 3. Kịch bản
Giảm giao thông; kiểm soát nguồn công nghiệp; thay đổi nhiên liệu/công nghệ; thay đổi hoạt động/giờ vận hành; hoặc kịch bản khí tượng riêng để phân tích độ nhạy. Không thay đồng thời mọi biến nếu mục tiêu là xác định tác động của một chính sách.

## 4. Quy trình
1. Chốt baseline emission inventory T054, forcing T052 và domain T051.
2. Chọn policy/action từ T057.
3. Tạo scenario với thay đổi được ghi rõ; giữ phần còn lại cố định.
4. Chạy mô hình T055 hoặc phương pháp screening đã chọn.
5. So sánh emission, concentration và exposure T056 theo cùng unit/resolution.
6. Phân tích nhóm dân cư/khu vực hưởng lợi và còn phơi nhiễm.
7. Ghi chi phí, tính khả thi, uncertainty và dữ liệu thiếu.
8. Nếu thay đổi khí tượng, báo cáo tách riêng với tác động chính sách.
9. Ghi model/data version và run ID.

## 5. Tiêu chí nghiệm thu
- [ ] Có baseline và ít nhất một scenario intervention.
- [ ] Có input, model và nguồn rõ.
- [ ] Tách emission, concentration và exposure.
- [ ] So sánh cùng đơn vị/thang không gian/thời gian.
- [ ] Ghi rõ giới hạn CAMS/ERA5 và mô hình cục bộ.
- [ ] Có uncertainty và bằng chứng tái lập.
- [ ] Không trình bày kết quả chưa validation như dự báo chắc chắn.

## 6. Phụ thuộc
Dựa trên T051–T057; kết nối ENERGIA/NOVA qua T010/T113 và được kiểm tra trong T124/T128.
