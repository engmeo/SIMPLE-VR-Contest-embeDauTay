# T069 — Collection Network Specification

## 1. Thông tin và yêu cầu gốc
| Nhóm | OMEGA – Chất thải & tuần hoàn |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Collection Network Specification |

**Mô tả gốc:** Mô tả tuyến thu gom, điểm tập kết, năng lực xe, tần suất, vùng phục vụ và chi phí. Có thể dùng GIS để phân tích mạng và tuyến đường.

**Nghiệm thu gốc:** Có node/link, capacity, service area và ràng buộc. Các tuyến và năng lực thu gom không mâu thuẫn với lượng chất thải đầu vào.

## 2. Mục tiêu
Collection network (mạng thu gom) mô tả cách chất thải di chuyển từ nơi phát sinh đến điểm tập kết/trung chuyển/xử lý. Node là điểm phát sinh hoặc điểm chuyển; link là tuyến đường; capacity là năng lực xử lý/thu gom tối đa trong một khoảng thời gian.

## 3. Dữ liệu cần có
Generation zones; collection points; transfer stations; treatment facilities; road network; vehicle capacity; route/time; frequency; service area; operating hours; cost/fuel assumptions; source and confidence.

## 4. Quy trình
1. Chốt boundary T067 và lượng/nguồn rác T068.
2. Thu thập điểm phát sinh, điểm tập kết, cơ sở xử lý và mạng đường.
3. Chuẩn hóa node/link ID, CRS và topology.
4. Gán vùng phục vụ cho điểm thu gom/cơ sở.
5. Ghi tải lượng, capacity, tần suất và loại xe nếu có dữ liệu.
6. Kiểm tra tuyến có kết nối, có đường đi và không vượt capacity.
7. Tính khoảng cách/thời gian/chi phí theo phương pháp rõ.
8. Nếu dữ liệu tuyến thiếu, ghi giả định; không gọi tuyến tối ưu là tuyến vận hành thực.
9. Kiểm tra cân bằng lượng rác đi vào và lượng được thu gom.

## 5. Tiêu chí nghiệm thu
- [ ] Có node, link, service area và cơ sở.
- [ ] Có capacity, frequency và constraint.
- [ ] Topology và tuyến kiểm tra được.
- [ ] Lượng thu gom phù hợp lượng phát sinh hoặc phần thiếu được giải thích.
- [ ] Có nguồn/assumption và chi phí.
- [ ] Có QA về tuyến và capacity.

## 6. Phụ thuộc
T067/T068 cung cấp boundary và lượng rác; T070/T071 cần mạng để tính dòng vật liệu và xử lý.
