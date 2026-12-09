# Project Assurance, Standards & Licensing Register

**Document set:** ASSURANCE-001  
**Revision:** 1.0.0-draft  
**Assessment date:** 2026-12-09  
**Status:** Internal evidence-based assessment; not certification, legal opinion, or independent audit.

## 1. Purpose

This register consolidates the assurance evidence for the work packages already present in the repository: T004, T005, T006, T007 and T009. It does not mark a task complete merely because a PR was merged. A gate is assessed against its stated scope, evidence, independent review needs, runtime verification and legal rights.

## 2. Status vocabulary

- **DOCUMENTED** — a controlled document or design exists.
- **STRUCTURALLY_VERIFIED** — machine-readable structure, links, lint, tests or CI passed for the stated scope.
- **IMPLEMENTED** — executable code/configuration exists in the repository.
- **RUNTIME_VERIFIED** — tested in the actual target application/device/environment.
- **SCIENTIFICALLY_REVIEWED** — domain expert review with named reviewer, date, scope and evidence.
- **LEGAL_REVIEWED** — exact source/product/version and intended use reviewed against authoritative license/terms; evidence retained.
- **INDEPENDENTLY_AUDITED** — reviewer independent of the author/team has assessed the stated scope.
- **CERTIFIED** — a competent external certification body has issued a valid certificate for a defined scope.
- **PENDING / NOT TESTED / NOT APPLICABLE** — never convert these to PASS.

A merged PR proves that repository changes were merged. It does not by itself prove any of the statuses above.

## 3. Current gate assessment

| Gate | Evidence-backed state | What is actually achieved | Blocking gaps |
|---|---|---|---|
| T004 Architecture | DOCUMENTED; design baseline | Architecture v3 Markdown, DOCX, PDF and Draw.io are present; architecture describes component boundaries, data flows, risks and release gates | No full end-to-end runtime evidence; version matrix and deployed topology must be verified; architecture review not independent |
| T005 Repository convention | STRUCTURALLY_VERIFIED within scoped validator/CI; self-review | Naming, folder ownership, templates, paths, Draw.io and internal links; CI evidence is recorded | No independent onboarding test; no real RAW dataset immutability test; LFS not enabled; no specialist secret scan; GAMA/Unity runtime out of scope |
| T006 Scientific dossiers | DOCUMENTED; DOMAIN REVIEW REQUIRED | 13-section dossier template, guidance, AQUA illustrative example, eight proposed scientific specifications | INFERNO dossier conflicts with Concept Note; AQUA scope needs correction; OMEGA provisional; expert sign-off, selected data, calibration and validation absent |
| T007 Data provenance/catalog/lab | STRUCTURALLY_VERIFIED for documented tooling/tests; dataset/legal/science approval PENDING | Provenance schema/policy, source discovery, 29 candidates, Dataset Lab, synthetic demonstration, standards mapping and CI tests | Candidate ≠ acquired/approved dataset; no product-level legal clearance, real-data QA, domain sign-off, or deployed adapters |
| T009 World State Dictionary | STRUCTURALLY_VERIFIED only for CSV/JSON record checks; DRAFT | 23 proposed variables across eight worlds; unique IDs/names; JSON Schema Draft 2020-12 for dictionary records | Domain review, complete variable coverage, source binding, runtime state schema, T010 transfer contract and runtime tests are pending |

T008 is a separate scientific governance task and is not represented as completed by this register. T010 and T011 have not been assessed as completed gates here.

## 4. Standards and reference maturity

The detailed register is in `STANDARDS_REGISTER.csv`. The key distinction is:

- **Mapped/adapted:** T007 explains which fields or controls are informed by a reference.
- **Partially implemented:** a project schema or workflow implements selected concepts.
- **Conformance not assessed:** no formal conformance test/audit has been performed.
- **Certification absent:** no certificate is claimed.

No ISO, W3C, FAIR, DataCite, SPDX or other international certification is claimed for this project.

## 5. Licensing and rights

The repository root currently has no root-level `LICENSE` file in the inspected main branch. Existing T005 policy says not to commit assets with unclear or incompatible rights. This package therefore records rights status rather than inventing permissions.

The detailed file is `RIGHTS_AND_LICENSE_REGISTER.csv`. The rules are:

1. Project-authored documentation, code, datasets and 3D assets are separate copyright/licensing classes.
2. A project-wide license must not silently relicense third-party content or data.
3. Every external dataset must record exact product/version, provider, terms/license URL, access date, attribution, redistribution/derivative-use conditions, and evidence.
4. Every third-party asset must record creator, source URL, exact license/version, modification, attribution and included components.
5. Software dependencies must be inventoried with SPDX identifiers and notices; SPDX identifiers do not replace legal review.
6. No asset/data with unknown rights may be packaged into a public release.
7. A license choice for project-owned materials requires confirmation that contributors have authority to grant those rights. Proposed defaults are recommendations only until approved by the rights holder.

## 6. Release blocking conditions

Do not claim the project is internationally certified or release-ready until the applicable checks are complete:

- Scientific: correct world scope, causal claims, units, thresholds, uncertainty, calibration/validation status, expert review.
- Data: exact provenance, product-level license review, data quality, representativeness, checksums, spatial/temporal consistency.
- Software: dependency/license inventory, vulnerability/secret scan, reproducible build, integration and target-device tests.
- Assets: source/license/attribution for every model, texture, sound, font, icon and embedded component.
- Product: functional, usability, learning, VR comfort, accessibility, performance and final acceptance evidence as required by the project QA plan.

## 7. Evidence integrity

Each evidence record must identify: gate/task ID, artifact path, commit SHA, test/review method, date, actor, result, scope, limitations and evidence URL/log. A self-review must never be labeled independent. A synthetic demonstration must never be labeled real-world validation. A source candidate must never be labeled an approved dataset.

## 8. Decision required from rights holder

Before adding a root-level license or SPDX headers, the project owner must approve:
- documentation license (suggested candidate: CC BY 4.0 for original project documentation only);
- source-code license (suggested candidate: MIT or Apache-2.0 for original project code only);
- whether contributions are owned/authorized for relicensing;
- whether the project will publish original datasets/assets under separate licenses.

Until then, rights status remains **UNCONFIRMED / NO BLANKET GRANT**.
