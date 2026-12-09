# T005 — Repository Convention Assurance & Rights Record

**Status:** SCOPED PASS — SELF-REVIEW AND CI; NOT FULL PROJECT ACCEPTANCE

## Evidence
T005 acceptance checklist, naming/version policy, folder ownership matrix, templates, validator and CI evidence. CI validates required files, templates, world placement paths, Markdown links, Draw.io XML, template-copy smoke test and Asset Bible registry/path mapping.

## Latest corrective verification
A CI run triggered during the assurance refresh found broken relative links in T005_Handover_Package.md because it resides under deliverables/. PR #19 corrected those links to the actual T005 root files, templates and repository-level references. GitHub Actions run 48266252607 passed the T005 structural validator after this correction.

## Standards / practices
ISO-like date format is used in naming policy; this is not a declaration of ISO 8601 runtime timestamp conformance. Semantic versioning is referenced for model/release versioning. Git branch/commit, canonical paths, ownership, .gitignore/.gitattributes and templates are internal project controls, not international certification. SPDX is referenced for future machine-readable license identification; a complete SBOM/license inventory is not evidenced.

## Not verified
Independent new-member onboarding, real RAW immutability, LFS storage, dedicated secret scan, full GAMA/Unity runtime and per-resource legal rights.

## Rights
T005-authored docs/templates/diagrams may use CC BY 4.0 only after rights-holder confirmation. Validator/scripts may use MIT or Apache-2.0 only after rights-holder confirmation. Asset Bible records do not transfer rights in underlying models, textures or animations. Every asset/dataset needs its own source/license evidence.

## Gate decision
**PASS WITHIN T005 REPOSITORY & FOLDER CONVENTION SCOPE.** No claim of full repository security, runtime, legal or independent audit.
