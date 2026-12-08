# T006 — World Scientific Dossier

**Package version:** 1.0.0  
**Status:** Document package complete; internal documentation QA PASS (2026-12-08).

## 1. Task baseline

| Field | Value |
|---|---|
| Group | Project-wide Foundation |
| Owner | Not specified in source task record |
| Source status | Not completed |
| Required output | World Scientific Dossier Template |

**Original requirement:** Create a consistent scientific dossier template for all eight worlds. Each dossier describes environmental problem, system boundary, causal mechanism, state variables, data, model, interventions, affected stakeholders and limitations.

**Original acceptance:** Describe a world through cause → process → state → impact → solution, with a dedicated section for cross-world links.

## 2. Deliverable package

1. [World Scientific Dossier Template](T006_World_Scientific_Dossier_Template.md) — canonical 13-section template, Vietnamese-first labels and fill-in explanations.
2. [Quick-start glossary](T006_Glossary_Quickstart.md) — plain-language explanations of recurring technical terms and how to use the dossier.
3. [Filling Guideline](T006_Filling_Guideline.md) — method for questions, boundaries, mechanisms, variables, evidence, models and review.
4. [AQUA Example Dossier](T006_Example_World_Dossier.md) — worked conceptual example, explicitly not approved and not based on project-site data.
5. [Acceptance Checklist](T006_Acceptance_Checklist.md) — requirement traceability and self-review.
6. [Handover Report](T006_Handover_Report.md) — scope, exclusions and handover procedure.

## 3. Cách đọc nhanh

- Người mới: đọc bảng thuật ngữ, sau đó xem ví dụ AQUA.
- Người viết hồ sơ: sao chép template và làm lần lượt từ câu hỏi nghiên cứu đến giới hạn.
- Người rà soát: dùng checklist; không đánh dấu PASS khi chưa có bằng chứng.
- Tiếng Việt được ưu tiên để dễ hiểu; thuật ngữ tiếng Anh giữ trong ngoặc để tra cứu paper và trao đổi kỹ thuật.

## 4. Cấu trúc hồ sơ gồm 13 phần

1. Executive Summary
2. Problem Definition
3. System Boundary
4. Causal Mechanism
5. State Variables
6. Data Inventory
7. Model Specification
8. Intervention Catalogue
9. Impact Distribution
10. Cross-world Links
11. Validation & Review
12. Limitations & Open Questions
13. References & Change Log

## 5. Phạm vi tám thế giới

The template is designed for AQUA, GAIA, TERRA, NOVA, ATMOS, INFERNO, OMEGA and ENERGIA.

T006 creates the common format and one example. It does **not** create eight completed dossiers. Each world dossier must be authored and reviewed under its own scope/data/model tasks.

## 6. Nhiệm vụ liên quan và điểm phụ thuộc

| Task | Relationship |
|---|---|
| T001 | Competition requirements and constraints |
| T002 | Learning objectives and player-facing learning outcomes |
| T003 | Research vs prototype scope; model fidelity |
| T004 | System architecture and component ownership |
| T005 | Repository and file conventions |
| T007 | Data provenance and assumption register |
| T008 | Scientific review process |
| T009 | Canonical variable dictionary |
| T010 | Cross-world data/causal interface |

If a dependency is not finalized, record a pending decision; do not invent an approved schema or content.

## 7. Quy tắc bằng chứng và trạng thái

Use T007 labels consistently: OBSERVED, MODEL_OUTPUT, DERIVED, ASSUMPTION, ILLUSTRATIVE.

Document approval and implementation are separate. A dossier may be APPROVED while its model is NOT_IMPLEMENTED; a model may be RUNNABLE without being scientifically VALIDATED.

## 8. Nghiệm thu và bàn giao

See [T006 Acceptance Checklist](T006_Acceptance_Checklist.md). Gói tài liệu đã qua rà soát nội bộ về cấu trúc, độ rõ ràng, tính nhất quán và giới hạn tuyên bố. Đây không phải chứng nhận khoa học độc lập; dữ liệu tại địa điểm, mô hình chạy được và kiểm định thực tế vẫn thuộc các nhiệm vụ tiếp theo.

Each world owner should copy the canonical template, fill all 13 sections, register variables/data/links with T007/T009/T010, align model scope with T003 and obtain scientific review before marking APPROVED.
