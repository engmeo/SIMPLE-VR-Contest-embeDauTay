# T114 — Scientific QA

## 1. Thông tin và yêu cầu gốc
| Nhóm | QA, Learning Design & Documentation |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Scientific Validation Report |

**Mô tả gốc:** Đối chiếu output mô hình với literature, observations hoặc expert review. Ghi rõ phần nào đã validation, phần nào chỉ kiểm tra logic hoặc mới là minh họa.

**Nghiệm thu gốc:** Phân biệt validation thật với face validity/demo logic. Có nguồn tham chiếu, sai số hoặc giới hạn được ghi nhận.

## 2. Mục tiêu
Scientific QA kiểm tra mức độ đáng tin cậy khoa học của dữ liệu, cơ chế, tham số và output. Verification là kiểm tra model/code thực hiện đúng đặc tả; validation là đối chiếu mức phù hợp với quan sát/thực tế; face validity là đánh giá sơ bộ xem kết quả có vẻ hợp lý. Ba mức không được đánh đồng.

## 3. Phạm vi kiểm tra
Conceptual model; data provenance; units; equations/rules; parameter sources; boundary conditions; conservation checks; output comparison; uncertainty; expert review; interpretation/UI labels.

## 4. Quy trình
1. Lập danh sách model/output cần review theo từng world.
2. Ghi intended purpose và domain of validity.
3. Kiểm tra source, units, assumptions và version.
4. Kiểm tra logic/công thức bằng test độc lập.
5. Tìm reference observations/literature phù hợp scale và thời gian.
6. Chọn metric so sánh; ghi công thức, unit và sample.
7. Báo cáo bias/error/range nếu dữ liệu cho phép.
8. Ghi reviewer và phản biện; nếu không có thì ghi khoảng trống.
9. Phân loại trạng thái: verified logic, face-validity checked, calibrated, validated hoặc illustrative only.
10. Ghi các kết luận không được phép suy ra.

## 5. Tiêu chí nghiệm thu
- [ ] Có danh sách model và intended purpose.
- [ ] Có nguồn tham chiếu/observations hoặc ghi rõ không có.
- [ ] Có metric/sai số hoặc giải thích giới hạn.
- [ ] Phân biệt verification, face validity và validation.
- [ ] Có review record và issue list.
- [ ] Không tuyên bố validated khi chỉ kiểm tra logic.

## 6. Phụ thuộc
T007 provenance; T008 review; T088 evaluation protocol; mọi world model T013–T082; T128 cross-world acceptance.
