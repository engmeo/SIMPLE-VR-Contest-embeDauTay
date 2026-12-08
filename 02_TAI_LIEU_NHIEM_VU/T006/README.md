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

1. Tóm tắt điều hành
2. Xác định vấn đề
3. Ranh giới hệ thống
4. Cơ chế nhân quả
5. Các biến trạng thái
6. Danh mục dữ liệu
7. Mô tả mô hình
8. Phương án can thiệp
9. Ai được lợi, ai chịu tác động?
10. Liên kết giữa các thế giới
11. Kiểm tra và đối chiếu
12. Giới hạn và câu hỏi mở
13. Tài liệu tham khảo và lịch sử thay đổi

## 5. Phạm vi tám thế giới

Template này dùng chung cho AQUA, GAIA, TERRA, NOVA, ATMOS, INFERNO, OMEGA và ENERGIA.

T006 tạo biểu mẫu chung và một hồ sơ ví dụ. T006 **không** đồng nghĩa cả tám hồ sơ thế giới đã được nghiên cứu hoàn chỉnh. Mỗi thế giới vẫn cần hồ sơ riêng, dữ liệu và rà soát theo nhiệm vụ tương ứng.

## 6. Nhiệm vụ liên quan và điểm phụ thuộc

| Mã nhiệm vụ | Liên quan như thế nào |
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

Nếu nhiệm vụ phụ thuộc chưa hoàn tất, hãy ghi rõ nội dung đang chờ quyết định; không tự coi một quy ước chưa duyệt là tiêu chuẩn chính thức.

## 7. Quy tắc bằng chứng và trạng thái

Dùng thống nhất các nhãn T007: OBSERVED (đã quan sát), MODEL_OUTPUT (đầu ra mô hình), DERIVED (tính/suy ra từ dữ liệu khác), ASSUMPTION (giả định), ILLUSTRATIVE (chỉ để minh họa).

Phê duyệt hồ sơ và triển khai mô hình là hai việc khác nhau. Hồ sơ có thể được duyệt dù mô hình chưa được lập trình; mô hình có thể chạy được nhưng chưa được đối chiếu với thực tế.

## 8. Nghiệm thu và bàn giao

See [T006 Acceptance Checklist](T006_Acceptance_Checklist.md). Gói tài liệu đã qua rà soát nội bộ về cấu trúc, độ rõ ràng, tính nhất quán và giới hạn tuyên bố. Đây không phải chứng nhận khoa học độc lập; dữ liệu tại địa điểm, mô hình chạy được và kiểm định thực tế vẫn thuộc các nhiệm vụ tiếp theo.

Each world owner should copy the canonical template, fill all 13 sections, register variables/data/links with T007/T009/T010, align model scope with T003 and obtain scientific review before marking APPROVED.
