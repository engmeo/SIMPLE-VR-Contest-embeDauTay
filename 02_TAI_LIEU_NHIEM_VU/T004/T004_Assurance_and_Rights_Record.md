# T004 — Architecture Assurance & Rights Record

**Status:** DOCUMENTED DESIGN BASELINE — NOT RUNTIME ACCEPTED

## Evidence
Architecture v3 Markdown, Draw.io, DOCX and PDF artifacts describe component responsibilities, context/component/data-flow/sequence/failure-recovery views, GAMA–WebPlatform–Unity–XR boundaries, data/GIS/asset adapters, risks and proposed release gates.

## Standards / methods
The architecture uses component responsibilities, interfaces, data flows, failure modes, deployment/version concerns and release gates. No explicit ISO/IEC/IEEE 42010 conformance mapping or independent architecture review is evidenced. CRS, units, timestamps, schemas, provenance and reproducibility are design requirements, not proof of OGC/ISO implementation.

## Verification status
- Documentation and source diagrams: PRESENT.
- Runtime integration: NOT VERIFIED by architecture documents.
- Target deployment topology/version matrix: MUST be confirmed against actual installed releases.
- Independent review: NOT EVIDENCED.

## Rights
Architecture text/diagrams are project-authored only to the extent confirmed by contributors. Third-party logos, screenshots, diagrams, code or excerpts require separate source and rights records. Tool/plugin licenses remain with their respective owners.

## Acceptance gaps
1. Confirm exact plugin/toolchain/Unity/GAMA/WebPlatform versions and commits.
2. Run sequence, connection, lifecycle, data-contract, failure/recovery and reproducibility tests.
3. Record environment, logs, build hashes and results.
4. Obtain independent architecture review if claiming external review.

## Gate decision
**DOCUMENTED / DESIGN BASELINE ONLY. NOT RUNTIME VERIFIED, NOT INDEPENDENTLY AUDITED, NOT CERTIFIED.**
