# T119 — Cross-world Causal Dependency Map

## 1. Thông tin và yêu cầu gốc
| Nhóm | Liên kết 8 thế giới & đánh giá đánh đổi |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Cross-world Causal Network Diagram |

**Mô tả gốc:** Xây dựng bản đồ nhân quả toàn hệ thống. Với từng liên kết phải chỉ ra: thế giới tạo tác động → quyết định/nguyên nhân → cơ chế truyền → biến thay đổi → thế giới nhận → hậu quả trực tiếp/gián tiếp. Đánh dấu độ tin cậy và điều kiện áp dụng.

**Nghiệm thu gốc:** Có bản đồ các liên kết giữa 8 thế giới. Mỗi mũi tên có cơ chế giải thích, biến truyền và điều kiện áp dụng; không có liên kết chỉ dựa trên suy đoán hoặc trang trí.

## 2. Mục tiêu
T119 là bản đồ phụ thuộc nhân quả giữa các world, không phải sơ đồ chủ đề có các mũi tên tùy ý. Mỗi edge phải trả lời: nguyên nhân nào tạo thay đổi; cơ chế vật lý/xã hội nào truyền nó; biến nào thay đổi; world nào nhận; hậu quả trực tiếp/gián tiếp; trong điều kiện nào quan hệ còn đúng.

## 3. Cấu trúc mỗi edge
Edge ID; source world; decision/driver; mechanism; transmitted variable; unit; spatial mapping; temporal lag; receiving world; direct impact; indirect impact; evidence/source; confidence class; conditions; uncertainty; model/interface status.

## 4. Quy trình xây dựng
1. Thu thập causal graph từng world T029 và các dossier.
2. Liệt kê ứng viên liên kết giữa AQUA, GAIA, TERRA, NOVA, ATMOS, INFERNO, OMEGA, ENERGIA.
3. Với mỗi edge, viết câu nhân quả đầy đủ; nếu không nêu được cơ chế thì không đưa vào map chính.
4. Xác định biến truyền từ T009 và interface T010.
5. Ghi unit, spatial receiver, timestep và lag.
6. Phân loại evidence: literature/observation/model/assumption.
7. Đánh dấu confidence và điều kiện áp dụng; không dùng một mức tin cậy chung không có tiêu chí.
8. Phân biệt edge có cơ sở khoa học, edge mới là giả thuyết và edge đã được code.
9. Rà vòng phản hồi và tác động gián tiếp.
10. Review map cùng người phụ trách các world.

## 5. Tiêu chí nghiệm thu
- [ ] Có map đủ tám world.
- [ ] Mỗi edge có source→mechanism→variable→receiver→impact.
- [ ] Có unit, spatial/time semantics và conditions.
- [ ] Có source/confidence/uncertainty.
- [ ] Phân biệt giả thuyết với link đã triển khai.
- [ ] Không có mũi tên trang trí thiếu cơ chế.

## 6. Phụ thuộc
T006–T010 và world dossiers; đầu vào trực tiếp cho T120/T121/T125/T126.
