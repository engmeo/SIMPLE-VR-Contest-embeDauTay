# T037 — Watershed Delineation

## 1. Thông tin và yêu cầu gốc
| Nhóm | TERRA – Đất & lưu vực |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Watershed Delineation Package |

**Mô tả gốc:** Phân định watershed/sub-basin, mạng sông, độ dốc và các đơn vị phản ứng thủy văn nếu mô hình yêu cầu. Chọn ngưỡng tạo mạng sông phù hợp với độ phân giải dữ liệu.

**Nghiệm thu gốc:** Ranh giới lưu vực có thể kiểm tra; mô tả ngưỡng, phương pháp và sai số. Các lớp sông/lưu vực không có lỗi hình học trọng yếu.

## 2. Mục tiêu
Watershed delineation (phân định lưu vực) xác định vùng địa hình mà nước mặt chảy về một outlet (cửa ra) xác định. Sub-basin là tiểu lưu vực; stream network là mạng dòng/sông trích xuất từ DEM. Kết quả phụ thuộc DEM, vị trí outlet, thuật toán và ngưỡng accumulation.

## 3. Quy trình
1. Dùng DEM đã kiểm tra ở T036.
2. Xác định outlet dựa trên trạm đo, điểm nhập sông hoặc vùng nhận cần nghiên cứu.
3. Snap outlet vào mạng dòng phù hợp; ghi khoảng dịch chuyển.
4. Chọn thuật toán flow direction và threshold tạo stream network; giải thích ngưỡng.
5. Trích xuất watershed và sub-basin.
6. Tạo lớp stream network, slope và hydrologic response units nếu mô hình yêu cầu.
7. Kiểm tra ranh giới với bản đồ địa hình, sông và dữ liệu tham chiếu.
8. Kiểm tra geometry validity, sliver, gap, multipart và CRS.
9. Thử độ nhạy với outlet/threshold khác nhau.
10. Lưu quy trình, thông số và kết quả.

## 4. Đầu ra cần có
Polygon watershed/sub-basin; stream network; outlet points; slope layer; HRU nếu có; CRS; threshold; algorithm; DEM version; QA report; uncertainty.

## 5. Tiêu chí nghiệm thu
- [ ] Có outlet và căn cứ chọn vị trí.
- [ ] Ranh giới lưu vực có thể kiểm tra.
- [ ] Có threshold/algorithm và giải thích lựa chọn.
- [ ] Có QA hình học và đối chiếu địa hình.
- [ ] Có đánh giá độ nhạy/sai số.
- [ ] Lớp sông/lưu vực cùng CRS và mapping.

## 6. Phụ thuộc
T036 là đầu vào bắt buộc; T038/T039 dùng watershed cho forcing và SWAT+; T040 dùng outlet/sub-basin để xuất sediment.
