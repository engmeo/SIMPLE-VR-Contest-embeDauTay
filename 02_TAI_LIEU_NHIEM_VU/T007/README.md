# T007 — Nguồn gốc dữ liệu và sổ đăng ký giả định

**Tên tiếng Anh:** Data Provenance & Assumption Register  
**Phiên bản bộ tài liệu:** 1.6.0  
**Phạm vi:** Nền tảng dữ liệu dùng chung cho tám world  
**Trạng thái:** Rules, templates, candidate catalog, pre-integration lab and target data architecture documented; source adapters and approvals pending.

## 1. T007 giải quyết vấn đề gì?
Khi một con số xuất hiện trong hồ sơ khoa học, GIS, GAMA hoặc Unity, người đọc phải biết nó đến từ đâu, ai tạo, đại diện cho khu vực/thời gian nào, dùng đơn vị gì, đã qua xử lý gì, có quyền sử dụng không và uncertainty được đánh giá ra sao. Nếu không truy xuất được, không trình bày nó như quan trắc đã xác minh.

## 2. Deliverables
1. Data Provenance Policy, Quickstart, Metadata Schema.
2. Data Register and Assumption Register templates.
3. Acceptance Checklist, Handover Report and validators/tests.
4. Standards & References Mapping.
5. [Dataset Catalog](DATASET_CATALOG/README.md): candidate source guides for eight worlds; not an approved inventory.
6. [Dataset Lab](DATASET_LAB/README.md): hash, basic QA, license evidence completeness and interchange preflight; not a scientific engine.
7. [Data Access & Integration Architecture](DATA_ARCHITECTURE/README.md): on-demand source access, canonical model, spatial-temporal harmonization, QA gates, storage and system boundaries.
8. [Cross-world Data Contracts](DATA_ARCHITECTURE/CROSS_WORLD_CONTRACTS.md): proposed producer/consumer interfaces.
9. [Implementation Backlog](DATA_ARCHITECTURE/IMPLEMENTATION_BACKLOG.md): engineering sequence and definition of done.

## 3. Evidence labels
OBSERVED = measurement/observation; MODEL_OUTPUT = model result; DERIVED = transformed/calculated from sources; ASSUMPTION = unverified assumption; ILLUSTRATIVE = synthetic/demo value. Importing a file into GAMA does not make it OBSERVED.

## 4. Architecture principle
Do not commit large raw datasets into GitHub. Query only the needed source subset by world, AOI, time, variable and intended use when the provider supports it. If the source is file-only, retrieve the required product/tile into controlled storage, preserve the original, hash it and register provenance. Not every portal has an API; endpoint/access mode must be verified per product release.

## 5. Current completion boundary
Completed: documentation rules, metadata schema, candidate source explanations, pre-integration utility, target architecture and proposed cross-world contracts.

Not completed: exact AOIs/time windows, product-level source selection, legal review, source adapters, runtime ingestion/cache, canonical T009 IDs, approved T010 schema, scientific approval and validation. Candidate catalog entries are not downloaded or approved datasets.

## 6. Standards mapping
Internal mapping references W3C PROV, Dublin Core, FAIR, DataCite, ISO 19115-1, ISO 19157-1 and JCGM GUM. This is a design mapping, not a claim of full standards certification.

## 7. Related tasks
T005 file conventions; T006 world dossiers; T008 scientific review; T009 canonical variables; T010 cross-world contracts; T083–T088 and T094–T100 model/GIS pipelines; T110–T113 integration.
