# T044 — Urban Drainage Network

## 1. Thông tin và yêu cầu gốc
| Nhóm | NOVA – Thế giới đô thị |
| Owner | Chưa ghi |
| Trạng thái | Chưa hoàn thành |
| Đầu ra | Urban Drainage Network Model |

**Mô tả gốc:** Lập sơ đồ lưu vực thoát nước, cống, kênh, hồ điều hòa, cửa xả và điểm ngập. Xác định node, link, catchment và hướng thoát nước. Có thể dùng EPA SWMM nếu phù hợp.

**Nghiệm thu gốc:** Topology hợp lý; có node, link, catchment và nguồn dữ liệu/giả định. Mạng thoát nước có thể kiểm tra được, không chỉ là đường ống minh họa.

## 2. Khái niệm
Urban drainage network (mạng thoát nước đô thị) là hệ thống thu gom và dẫn nước mưa qua cống, kênh, hố ga, hồ điều hòa và cửa xả. Node là điểm nối/điểm điều khiển; link là đoạn dẫn; catchment là vùng góp nước vào một node hoặc tuyến. Topology là tính đúng đắn của kết nối và hướng dòng.

## 3. Thành phần dữ liệu
Node: manhole, junction, storage, outfall; link: conduit/channel; catchment: diện tích góp nước, imperviousness, slope; control: pump/gate nếu có; flood point: điểm ngập đã ghi nhận. Mỗi phần tử có ID, tọa độ/cao độ, kích thước/thuộc tính, nguồn và độ tin cậy.

## 4. Quy trình
1. Chọn vùng đô thị và boundary T043.
2. Thu thập bản đồ cống/kênh, cao độ, hồ điều hòa và cửa xả.
3. Nếu thiếu dữ liệu, chỉ xây mạng giản lược và đánh dấu assumption; không vẽ tuyến minh họa thành mạng thực.
4. Chuẩn hóa node/link IDs và CRS.
5. Xác định hướng dòng, cao độ đáy, kích thước và kết nối.
6. Phân catchment theo địa hình và hệ thống thu nước.
7. Kiểm tra node/link không nối, flow direction ngược, outfall không có nơi nhận và thông số thiếu.
8. Nếu dùng EPA SWMM, ghi version, rainfall input, subcatchment, node, conduit, storage và control configuration.
9. Chạy test mạng và đối chiếu với dữ liệu ngập/thoát nước nếu có.

## 5. Tiêu chí nghiệm thu
- [ ] Có node, link, catchment và outfall.
- [ ] Topology và hướng dòng kiểm tra được.
- [ ] Có nguồn/giả định cho hình học và thông số.
- [ ] Có CRS, ID duy nhất và metadata.
- [ ] Không gọi mạng sơ đồ minh họa là mạng cống thực.
- [ ] Có test lỗi kết nối và cấu hình.

## 6. Phụ thuộc
T043 cung cấp hình thái/mặt phủ; T045 mô tả cơ chế ngập; T046 cung cấp mưa; T050 đánh giá giải pháp.
