# T006 — Handover Report

## 1. Document control

| Thông tin | Giá trị |
|---|---|
| Task ID | T006 |
| Task name | World Scientific Dossier |
| Package version | 1.0.0 |
| Prepared | 2026-12-08 |
| Requirement source | T006 task README |
| Status | Document package prepared; internal documentation QA PASS |
| Branch | docs/t006-readability-self-review |

## 2. Mục đích

T006 establishes a consistent scientific dossier structure for AQUA, GAIA, TERRA, NOVA, ATMOS, INFERNO, OMEGA and ENERGIA. It connects problem definition, causal mechanisms, variables, data, models, interventions, impact distribution, cross-world dependencies and validation.

T006 delivers the reusable template and operating guidance. It does not claim that eight world-specific dossiers, datasets, simulations or integrated world experiences are complete.

## 3. Các tệp đã bàn giao

| File | Purpose | Intended user |
|---|---|---|
| T006_World_Scientific_Dossier_Template.md | Vietnamese-first 13-section template | Each world owner |
| T006_Filling_Guideline.md | Scientific/data/model authoring instructions | Researchers and reviewers |
| T006_Example_World_Dossier.md | AQUA worked conceptual example | All contributors |
| T006_Acceptance_Checklist.md | Requirement traceability and self-review | Reviewer / project lead |
| T006_Handover_Report.md | Scope, exclusions and handover | Project team |
| T006_Glossary_Quickstart.md | Beginner glossary and reading path | New contributors / all contributors |
| README.md | Task entry point and dependency map | All contributors |

## 4. Quy ước khoa học và kỹ thuật

- T003: research/specification, data-ready, simulated and integrated prototype remain distinct.
- T007: OBSERVED, MODEL_OUTPUT, DERIVED, ASSUMPTION and ILLUSTRATIVE.
- T009: stable variable ID, semantics, unit, spatial/temporal support and constraints.
- T010: producer/consumer, variable semantics, units, spatial/temporal mapping and update behavior.
- T004/T005: separation of GAMA simulation state, GIS/data pipeline and Unity presentation.

## 5. Phạm vi và giới hạn của ví dụ AQUA

The example illustrates nutrient enrichment, eutrophication and dissolved-oxygen stress using institutional references. It contains no project-site measurements, coordinates, calibrated parameters, validated predictions or actual GAMA output. Its status is NOT APPROVED / ILLUSTRATIVE EXAMPLE.

## 6. Những nội dung không thuộc T006

- Writing/approving all eight world-specific dossiers.
- Selecting final geographic sites or authoritative datasets.
- Acquiring, cleaning or licensing project data.
- Implementing GAMA models, Unity scenes, GIS pipelines or Gateway adapters.
- Calibration, scientific validation or external expert approval.
- Finalizing cross-world schemas owned by T009/T010.

These activities must be tracked in their respective tasks and cannot be inferred from completion of this document package.

## 7. Hướng dẫn bàn giao

1. Copy the canonical template for each world; do not edit the master.
2. Assign a world owner and scientific reviewer.
3. Resolve research question and boundary before selecting variables.
4. Register variables/data/assumptions with T009/T007.
5. Register inter-world transfers with T010 before runtime implementation.
6. Align model fidelity with T003.
7. Store evidence, review comments and version history alongside each world dossier.
8. Mark APPROVED only after named reviewers sign off.

## 8. Trạng thái nghiệm thu

Internal documentation QA passes the T006 document-package requirements, including readability improvements. Scientific-domain sign-off and site-specific validation are not part of this document-package closure. See T006_Acceptance_Checklist.md.

## 9. Rà soát chất lượng nội bộ

On 2026-12-08, the assistant reviewed the T006 deliverables against the task requirements. Scope: completeness, Vietnamese-first readability, terminology consistency, cross-document alignment, evidence labels, scope boundaries and unsupported-claim control. Result: **PASS for the document package**. This is not independent scientific certification or validation against a real project site.

## 10. Tài liệu tham khảo

See the AQUA example dossier for institutional references supporting nutrient enrichment, eutrophication, algal blooms and dissolved-oxygen mechanisms. They support the conceptual example, not project-specific findings.
