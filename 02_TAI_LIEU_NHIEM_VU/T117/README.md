# T117 — Technical Documentation

## 1. Thông tin và yêu cầu gốc
| Nhóm | QA, Learning Design & Documentation |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Technical Handover Pack |

**Mô tả gốc:** Viết README cài đặt, kiến trúc, cấu hình, data dictionary, model assumptions và known limitations. Ghi quy trình chạy prototype và cách tái lập kết quả.

**Nghiệm thu gốc:** Người khác có thể clone và chạy theo hướng dẫn. Các phiên bản, dependencies, nguồn dữ liệu và giới hạn đều được ghi.

## 2. Mục tiêu
Technical handover pack (bộ tài liệu bàn giao kỹ thuật) giúp một thành viên mới có thể lấy source, cài môi trường, nạp dữ liệu, chạy prototype, kiểm tra kết quả và biết nơi tìm lỗi mà không phụ thuộc vào người viết ban đầu.

## 3. Cấu trúc tài liệu
- Project overview, scope và system architecture.
- Prerequisites: OS, Unity, GAMA, SIMPLE plugin, XR runtime, SDK.
- Clone/setup instructions và package/dependency versions.
- Configuration/secrets policy; không ghi credential vào repo.
- Run workflow: startup, experiment, scene, connection, mission.
- Data dictionary, schema, source/provenance và assumptions.
- Model descriptions, parameter settings và limitations.
- Test instructions, known issues, bug reports và recovery.
- Build/release process, output location và version mapping.
- Contacts/owners và next steps.

## 4. Quy trình viết và kiểm tra
1. Thu thập tài liệu từ T004/T005/T009/T010 và module docs.
2. Ghi chính xác version/dependency; không dùng “latest”.
3. Viết lệnh và bước thao tác có thể copy/chạy.
4. Ghi đường dẫn file/scene/model đúng repository.
5. Ghi expected output và cách nhận biết thành công.
6. Ghi lỗi thường gặp và cách khắc phục đã xác minh.
7. Đánh dấu phần chưa triển khai/chưa kiểm chứng.
8. Nhờ người khác clone sạch và làm theo hướng dẫn.
9. Cập nhật khi version/config thay đổi.

## 5. Tiêu chí nghiệm thu
- [ ] Người khác clone repository và setup được.
- [ ] Có versions/dependencies đầy đủ.
- [ ] Có hướng dẫn chạy prototype từ đầu đến cuối.
- [ ] Có data dictionary, assumptions và provenance.
- [ ] Có known limitations và troubleshooting.
- [ ] Có quy trình tái lập kết quả.
- [ ] Đã thử nghiệm bằng một người không phải tác giả.

## 6. Phụ thuộc
T004/T005/T009/T010; T089–T113; T114/T115. Bàn giao cả README, configuration examples, test evidence và danh sách nội dung chưa xác minh.
