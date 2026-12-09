# Project Assurance, Standards & Licensing Register

**Document set:** ASSURANCE-001  
**Revision:** 1.1.3-draft  
**Assessment date:** 2026-12-09  
**Status:** Internal evidence-based assessment; not certification, legal opinion or independent audit.

## 1. Purpose
This register consolidates evidence for T004–T011. A merged PR or passing structural CI does not automatically complete a task, prove scientific correctness, clear rights or verify runtime integration.

## 2. Status vocabulary
- DOCUMENTED — controlled document/design exists.
- STRUCTURALLY_VERIFIED — the specified machine-readable structure/tests/CI passed.
- IMPLEMENTED — executable code/configuration exists.
- RUNTIME_VERIFIED — tested in the actual target application/device/environment.
- SCIENTIFICALLY_REVIEWED — named domain expert, date, scope and evidence recorded.
- LEGAL_REVIEWED — exact source/product/version and intended use reviewed against authoritative terms.
- INDEPENDENTLY_AUDITED — independent reviewer assessed the stated scope.
- CERTIFIED — competent external certification body issued a valid certificate for a defined scope.
- PENDING / NOT TESTED / NOT APPLICABLE — never convert these to PASS.

## 3. Current gate assessment

| Gate | Evidence-backed state | Achieved | Blocking gaps |
|---|---|---|---|
| T004 Architecture | DOCUMENTED | Architecture v3 Markdown/DOCX/PDF/Draw.io; component boundaries, data flows, risks and release gates | No full end-to-end runtime evidence; deployment/version matrix and independent architecture review pending |
| T005 Repository convention | STRUCTURALLY_VERIFIED within scoped checks; self-review | Naming, folder ownership, templates, paths, Draw.io, internal links, asset registry and CI; PR #19 fixed handover relative links, CI run 48266252607 passed | Independent onboarding, real RAW immutability, LFS storage, specialist security scan and GAMA/Unity runtime not verified |
| T006 Scientific dossiers | CONCEPT-ALIGNED DOCUMENTATION BASELINE | PR #14 corrected INFERNO, AQUA and root README scope; OMEGA explicitly provisional | Domain-expert sign-off, mission traceability, selected data, calibration and validation pending |
| T007 Data provenance/catalog/lab | STRUCTURALLY_VERIFIED TOOLING ONLY | Provenance policy/schema, source discovery, 29 candidate datasets, Dataset Lab, synthetic demo and CI | Candidate ≠ acquired/approved dataset; product-level legal clearance, real-data QA, domain sign-off and deployed adapters pending |
| T008 Scientific review governance | PROCESS DOCUMENTED / REVIEWERS NOT ASSIGNED | Eight-world competence/review-scope matrix, review record template, validator and CI run 48266860426 | No reviewer has accepted; no scientific review findings or approvals exist |
| T009 World State dictionary | STRUCTURALLY_VERIFIED for current checks; DRAFT | 24 proposed variables (all PROPOSED), normalized-record JSON Schema, CSV validator, 8 unit tests and CI run 48274039522 | All variables PROPOSED; domain review, source binding, complete mission coverage and runtime schema pending |
| T010 Cross-world protocol | STRUCTURALLY_VERIFIED for current checks; NO LINK APPROVED | Interface specification, contract schema/template/register, validator and CI run 48264858407 | TERRA→AQUA endpoints exist as typed event-mass candidates; mission inclusion, receiving boundary and routing/retention review pending; no runtime adapter or domain sign-off |
| T011 Prototype selection | STRUCTURALLY_VERIFIED for matrix structure; PROVISIONAL | Eight-world matrix plus NEXUS/ORION, decision record, validator and CI run 48265082435 | Owner sign-off, approved end-to-end mission chain, data readiness and measured effort estimates pending |

| T110 Runtime schemas | SCHEMA BASELINE IMPLEMENTED | Seven Draft 2020-12 schemas for state, event, intervention, cross-world, session/control and errors; validator and positive/negative CI fixtures (run 48273468052) | No runtime adapters, application integration, recovery/performance tests or scientific approval |\n\n## 4. Standards and reference maturity
See STANDARDS_REGISTER.csv. It distinguishes mapped/adapted concepts from partial implementation, conformance assessment and certification. No ISO, W3C, FAIR, DataCite, SPDX, OGC or other international certification is claimed.

- W3C PROV-DM/PROV-O, DCMI, FAIR, DataCite, ISO 19115-1, ISO 19157-1, GUM and SPDX are mapped/adapted at selected-field or concept level in T007; this is not full conformance.
- JSON Schema Draft 2020-12 is used for the T009 dictionary record, T010 design contract and T110 runtime message baseline; CI validates schemas and selected fixtures, not the complete JSON Schema conformance suite.
- ISO/IEC/IEEE 42010, ISO/IEC 25010, ISO/IEC/IEEE 12207, ISO/IEC/IEEE 29119, ISO 8601 and OGC profiles remain recommendations unless explicitly evidenced otherwise.

## 5. Licensing and rights
The inspected main branch has no root-level LICENSE. This register records rights status; it does not invent permissions.

1. Project-authored documentation, code, datasets and 3D assets are separate licensing classes.
2. A project-wide license must not relicense third-party data/assets.
3. Each external dataset needs exact product/version, provider, authoritative terms, intended use, attribution and evidence.
4. Each third-party asset needs creator, source, exact license/version, modifications and attribution.
5. Dependencies need exact versions, SPDX identifiers, license texts/notices and an SBOM; SPDX is not legal approval.
6. Unknown-rights assets/data must not enter a public release.
7. A blanket project license requires confirmation that contributors/rights holders have authority to grant it.

Suggested candidates only: CC BY 4.0 for original project documentation; MIT or Apache-2.0 for original project code. Neither is approved. No root LICENSE is added.

## 6. Release blockers
Scientific scope/causality/units/uncertainty/review; exact data provenance/license/quality; dependency and vulnerability inventory; third-party asset rights; target-device/runtime integration; usability/learning/VR comfort/performance and project QA acceptance.

## 7. Evidence integrity
Each evidence record identifies task, artifact path, commit SHA, method, date, actor, result, scope, limitations and evidence URL/log. Self-review is not independent. Synthetic demo is not real-world validation. Dataset candidate is not an approved dataset.

## 8. Rights-holder decision required
Before adding root LICENSE or SPDX headers, project owner must approve documentation/code license choices and confirm contributor authority. Until then: **UNCONFIRMED / NO BLANKET GRANT**.
