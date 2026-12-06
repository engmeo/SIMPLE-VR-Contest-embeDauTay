# T097 — Remote Sensing

## 1. Thông tin và yêu cầu gốc
| Nhóm | GIS & Remote Sensing – Dữ liệu không gian |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Remote Sensing Layer & Method Note |

**Mô tả gốc:** Tìm và xử lý ảnh Sentinel/Landsat. Chọn chỉ số phù hợp câu hỏi như NDVI, NDWI, NDBI; xử lý mây và chọn thời điểm ảnh.

**Nghiệm thu gốc:** Chỉ số được diễn giải đúng, có cloud mask và ngày ảnh. Không dùng một chỉ số để kết luận vượt quá ý nghĩa của nó.

## 2. Mục tiêu
Remote sensing (viễn thám) dùng cảm biến vệ tinh để thu nhận thông tin bề mặt. NDVI thường phản ánh độ xanh thực vật; NDWI có nhiều biến thể và có thể dùng cho nước/độ ẩm tùy công thức; NDBI thường dùng để làm nổi bật khu vực xây dựng. Chỉ số phổ là proxy, không phải phép đo trực tiếp mọi thuộc tính môi trường.

## 3. Quy trình
1. Chốt câu hỏi, vùng và thời điểm cần quan sát.
2. Chọn Sentinel/Landsat product, sensor, level và band phù hợp.
3. Kiểm tra ngày ảnh, cloud cover, spatial resolution và license.
4. Áp dụng cloud/shadow mask; ghi phương pháp.
5. Áp dụng reflectance scaling/atmospheric correction theo product.
6. Tính chỉ số với công thức và band chính xác; ghi biến thể NDWI nếu dùng.
7. So sánh theo mùa/năm phù hợp; tránh so ảnh ở mùa khác mà không giải thích.
8. Kiểm tra với reference data/ảnh khác nếu có.
9. Ghi giới hạn do mây, pixel mixing, sensor và ngưỡng phân loại.

## 4. Tiêu chí nghiệm thu
- [ ] Có scene ID, ngày ảnh, sensor và product level.
- [ ] Có cloud/shadow mask.
- [ ] Công thức chỉ số và band được ghi.
- [ ] CRS/resolution và xử lý được mô tả.
- [ ] Chỉ số diễn giải trong đúng giới hạn.
- [ ] Có output layer và method note tái lập.

## 5. Phụ thuộc
T094/T095 xử lý CRS/raster; T098 dùng layer; T100 đóng gói cho pipeline.
