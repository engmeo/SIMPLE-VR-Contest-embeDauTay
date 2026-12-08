# T006 — Acceptance Checklist & Self-Review

| Field | Value |
|---|---|
| Task | T006 — World Scientific Dossier |
| Package version | 1.0.0 |
| Review | Author self-review; external scientific approval is separate |
| Disposition | Document package self-review PASS |

## 1. Deliverable checklist
- [x] Reusable 13-section dossier template.
- [x] Field-level filling instructions and evidence requirements.
- [x] AQUA example explicitly marked illustrative / not approved.
- [x] Cross-world link table with T010 dependency.
- [x] Evidence labels aligned with T007.
- [x] Variable metadata aligned conceptually with T009.
- [x] Research/data-ready/simulated/integrated states separated per T003.
- [x] Handover report and task README.
- [ ] Independent domain-expert approval — not available in this self-review.
- [ ] Site-specific data, executable model, calibration and validation — outside T006 document-package scope.

## 2. Requirement traceability

| Requirement | Evidence | Result |
|---|---|---|
| Uniform structure | Template sections 01–13 | PASS |
| Problem and boundary | Sections 02–03 | PASS |
| Causal mechanism | Section 04 and AQUA chain | PASS |
| State variables | Section 05 with IDs, units, spatial/time support | PASS |
| Data and provenance | Section 06; T007 evidence labels | PASS |
| Model specification | Section 07; verification/validation distinction | PASS |
| Interventions | Section 08 | PASS |
| Impact distribution | Section 09 | PASS |
| Cross-world links | Section 10; T010 dependency | PASS |
| Limitations/open questions | Section 12 | PASS |
| References/change log | Section 13 | PASS |
| Worked example | AQUA example, no local-data claim | PASS |
| No false implementation claim | Status/evidence boundaries explicit | PASS |

## 3. Quality review
- Scientific semantics distinguish concentration/load/stock/rate, mechanism/correlation, verification/validation.
- No project observations, coordinates, calibrated values or model outputs invented.
- T006 does not claim eight world dossiers, datasets, GAMA models or Unity integration are complete.
- GAMA/GIS/Unity responsibilities respect architecture baseline; implementation is not asserted.
- Stable IDs, evidence labels, status vocabulary and versioning are documented.

## 4. Known limitations
1. No independent scientist/domain reviewer signed off.
2. AQUA is a literature-supported conceptual example, not a selected site case.
3. Exact canonical T009 dictionary and T010 schema must be linked when those deliverables are finalized.
4. Package does not create datasets, model code, GIS layers or Unity assets.
5. World-specific dossiers remain downstream work.

## 5. Final disposition
**Self-review:** PASS for T006 document-package requirements.

**Permitted status:** DOCUMENT PACKAGE COMPLETE / READY FOR REVIEW.

**Not permitted:** claiming all eight worlds are researched; claiming AQUA is site-validated; claiming simulation or integration is implemented.

Closure evidence: commit SHA, PR URL, automated link/structure check and final main-branch verification.
