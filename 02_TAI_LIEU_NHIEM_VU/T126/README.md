# T126 — Uncertainty & Provenance Propagation

## 1. Thông tin và yêu cầu gốc
| Nhóm | Liên kết 8 thế giới & đánh giá đánh đổi |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Uncertainty & Provenance Propagation Specification |

**Mô tả gốc:** Truyền thông tin về nguồn dữ liệu, giả định, phiên bản mô hình, độ bất định và độ tin cậy theo mỗi liên kết. Nếu đầu vào là minh họa thì đầu ra không được trình bày như dự báo chắc chắn.

**Nghiệm thu gốc:** Mỗi biến liên thế giới có nguồn, trạng thái dữ liệu, uncertainty/confidence và phiên bản. Các kết quả minh họa được gắn nhãn rõ ràng.

## 2. Mục tiêu
T126 đảm bảo mức độ tin cậy không bị “nâng cấp giả” khi dữ liệu đi qua nhiều mô hình. Nếu input là illustrative hoặc assumption thì output downstream phải giữ dấu vết đó. Provenance là nguồn gốc/lịch sử biến đổi; uncertainty là độ bất định; confidence là mức tin cậy theo tiêu chí đã định nghĩa — ba khái niệm liên quan nhưng không đồng nghĩa.

## 3. Metadata phải truyền
Data ID/source; evidence class (OBSERVED/MODEL_OUTPUT/DERIVED/ASSUMPTION/ILLUSTRATIVE); source year/version; processing history; model version; parameter set; uncertainty representation; confidence method; spatial/temporal coverage; transformation history; downstream consumers.

## 4. Quy trình
1. Lấy provenance register T007 và variable dictionary T009.
2. Định nghĩa metadata envelope cho message/schema T110.
3. Mỗi adapter T111/T113 phải giữ source ID và transformation history.
4. Khi kết hợp nhiều nguồn, ghi tất cả nguồn và cách tổng hợp.
5. Khi uncertainty không thể truyền định lượng, ghi trạng thái “not quantified” thay vì bỏ field.
6. Nếu output được tính từ illustrative input, gắn nhãn output phụ thuộc illustrative.
7. Không biến model output thành observation.
8. Định nghĩa cách hiển thị nhãn cho Unity/UI.
9. Test chuỗi nguồn → adapter → consumer và đối chiếu metadata.
10. Ghi version, owner và quy tắc update.

## 5. Tiêu chí nghiệm thu
- [ ] Mỗi biến liên thế giới có source/provenance.
- [ ] Có evidence class và version.
- [ ] Có uncertainty/confidence hoặc ghi rõ chưa định lượng.
- [ ] Transformation history được giữ.
- [ ] Illustrative input không bị trình bày thành forecast chắc chắn.
- [ ] Có test metadata end-to-end.
- [ ] UI/report thể hiện đúng nhãn dữ liệu.

## 6. Phụ thuộc
T007/T009/T010/T110–T113 và T120; kết quả được kiểm tra trong T128.
