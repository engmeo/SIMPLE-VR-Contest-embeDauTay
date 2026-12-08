# T005 — CI validation evidence

**Date:** 2026-12-08  
**Repository:** engmeo/SIMPLE-VR-Contest-embeDauTay  
**Branch:** docs/t005-operational-rebuild

## Structure and cross-document validation

**Commit:** 45af38b247fc6248f1f0218d9cacb84c933bbefb  
**Workflow run:** [48034578060](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48034578060)  
**Job:** validate-structure (147367951419)

**Result: PASS**

The GitHub Actions runner initialized a clean workspace, fetched the branch, checked it out, and ran:

```bash
python3 02_TAI_LIEU_NHIEM_VU/T005/scripts/validate_t005_structure.py
```

Output:

```text
T005 STRUCTURE VALIDATION: PASS
- 10 required files
- 9 reusable templates
- 8 world placement paths across GAMA, Unity and GIS
- Integration architecture canonical paths
- Convention index
- 36 internal Markdown links across 15 Markdown files
- Draw.io XML parse
- Scoped ignore and text/binary attributes
- Task-template copy smoke test
- 8 world IDs checked
```

This is a fresh GitHub Actions checkout and automated validation. It is not a manual clone performed by another team member.

## DOCX/PDF package generation

Earlier workflow run [48034257328](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48034257328) completed successfully:
- Pandoc assembled the combined Markdown source.
- DOCX generation passed.
- XeLaTeX PDF generation passed.
- Both generated files were checked as non-empty and uploaded as artifact `T005-handover-package`.

A second build is running against the canonical-path-aligned revision:
[workflow run 48034589333](https://github.com/engmeo/SIMPLE-VR-Contest-embeDauTay/actions/runs/48034589333).

## Scope limits

- No real Unity/GAMA project was opened or run as part of T005.
- No real RAW dataset was available for checksum immutability testing.
- No Git LFS quota or external binary store was approved.
- Human new-member usability review and independent reviewer approval remain outstanding.
