# T005 — Hồ sơ bằng chứng kiểm thử CI

**Ngày:** 2026-12-08  
**Repository:** engmeo/SIMPLE-VR-Contest-embeDauTay  
**Branch:** docs/t005-operational-rebuild

## 1. Kiểm tra cấu trúc và liên kết

**Commit:** 8fbbbc9e2b4224eb49b73eb9909fe1b6d5368e4d  
**Workflow:** [48035357898](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48035357898)  
**Job:** validate-structure (147370604827)

**Kết quả: PASS**

GitHub Actions đã khởi tạo workspace sạch, fetch branch, checkout commit và chạy:

```bash
python3 02_TAI_LIEU_NHIEM_VU/T005/scripts/validate_t005_structure.py
```

Kết quả validator:

```text
T005 STRUCTURE VALIDATION: PASS
- 10 required files
- 10 reusable templates
- 8 world placement paths across GAMA, Unity and GIS
- Integration architecture canonical paths
- Convention index
- 37 internal Markdown links across 16 Markdown files
- Draw.io XML parse
- Scoped ignore and text/binary attributes
- Task-template copy smoke test
- 8 world IDs checked
```

Đây là fresh checkout do GitHub Actions thực hiện, không phải clone thủ công trên máy của thành viên.

## 2. Sinh bộ bàn giao DOCX/PDF

**Commit được build:** 8fbbbc9e2b4224eb49b73eb9909fe1b6d5368e4d  
**Workflow:** [48035358021](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48035358021)  
**Artifact:** T005-handover-package  
**Artifact ID:** 16156630858  
**Kích thước:** 166,237 bytes  
**Hạn lưu artifact:** 2027-01-07

**Kết quả: PASS**

- Pandoc ghép năm tài liệu nguồn thành bộ bàn giao Markdown.
- DOCX generation thành công.
- XeLaTeX PDF generation thành công.
- Bước verify xác nhận Markdown, DOCX và PDF đều tồn tại, không rỗng.
- Artifact upload thành công để reviewer tải và kiểm tra.

Trên Pull Request, file xuất được đính kèm dưới dạng workflow artifact. Sau khi merge vào main, workflow sẽ commit bộ Markdown/DOCX/PDF vào thư mục deliverables.

## 3. Giới hạn nghiệm thu

- Chưa có thành viên thứ hai thực hiện bài thử tiếp nhận độc lập.
- Chưa mở/chạy project GAMA hoặc Unity thật trong phạm vi T005.
- Chưa có dataset RAW thật để kiểm tra checksum bất biến.
- Chưa phê duyệt Git LFS hoặc external binary storage.
- Chưa chạy secret scanning chuyên dụng; không tuyên bố đã quét secret.

Các mục trên được giữ trạng thái awaiting review, blocked, not applicable hoặc deferred; không tạo bằng chứng giả.


## 4. Re-validation after final acceptance-record update

**Commit:** d48198fdfbc8d2443a07b2ee1a8dac20ed3c061d  
**Workflow:** [48035835687](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48035835687)  
**Result:** PASS

The final checklist/evidence updates were checked again from a fresh runner checkout. The validator confirmed 10 required files, 10 templates, 8 world placement paths, canonical GAMA–Unity paths, 37 internal Markdown links across 16 Markdown files, valid Draw.io XML, scoped ignore/attributes and the task-template copy smoke test.

The successful package-generation evidence remains [workflow 48035358021](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48035358021), which generated and verified the Markdown, DOCX and PDF outputs and uploaded the T005-handover-package artifact.


## 5. DOCX/PDF build on final acceptance revision

**Commit:** d48198fdfbc8d2443a07b2ee1a8dac20ed3c061d  
**Workflow:** [48035836044](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48035836044)  
**Job:** build (147372359164)  
**Result:** PASS

Pandoc source assembly, DOCX generation, XeLaTeX PDF generation, output file verification and artifact upload all completed successfully.

- Artifact: T005-handover-package
- Artifact ID: 16156486566
- Size: 166,066 bytes
- Expires: 2027-01-07


## 6. Final validation after Asset Bible integration

**Commit validated:** f77747115bc85b8908b029301bc7db59f83b4ac1  
**Workflow:** [48038540835](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48038540835)  
**Result:** PASS

Validator output:

```text
T005 STRUCTURE VALIDATION: PASS
- 11 required files
- 10 reusable templates
- 8 world placement paths across GAMA, Unity and GIS
- Integration architecture canonical paths
- Convention index
- 40 internal Markdown links across 16 Markdown files
- Draw.io XML parse
- Scoped ignore and text/binary attributes
- Asset Bible registry, Asset ID and production path mapping
- Task-template copy smoke test
- 8 world IDs checked
```

The Asset Bible registry check verifies the project-level inventory README, stable Asset ID convention, Canon vs proposed scope, production source/export/animation paths and XLSX binary policy.

The workbook content was inspected from the task-provided XLSX. The XLSX binary itself is not yet committed to this repository revision; its canonical destination is defined in the registry README.
