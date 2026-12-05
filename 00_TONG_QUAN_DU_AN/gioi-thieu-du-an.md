# Giới thiệu dự án — THE INFINITE EARTH: THE NEXUS

## 1. Tổng quan

**THE INFINITE EARTH: THE NEXUS** là dự án trải nghiệm học tập tương tác trong môi trường thực tế ảo (Virtual Reality — VR), được phát triển trong khuôn khổ cuộc thi SIMPLE. Dự án hướng tới việc mô phỏng các hệ thống môi trường có liên hệ với nhau, cho phép người tham gia khám phá, quan sát biến đổi, thử nghiệm biện pháp can thiệp và hiểu hệ quả của các quyết định đối với tính bền vững.

Tài liệu trong repository này là **Engineering & Project Documentation Hub**: nơi tập trung kiến trúc, lộ trình, báo cáo nhiệm vụ, quyết định kỹ thuật, dữ liệu bàn giao và tiêu chí nghiệm thu.

## 2. Tầm nhìn

Thay vì trình bày các vấn đề môi trường như những chủ đề tách biệt, dự án tổ chức chúng thành một hệ thống liên kết. Một thay đổi ở một thế giới có thể tạo ra tác động trực tiếp hoặc gián tiếp lên các thế giới khác. Người học có thể quan sát các quan hệ nhân quả, so sánh kịch bản và hiểu các đánh đổi giữa những mục tiêu phát triển bền vững.

## 3. Các thế giới mô phỏng

| Thế giới | Phạm vi chủ đề |
|---|---|
| **AQUA** | Nước, chất lượng nước và hệ sinh thái thủy sinh |
| **GAIA** | Hệ sinh thái, sinh cảnh và đa dạng sinh học |
| **TERRA** | Đất, địa hình và tài nguyên trên mặt đất |
| **NOVA** | Đô thị, hạ tầng và hoạt động của con người |
| **ATMOS** | Khí quyển, chất lượng không khí và phát thải |
| **INFERNO** | Nhiệt, cháy và các điều kiện khí hậu cực đoan |
| **OMEGA** | Vật liệu, chất thải và chu trình tài nguyên |
| **ENERGIA** | Năng lượng, tiêu thụ và phát thải liên quan |

**ORION** là định hướng trợ lý/AI Guide hỗ trợ người tham gia. Các chức năng và mức độ tích hợp thực tế cần được xác nhận bằng sản phẩm triển khai và kiểm thử; tài liệu không mặc định rằng mọi chức năng đã hoàn thành.

## 4. Kiến trúc công nghệ mục tiêu

Kiến trúc mục tiêu được chia thành các lớp chức năng:

1. **Dữ liệu khoa học và GIS:** dữ liệu không gian, dữ liệu môi trường, nguồn tham chiếu và thông tin về hệ tọa độ.
2. **Mô phỏng tác nhân — GAMA/GAML:** biểu diễn tác nhân, môi trường, quy tắc hành vi, tiến trình thời gian và tương tác.
3. **Lớp trao đổi dữ liệu/tích hợp:** chuyển trạng thái mô phỏng và sự kiện giữa các thành phần. Giao thức cụ thể (ví dụ JSON, API hoặc WebSocket) chỉ được chốt sau khi kiểm tra khả năng tương thích và thử nghiệm.
4. **Ứng dụng tương tác — Unity và SIMPLE Plugin:** hiển thị thế giới 3D, logic trò chơi và kết nối trải nghiệm.
5. **Thiết bị XR/VR:** tương tác nhập vai và phản hồi từ người tham gia.
6. **ORION — AI Guide:** lớp hướng dẫn thông minh theo phạm vi được xác định và kiểm chứng.

Đây là **kiến trúc mục tiêu để tổ chức công việc**, không phải tuyên bố rằng mọi kết nối đã được triển khai hoàn chỉnh.

## 5. Lộ trình phát triển

| Giai đoạn | Trọng tâm | Kết quả cần đạt |
|---|---|---|
| 01 | Khóa thiết kế dự án | Kiến trúc, cấu trúc dữ liệu, quy tắc kết nối và phạm vi prototype |
| 02 | Làm chủ GAMA/GAML | Mô hình mô phỏng chạy được với tác nhân, không gian, hành vi và thời gian |
| 03 | Làm chủ dữ liệu không gian | Dữ liệu GIS có CRS, raster/vector và có thể nạp vào mô phỏng |
| 04 | Xây dựng thế giới mẫu AQUA | Một thế giới mẫu có dữ liệu, cơ chế, mô hình và kịch bản can thiệp |
| 05 | Kết nối GAMA với Unity/SIMPLE | Dữ liệu mô phỏng đi tới Unity và tương tác có thể phản hồi về mô phỏng |
| 06 | Hoàn thiện môi trường VR | Không gian 3D, tài nguyên, tương tác XR và trực quan hóa mô phỏng |
| 07 | Mở rộng các thế giới | Phát triển GAIA, TERRA, NOVA, ATMOS, INFERNO, OMEGA và ENERGIA |
| 08 | Tích hợp liên thế giới | Quan hệ nhân quả, lan truyền tác động, đánh đổi và kịch bản liên thế giới |
| 09 | Kiểm thử và bàn giao | Nghiệm thu khoa học, chức năng, trải nghiệm học tập và tài liệu kỹ thuật |

Chi tiết mã nhiệm vụ và thứ tự phụ thuộc được quản lý trong `01_CAC_GIAI_DOAN/` và `05_QUAN_LY_DU_AN/danh-muc-nhiem-vu.md`.

## 6. Nguyên tắc quản lý tài liệu

Mỗi tài liệu cần thể hiện rõ:
- **Mục đích:** tài liệu giải quyết vấn đề gì.
- **Phạm vi:** nội dung nào nằm trong/ngoài phạm vi.
- **Đầu vào và phụ thuộc:** dữ liệu, nhiệm vụ hoặc hệ thống cần có.
- **Quyết định kỹ thuật:** lựa chọn đã chốt và lý do.
- **Bằng chứng:** ảnh chụp, log, file mô hình, kết quả kiểm thử hoặc nguồn tham khảo.
- **Trạng thái:** đề xuất, đang thực hiện, đã kiểm chứng hoặc bị thay thế.
- **Tiêu chí hoàn thành:** điều kiện có thể kiểm tra được.

### Quy ước trạng thái

- **PROPOSED:** đề xuất, chưa được xác nhận.
- **IN_PROGRESS:** đang thực hiện.
- **IMPLEMENTED:** đã có triển khai, chưa đồng nghĩa đã nghiệm thu.
- **VERIFIED:** đã kiểm tra bằng bằng chứng có thể truy xuất.
- **BLOCKED:** đang bị chặn bởi phụ thuộc hoặc vấn đề chưa giải quyết.
- **DEPRECATED:** không còn áp dụng; cần chỉ rõ tài liệu thay thế.

## 7. Cấu trúc repository

- `00_TONG_QUAN_DU_AN/`: giới thiệu, mục tiêu, lộ trình và bản đồ hệ thống.
- `01_CAC_GIAI_DOAN/`: tài liệu theo 9 giai đoạn phát triển.
- `02_TAI_LIEU_NHIEM_VU/`: báo cáo và đầu ra theo mã nhiệm vụ.
- `03_KIEN_TRUC_TOAN_CUC/`: kiến trúc hệ thống, dữ liệu và tích hợp.
- `04_TAI_NGUYEN_CHUNG/`: biểu mẫu, schema, tiêu chuẩn và tài nguyên dùng chung.
- `05_QUAN_LY_DU_AN/`: danh mục nhiệm vụ, tiến độ, phiên bản và bàn giao.
- `06_TAI_LIEU_THAM_KHAO/`: tài liệu khoa học, kỹ thuật và công nghệ.

## 8. Phạm vi và tính xác thực

Repository là hồ sơ kỹ thuật sống (living documentation). Nội dung được cập nhật theo bằng chứng thực tế. Không coi một ý tưởng, sơ đồ mục tiêu hoặc kế hoạch là tính năng đã hoàn thành nếu chưa có triển khai và kết quả kiểm chứng tương ứng.

---

**Project:** THE INFINITE EARTH: THE NEXUS  
**Contest:** SIMPLE VR  
**Repository:** [SIMPLE-VR-Contest-embeDauTay](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay)
