# OMEGA — Dòng vật liệu, chất thải và tuần hoàn tài nguyên

**Spec:** OMEGA-SCI-001 | **Status:** BASELINE_SPECIFIED / SCOPE_REVIEW_REQUIRED / NOT_CALIBRATED

## Scope gate
Repository mô tả OMEGA là “Materials, Waste and Resource Cycles”. Hồ sơ này chọn municipal solid waste + material-flow accounting làm baseline nghiên cứu đề xuất, chưa khẳng định đây là phạm vi chính thức đã được ban tổ chức/chuyên gia duyệt. Cần owner sign-off trước khi APPROVED.

## Câu hỏi
Vật liệu đi vào hệ thống từ khai thác/nhập khẩu/đầu vào thứ cấp thế nào, được sử dụng và chuyển thành chất thải ra sao, rồi thu gom, tái sử dụng, tái chế, xử lý hoặc thải bỏ thế nào? Điểm nghẽn nào làm mất tài nguyên hoặc tạo áp lực môi trường?

## Biên và cơ chế
Chọn boundary quốc gia/thành phố/facility, material categories, period và wet/dry basis. Consumption → material demand → product use/stock → waste generation → collection/sorting → recycling/composting/incineration/landfill → secondary material, energy, emissions/residues. Mass balance: input = outputs + losses/residuals + stock change. Collected-for-recycling không đồng nghĩa recycled output.

## Biến cốt lõi
Material input (t/year), domestic material consumption (t/year), waste generated/collected (t/period), composition (% mass, wet/dry basis), recycling input/output (t/period), residue (t/period), landfill input (t/period), energy recovered (kWh/MJ), species-specific emissions (kg/time).

## Mô hình
Material Flow Analysis (MFA) theo material categories/process nodes, ưu tiên mass-balance closure. Waste system model cho generation→collection→sorting→treatment capacity→residual disposal. LCA chỉ khi functional unit, boundary, allocation và inventory được định nghĩa. Agent behaviour chỉ khi có dữ liệu participation. Không dùng country aggregate để giả lập throughput của một nhà máy.

## Dataset mapping
World Bank What a Waste: national context/projections, estimates ≠ observations, không facility-level. OECD municipal waste: treatment series, definitions differ. UNEP IRP material flows: national macro accounts, không phải municipal waste stream. Vietnam NSO PX-Web: candidate context, inspect metadata and official status. Environmental reports: extract exact table/page/year/method; không tạo time series tổng hợp thiếu phương pháp. City/facility model cần local waste audit, composition, routes, capacity, yields, moisture, contamination, residue and operations.

## Can thiệp/KPI
Source reduction, reuse/repair, separate collection, sorting, recycling, composting/AD, landfill diversion, producer responsibility. KPI: generated/person, collection coverage, actual recycled output, contamination, residue, landfill input, mass-balance closure. Report informal workers and distributional effects.

## Cross-world
NOVA → OMEGA population/activity/waste; OMEGA → ENERGIA energy recovery/facility demand; ENERGIA → OMEGA energy/material inputs; OMEGA → TERRA/AQUA landfill/leachate/material extraction; OMEGA → ATMOS species-specific emissions.

## Uncertainty/review
Definitions, under-reporting, informal sector, sampling composition, wet/dry basis, stock changes, imports/exports, yields and projections. Keep macro material footprint and municipal waste as separate accounts unless explicit bridge exists. Close mass balance and review by MFA/LCA specialist.

## Sources
World Bank https://datacatalog.worldbank.org/search/dataset/0039597/what-a-waste-global-database  
OECD https://data-explorer.oecd.org/  
UNEP IRP https://www.resourcepanel.org/global-material-flows-database  
Materialflows https://www.materialflows.net/  
Vietnam NSO https://pxweb.nso.gov.vn/
