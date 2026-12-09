# T004 — Architecture Assurance & Rights Record

**Status:** DOCUMENTED DESIGN BASELINE — NOT RUNTIME ACCEPTED  
**Evidence:** `deliverables/T004_Architecture_v3.md`, `.drawio`, `.docx`, `.pdf`.

## Scope assessed
Architecture component inventory, context/component/data-flow/sequence/failure-recovery views, GAMA–WebPlatform–Unity–XR boundaries, data/GIS/asset adapters, risks and proposed release gates.

## Standards / methods
- Architecture document uses component responsibilities, interfaces, data flows, failure modes, deployment/version concerns and release gates.
- No explicit ISO/IEC/IEEE 42010 conformance mapping or independent architecture review was located. Do not claim ISO 42010 compliance.
- CRS, units, timestamps, schema, provenance, version and reproducibility controls are architecture requirements, not proof of implemented conformance to OGC/ISO standards.

## Evidence status
- Documentation: PRESENT.
- Draw.io/Markdown source: PRESENT.
- Runtime integration: NOT VERIFIED by this architecture document.
- Target deployment topology/version matrix: MUST be confirmed against actual installed releases.
- Independent review: NOT EVIDENCED.

## Rights and license
- Architecture diagrams and text: project-authored status and contributor authority must be confirmed before applying CC BY 4.0.
- Third-party logos, screenshots, diagrams, code or excerpts: record separately; citation alone is not a reproduction license.
- Referenced tools/plugins: their licenses remain with their respective owners; do not imply endorsement or sublicensing.

## Acceptance gaps
1. Confirm exact plugin/toolchain/Unity/GAMA/WebPlatform versions and commits.
2. Run the sequence, connection, lifecycle, data-contract, failure/recovery and reproducibility tests from the architecture release-gate list.
3. Record test environment, logs, build hashes and result.
4. Obtain independent architecture review if claiming externally reviewed architecture.

## Gate decision
**DOCUMENTED / DESIGN BASELINE ONLY.** Not runtime verified, not independently audited, not certified.
