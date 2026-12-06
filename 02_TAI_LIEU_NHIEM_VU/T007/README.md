# T007 — Data Provenance & Assumption Register

## 1. Thông tin và yêu cầu gốc
| Trường | Giá trị |
|---|---|
| Nhóm | Nền tảng toàn dự án |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Data Provenance & Assumption Register |

**Mô tả gốc:** Thiết lập quy tắc ghi nguồn và phân loại dữ liệu: quan trắc thực tế, dữ liệu mô hình, dữ liệu suy diễn, giả định và giá trị minh họa. Ghi nguồn, năm, độ phân giải, đơn vị, giấy phép và độ bất định.

**Nghiệm thu gốc:** Mọi biến khoa học sử dụng trong mô hình đều truy được nguồn hoặc được gắn nhãn giả định/minh họa. Không trình bày dữ liệu giả định như số liệu quan trắc.

## 2. Khái niệm
Data provenance (nguồn gốc dữ liệu) ghi lại dữ liệu đến từ đâu, ai tạo, thời điểm nào và đã qua xử lý gì. Assumption register (sổ đăng ký giả định) ghi những lựa chọn chưa được xác minh nhưng đang được dùng để xây dựng/chạy mô hình. Mục tiêu là để người đọc phân biệt bằng chứng thực tế với đầu vào dựng cho demo.

## 3. Phân loại dữ liệu bắt buộc
| Nhãn | Ý nghĩa | Quy tắc |
|---|---|---|
| OBSERVED | Quan trắc/đo thực tế | Ghi thiết bị/phương pháp, thời gian, nguồn |
| MODEL_OUTPUT | Kết quả từ mô hình | Ghi tên và phiên bản mô hình, cấu hình |
| DERIVED | Dữ liệu suy diễn từ nguồn khác | Ghi input và phép biến đổi |
| ASSUMPTION | Giả định chưa xác minh | Ghi lý do, phạm vi và cách kiểm tra |
| ILLUSTRATIVE | Giá trị dựng để minh họa | Gắn nhãn rõ trong UI và báo cáo |

Không đổi nhãn để kết quả trông đáng tin hơn. Dữ liệu import vào GAMA không tự trở thành dữ liệu quan trắc.

## 4. Metadata cần lưu
Data ID; tên biến/dataset; mô tả; phân loại; tác giả/tổ chức; URL/DOI; năm dữ liệu/năm công bố; ngày tải; license; khu vực; CRS; độ phân giải; timestep; đơn vị; phương pháp thu thập; xử lý đã làm; missing/nodata; uncertainty; version; đường dẫn/checksum; task/model sử dụng; owner.

Với giả định, bổ sung: Assumption ID, nội dung, lý do, biến ảnh hưởng, giá trị/khoảng, phạm vi, mức độ nhạy, người chấp thuận, cách kiểm tra, ngày xem xét lại và trạng thái OPEN/ACCEPTED/REJECTED/REPLACED.

## 5. Quy trình
1. Thu thập biến/dataset từ dossier, GAMA, GIS và interface.
2. Truy nguồn đến tài liệu/trang dữ liệu gốc, không chỉ ghi tên website.
3. Ghi đơn vị, CRS, độ phân giải và timestep đúng theo nguồn.
4. Ghi mọi bước lọc, nội suy, reprojection, resampling, aggregation và unit conversion.
5. Gán một trong năm nhãn; nếu một bảng có nhiều loại trường thì phân loại ở cấp cột/biến.
6. Ghi uncertainty hoặc nêu rõ chưa định lượng; không tự bịa khoảng sai số.
7. Gắn nhãn ILLUSTRATIVE tại nơi người chơi nhìn thấy.
8. Khi nguồn/model đổi, tăng version và ghi change log.

## 6. Ví dụ cấu trúc (minh họa, không phải dữ liệu dự án)
Một bản ghi có thể gồm: DATA-AQUA-001; variable=water_discharge; class=OBSERVED; unit=m3/s; source=URL/DOI; spatial=river station; temporal=daily; license=...; processing=none; uncertainty=as reported. Nếu chưa có nguồn, tạo ASSUMPTION hoặc ILLUSTRATIVE thay vì điền nguồn giả.

## 7. Tiêu chí nghiệm thu
- [ ] Mọi biến dùng trong mô hình có provenance hoặc nhãn ASSUMPTION/ILLUSTRATIVE.
- [ ] Có tác giả/tổ chức, năm, URL/DOI và ngày truy cập khi phù hợp.
- [ ] Có đơn vị, CRS/độ phân giải/timestep nếu áp dụng.
- [ ] Có mô tả phép xử lý và input gốc.
- [ ] Có license và giới hạn sử dụng.
- [ ] Có uncertainty hoặc ghi rõ chưa định lượng.
- [ ] Giá trị minh họa được gắn nhãn rõ.
- [ ] Có version và lịch sử cập nhật.

## 8. Phụ thuộc và bàn giao
Phối hợp T006/T009; cung cấp đầu vào cho T111, T114 và T126. Bàn giao register có thể tra cứu, quy tắc thêm dataset và danh sách các biến chưa có nguồn xác minh.
