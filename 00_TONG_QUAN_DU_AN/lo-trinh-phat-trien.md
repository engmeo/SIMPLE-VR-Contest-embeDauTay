# Lộ trình phát triển — 9 giai đoạn

Thứ tự dưới đây là thứ tự phụ thuộc logic. Một số công việc asset/scene có thể chạy song song khi giao diện dữ liệu đã được thống nhất.

| GĐ | Tên | Chuỗi nhiệm vụ | Đầu ra |
|---|---|---|---|
| 01 | Khóa thiết kế dự án | T004 → T005 → T006 → T007 → T009 → T010 → T011 | Kiến trúc, schema, quy tắc kết nối, phạm vi prototype |
| 02 | Làm chủ GAMA/GAML | T083 → T084 → T085 → T086 → T087 → T088 | Mô hình mô phỏng chạy được |
| 03 | Dữ liệu không gian GIS | T094 → T099 → T095 → T096 → T097 → T098 → T100 | Dữ liệu GIS có CRS, raster/vector, sẵn sàng nhập mô hình |
| 04 | Thế giới mẫu AQUA | T013 → T016 → T017 → T014 → T015 → T018 → T019 → T020 → T021 → T022/T023 → T024 | Thế giới mẫu có dữ liệu, cơ chế và kịch bản can thiệp |
| 05 | Kết nối GAMA–Unity/SIMPLE | T110 → T111 → T112 → T113 → T091 → T092 → T093 | Trao đổi trạng thái và phản hồi tương tác |
| 06 | Hoàn thiện môi trường VR | T101 → T102 → T107 → T108 → T109 → T103 → T104 → T105 → T106 | Không gian 3D, assets, XR interaction, visualization |
| 07 | Mở rộng 7 thế giới | GAIA T025–T033; TERRA T034–T042; NOVA T043–T050; ATMOS T051–T058; INFERNO T059–T066; OMEGA T067–T074; ENERGIA T075–T082 | Các thế giới có mô hình và dữ liệu |
| 08 | Tích hợp liên thế giới | T118 → T119 → T120 → T121 → T122 → T123 → T124 → T125 → T126 → T127 → T128 | Quan hệ nhân quả, lan truyền tác động và kịch bản liên thế giới |
| 09 | Kiểm thử và bàn giao | T114 → T115 → T116 → T117 | Nghiệm thu và hồ sơ bàn giao |

## Ghi chú phụ thuộc
- T008 (Scientific Review Process) nên được thiết lập sớm và duy trì xuyên suốt; việc thẩm định khoa học cần người có chuyên môn phù hợp.
- T099 được đưa lên sớm trong luồng GIS vì lỗi CRS/chất lượng dữ liệu có thể lan truyền sang các bước sau.
- AQUA là prototype để kiểm chứng pipeline trước khi nhân rộng.
- T022/T023 chỉ cần triển khai theo phạm vi mô hình đã chốt.
- Giai đoạn 6 có thể phát triển song song với tích hợp backend sau khi thống nhất schema và interface.
- Giai đoạn 8 chỉ nên chốt khi các thế giới đã có trạng thái/dữ liệu đủ ổn định.
