# T007 — Quy định nguồn gốc dữ liệu và quản lý giả định

## 1. Mục đích

Quy định cách ghi nhận nguồn gốc dữ liệu (data provenance) và giả định (assumption) để mọi thành viên có thể lần ngược một biến hoặc con số về nguồn tạo ra nó.

Nguyên tắc cốt lõi: **không có nguồn truy xuất được thì không được trình bày như dữ liệu quan trắc đã xác minh.** Ghi rõ điều chưa biết tốt hơn điền một thông tin có vẻ hợp lý nhưng không có bằng chứng.

## 2. Phạm vi áp dụng

Áp dụng cho dataset GIS/raster/vector, bảng quan trắc, time series, dữ liệu khảo sát, biến và tham số GAMA, dữ liệu suy diễn, đầu ra mô hình, giá trị dùng trong Unity/VR và số liệu trong dossier/báo cáo.

T007 quản lý provenance ở cấp dataset và/hoặc biến/cột. Nếu các cột trong cùng file có nguồn, đơn vị hoặc cách xử lý khác nhau, phải tách bản ghi theo cột/biến hoặc tạo bản ghi con liên kết về dataset cha.

## 3. Phân loại bằng chứng

| Class | Khi nào dùng | Bằng chứng tối thiểu |
|---|---|---|
| OBSERVED | Giá trị được đo/quan sát từ thế giới thực | Tổ chức/nhóm thu thập; phương pháp/thiết bị; địa điểm; thời gian; tài liệu hoặc file gốc |
| MODEL_OUTPUT | Giá trị do một mô hình tính ra | Model ID/version; run ID; cấu hình; input IDs; seed nếu có; thời điểm chạy |
| DERIVED | Giá trị tính hoặc biến đổi từ dữ liệu khác | Parent Data IDs; công thức/thuật toán; đơn vị đầu vào/đầu ra; phiên bản xử lý |
| ASSUMPTION | Điều tạm chấp nhận nhưng chưa được xác minh | Assumption ID; lý do; phạm vi; giá trị/khoảng nếu có; cách kiểm tra; owner |
| ILLUSTRATIVE | Giá trị giả lập chỉ để minh họa hoặc thử nghiệm | Nhãn hiển thị; mục đích demo; phạm vi sử dụng; chỉ dẫn không dùng làm bằng chứng thực tế |

### 3.1. Quy tắc gán nhãn

1. Không gán nhãn theo nơi lưu file hoặc phần mềm đã import.
2. Nếu một biến có nhiều nguồn hoặc nhiều giai đoạn xử lý, ghi provenance chain thay vì gộp thành một nguồn chung.
3. Một giá trị tổng hợp từ dữ liệu đo và giả định phải khai báo phụ thuộc vào cả hai; không gắn nhãn OBSERVED đơn thuần.
4. Khi đầu ra mô hình được xử lý tiếp, bản ghi mới là DERIVED và phải trỏ về MODEL_OUTPUT nguồn.
5. Khi chưa xác định được nguồn, không đoán. Đánh dấu chưa truy xuất được và chặn việc dùng nó làm bằng chứng thực tế.
6. ILLUSTRATIVE phải được nhận biết ngay ở giao diện và báo cáo, không chỉ nằm trong metadata nội bộ.

## 4. Metadata bắt buộc

Mỗi bản ghi dữ liệu cần có ID ổn định, tên/mô tả, class bằng chứng, tác giả/tổ chức, năm dữ liệu và năm công bố nếu có, URL/DOI hoặc đường dẫn nội bộ, ngày truy cập/tải, phiên bản, license, khu vực, CRS, độ phân giải/phạm vi không gian, thời gian bao phủ, timestep, đơn vị, phương pháp thu thập, mọi bước xử lý, missing/nodata, uncertainty, nơi sử dụng và owner.

Xem [Metadata Schema](T007_Metadata_Schema.md) để biết ý nghĩa và điều kiện áp dụng của từng trường.

## 5. Provenance chain — ghi lại đường đi dữ liệu

Một chuỗi điển hình:

`Nguồn gốc → bản tải về → bước xử lý → dataset/biến sử dụng → mô hình hoặc giao diện`

Ví dụ giả định: dữ liệu lưu lượng từ một nguồn → tải bản CSV → lọc giá trị lỗi → đổi đơn vị → tính tải lượng → đưa vào mô hình. Mỗi bước phải ghi công cụ/phiên bản, tham số xử lý và đầu vào. Không ghi “đã làm sạch” nếu không nói đã làm gì.

Với dữ liệu DERIVED, phải ghi Parent Data IDs và phép biến đổi đủ để người khác tái tạo. Với MODEL_OUTPUT, phải ghi model version và run configuration. Nếu thiếu run ID hoặc cấu hình, nêu rõ giới hạn tái lập.

## 6. License và quyền sử dụng

- “Có thể xem/tải miễn phí” không đồng nghĩa được phép tái phân phối hoặc dùng thương mại.
- Ghi tên license/điều khoản chính xác và URL điều khoản nếu có.
- Nếu license chưa rõ, dùng `PENDING_REVIEW`; không tự chọn CC BY, MIT hay public domain.
- Nếu dữ liệu có điều kiện attribution, share-alike, non-commercial hoặc hạn chế khác, ghi lại điều kiện và nơi cần hiển thị attribution.
- Không đưa dữ liệu cá nhân/nhạy cảm vào repository công khai nếu chưa có cơ sở pháp lý và quy trình bảo vệ phù hợp.

## 7. Không gian, thời gian và đơn vị

- Dùng ISO 8601 cho ngày/giờ; timestamp phải có timezone khi thời điểm cụ thể quan trọng.
- Ghi CRS bằng mã/tên xác định được (ví dụ EPSG code nếu nguồn có).
- Phân biệt spatial support: điểm đo, tuyến, polygon, raster cell, lưới hay vùng tổng hợp.
- Ghi spatial resolution đúng theo nguồn; không tự suy ra độ chính xác từ kích thước pixel.
- Ghi temporal support: tức thời, trung bình ngày, tổng tháng, mùa, năm hoặc khoảng khác.
- Ưu tiên SI; nếu dùng đơn vị khác phải ghi phép đổi.
- Không coi concentration, load, stock và rate/flux là cùng một đại lượng.

## 8. Missing data và uncertainty

Phân biệt:
- `NOT_REPORTED`: nguồn không công bố thông tin đó.
- `NOT_ASSESSED`: nhóm chưa đánh giá.
- `NOT_APPLICABLE`: trường thực sự không áp dụng.
- Để trống: chưa nhập/chưa biết; không được dùng thay cho ba trạng thái trên.

Uncertainty có thể đến từ phép đo, lấy mẫu, tham số, cấu trúc mô hình, kịch bản hoặc tính đại diện không gian/thời gian. Chỉ ghi con số sai số khi có nguồn/phương pháp. Nếu chưa định lượng, ghi `NOT_ASSESSED` hoặc `NOT_REPORTED` và nêu lý do.

Không tự đặt “±5%” hoặc khoảng tin cậy để làm hồ sơ trông đầy đủ.

## 9. Assumption Register

Mọi giả định ảnh hưởng đến biến, tham số, cơ chế, điều kiện biên hoặc kết luận phải có Assumption ID riêng.

Mỗi giả định cần nội dung cụ thể, lý do phải dùng, biến/mô hình/kết luận bị ảnh hưởng, giá trị hoặc khoảng và đơn vị nếu có, phạm vi áp dụng, mức ảnh hưởng nếu giả định sai (LOW/MEDIUM/HIGH/UNKNOWN) cùng lý do, cách kiểm tra, owner, người chấp thuận nếu có, ngày xem xét lại và trạng thái OPEN/ACCEPTED/REJECTED/REPLACED.

`ACCEPTED` chỉ có nghĩa giả định được chấp nhận tạm thời cho phạm vi sử dụng đã nêu; không biến giả định thành quan trắc. Khi có dữ liệu tốt hơn, tạo bản ghi thay thế và giữ lịch sử, không xóa dấu vết cũ.

## 10. Kiểm soát thay đổi và version

- Data ID/Assumption ID ổn định, không tái sử dụng.
- Thay đổi nội dung/nguồn/phạm vi có ý nghĩa phải tăng version và ghi change log.
- Thay đổi semantics, đơn vị hoặc phạm vi sử dụng có thể ảnh hưởng downstream; phải thông báo consumer.
- Không ghi đè dữ liệu gốc; giữ raw source bất biến nếu license và dung lượng cho phép.
- Ghi checksum (ví dụ SHA-256) cho file quan trọng để nhận biết thay đổi.
- Lưu liên kết tới commit, release hoặc đường dẫn canonical theo T005.

## 11. Quy trình vận hành

1. Xác định dataset/biến/giả định cần dùng.
2. Tìm nguồn gốc ban đầu và lưu bằng chứng truy xuất.
3. Tạo Data ID hoặc Assumption ID.
4. Điền register; không tự suy đoán metadata thiếu.
5. Ghi phép xử lý và provenance chain.
6. Kiểm tra license, đơn vị, CRS, thời gian và uncertainty.
7. Gắn Data ID/Assumption ID vào T006 dossier, T009 variable dictionary và T010 interface khi áp dụng.
8. Review trước khi dùng cho kết luận hoặc phát hành.
9. Cập nhật khi nguồn, file, model hoặc license thay đổi.

## 12. Trách nhiệm

| Vai trò | Trách nhiệm |
|---|---|
| Data owner | Tạo/cập nhật bản ghi, bảo đảm nguồn và metadata truy xuất được |
| Model owner | Khai báo input IDs, model version, run config và output provenance |
| GIS/data processor | Ghi CRS, resolution, resampling, reprojection, aggregation và unit conversion |
| Scientific reviewer | Đánh giá tính phù hợp của nguồn, phương pháp, giả định và giới hạn |
| Project/task owner | Chốt quyền sử dụng và phạm vi phát hành khi cần |

Một người có thể kiêm nhiều vai trò, nhưng phải ghi rõ vai trò khi review. Người tạo bản ghi không được mô tả self-review như independent review.

## 13. Điều kiện chặn phát hành

Không dùng dữ liệu làm bằng chứng hoặc phát hành ra ngoài nếu không xác định được nguồn/owner và không có nhãn ASSUMPTION/ILLUSTRATIVE phù hợp; license chưa rõ hoặc không cho phép cách sử dụng dự kiến; đơn vị/CRS/time support không rõ đến mức có thể làm sai kết luận; dữ liệu cá nhân/nhạy cảm chưa được xử lý; giá trị minh họa có nguy cơ bị hiểu nhầm; hoặc giả định ảnh hưởng lớn chưa được khai báo.

## 14. Liên kết chuẩn

- T006: World Scientific Dossier — Data Inventory và evidence labels.
- T008: Scientific Review Process — review nội dung khoa học.
- T009: Canonical Variable Dictionary — định danh và semantics biến.
- T010: Cross-world Data/Causal Interface — truyền provenance và uncertainty.
- T005: Repository & Folder Convention — vị trí lưu trữ và versioning.


## 15. Cơ sở tham chiếu và giới hạn áp dụng

T007 sử dụng các tài liệu tham chiếu theo mapping tại [T007_Standards_References_Mapping.md](T007_Standards_References_Mapping.md). Các nhóm chính:

- W3C PROV-DM/PROV-O: mô hình hóa entity, activity, agent và quan hệ nguồn gốc/biến đổi.
- DCMI và DataCite: mô tả, định danh và trích dẫn tài nguyên/dataset.
- FAIR: nguyên tắc quản trị để tăng khả năng tìm thấy, truy cập, liên thông và tái sử dụng; không phải chứng nhận độ chính xác.
- ISO 19115-1 và ISO 19157-1: metadata và chất lượng dữ liệu địa lý khi áp dụng.
- JCGM GUM: đánh giá/biểu diễn uncertainty của phép đo; không được mặc định áp dụng như mô hình uncertainty cho mọi mô phỏng.
- Creative Commons: nhận diện điều khoản nội dung được cấp phép CC; SPDX chủ yếu phục vụ định danh license phần mềm, không thay thế kiểm tra license dữ liệu.

Các evidence class, trạng thái, ID và cổng phát hành trong T007 là **quy ước nội bộ của dự án**, không phải các nhãn bắt buộc do những tài liệu trên quy định. Không tuyên bố T007/dataset tuân thủ đầy đủ tiêu chuẩn nếu chưa thực hiện mapping kỹ thuật, kiểm tra tương ứng và review có bằng chứng.

## 16. Cổng duyệt dữ liệu nâng cao

Một bản ghi chỉ được chuyển sang APPROVED_FOR_SPECIFIED_USE (hoặc trạng thái APPROVED hiện hành, với phạm vi sử dụng ghi rõ) khi có đủ bằng chứng phù hợp:

1. Nguồn và phiên bản sản phẩm cụ thể có thể truy xuất.
2. License/terms và quyền sử dụng dự kiến đã được kiểm tra; lưu URL bằng chứng và trạng thái review.
3. Chất lượng dữ liệu được đánh giá theo mục đích sử dụng; nêu chiều chất lượng, phương pháp và tiêu chí.
4. Tính đại diện không gian/thời gian được xem xét; độ phân giải không bị nhầm với độ chính xác.
5. Uncertainty được mô tả theo nguồn/phương pháp; phân biệt NOT_REPORTED với NOT_ASSESSED.
6. Có reviewer, ngày review và đường dẫn bằng chứng. Self-review không được ghi là independent review.

Nếu một điều kiện không áp dụng, ghi NOT_APPLICABLE và lý do; không bỏ trống để tạo cảm giác đã kiểm tra.
