# T007 — Standards & References Mapping

**Document ID:** T007-STD-MAP  
**Version:** 1.0.0  
**Review date:** 2026-12-09  
**Status:** Source-backed design mapping; not a certification of conformance.

## 1. Purpose and interpretation

This document explains which external references inform T007, which parts of the T007 policy/schema they support, and where T007 adds project-specific rules.

**Important distinction:** a reference can justify a metadata field or workflow rule. It does not prove that a project dataset exists, is accurate, is licensed for the intended use, or has been scientifically approved.

The mapping uses four relationship labels:

- **Direct concept:** the reference defines a concept or vocabulary used by T007.
- **Guidance:** the reference provides principles or a method that T007 adapts.
- **Domain-specific:** applicable only to a certain data type or discipline.
- **Internal project rule:** a deliberate project control; not claimed to be required by the cited reference.

## 2. Reference register

| Ref ID | Reference | Current/source status checked | T007 use | Limit / caution |
|---|---|---|---|---|
| REF-PROV-OV | W3C PROV Overview | W3C Working Group Note, 2013 | Conceptual provenance model: entities, activities, agents; derivation, attribution, reproducibility, versioning | Overview is explanatory; use PROV-DM/PROV-O for formal modelling |
| REF-PROV-DM | W3C PROV-DM | W3C Recommendation, 2013 | Entity/activity/agent relationships and provenance chain | T007 CSV is a lightweight project schema, not a full PROV-DM serialization |
| REF-PROV-O | W3C PROV-O | W3C Recommendation, 2013 | Optional machine-readable mapping of provenance to RDF/OWL | No RDF implementation is delivered by this T007 package |
| REF-PROV-PR | W3C PROV Primer | W3C Working Group Note, 2013 | Beginner explanation and practical examples | Primer is introductory, not a separate conformance target |
| REF-PROV-DC | W3C PROV-DC | W3C Working Group Note, 2013 | Interoperability bridge between Dublin Core Terms and PROV-O | Mapping is partial; do not assume every DCMI field has a direct PROV equivalent |
| REF-DCMI | DCMI Metadata Terms | DCMI Recommendation; current terms page | Descriptive metadata vocabulary: title, creator, description, identifier, date, publisher, source, rights, license, provenance, spatial, temporal | Vocabulary, not a complete scientific quality or uncertainty model |
| REF-FAIR | Wilkinson et al. (2016), FAIR Guiding Principles | Scientific Data 3, 160018; addendum 2019 | Findability, accessibility, interoperability, reusability; machine-actionable metadata and workflow transparency | High-level principles; FAIR does not certify accuracy or scientific validity |
| REF-DATACITE | DataCite Metadata Schema | Version 4.7 released 2026-03-03 | Persistent identification, citation, resource type, creators, dates, related identifiers and metadata for discovery/retrieval | Citation schema, not full provenance, geospatial quality, uncertainty or legal review |
| REF-ISO19115 | ISO 19115-1:2014 + amendments | Published standard; ISO page indicates a 2nd edition committee draft is under development (2026) | Geographic dataset/service metadata: extent, spatial/temporal aspects, reference system, distribution and quality-related metadata | Use published 2014 edition plus applicable amendments unless a later edition is formally published; do not cite the committee draft as a published standard |
| REF-ISO19157 | ISO 19157-1:2023 | Published International Standard | Geographic data quality components, evaluation and reporting | Does not prescribe universal minimum acceptable quality; project must define fitness-for-use criteria |
| REF-GUM | JCGM 100:2008 (GUM) and current JCGM maintenance material | BIPM lists JCGM 100:2008 and Amendment 1:2026 | General rules for evaluating and expressing measurement uncertainty | Measurement uncertainty guidance; not a complete treatment of model structural uncertainty or all ecological/climate uncertainty |
| REF-CC | Creative Commons license chooser and license deeds | Official CC resources | Identify and link to the exact CC license terms where a dataset/content is CC-licensed | A CC label alone does not establish that the uploader owns all rights or that third-party components are covered |
| REF-SPDX | SPDX License List | SPDX list version 3.29.0 shown on source page (2026-09-16) | Machine-readable identifiers for software licenses and software components | **Do not use SPDX as a substitute for a data/content license review.** Use it mainly for software/code dependencies unless a data license is explicitly represented and its scope verified |

## 3. Field-to-reference traceability

| T007 field / rule | Main reference(s) | How T007 applies it | Relationship |
|---|---|---|---|
| data_id, title, description, publisher_or_author, source_url_or_doi, publication_year | DCMI, DataCite, FAIR | Identify and describe the resource; enable citation and discovery | Direct concept / guidance |
| license, license_url, legal_review_status, license_evidence_url | DCMI rights/license terms, FAIR, CC; SPDX for software only | Store exact rights evidence; unknown rights remain pending review | Direct concept + internal control |
| parent_data_ids, processing_steps, transformation_method, model_id/version/run_id | W3C PROV-DM/PROV-O | Record source entities, processing activities, responsible agents and derivation links | Direct concept; simplified project implementation |
| file_version, checksum_sha256, canonical_path, provenance history | W3C PROV, FAIR | Support identification, change detection and reproducibility | Guidance + internal control |
| geographic_coverage, crs, spatial_support, spatial_resolution, temporal_coverage, temporal_resolution | ISO 19115-1, DCMI spatial/temporal terms | Describe geographic and temporal support where applicable | Domain-specific |
| quality_assessment_status, quality_dimensions, quality_assessment_method, representativeness_assessment | ISO 19157-1, ISO 19115-1 | Record how data quality and fitness for intended use were evaluated | Domain-specific + internal control |
| uncertainty_status, uncertainty_description, uncertainty_components, uncertainty_method | JCGM 100; ISO 19157-1 where geospatial quality applies | Separate reported measurement uncertainty from unassessed or unreported uncertainty | Guidance + domain-specific |
| OBSERVED / MODEL_OUTPUT / DERIVED / ASSUMPTION / ILLUSTRATIVE | W3C PROV informs entity/activity derivation; T006 evidence taxonomy | Project-specific evidence classes that describe epistemic/source status | Internal project taxonomy; not labels mandated by PROV |
| owner, reviewer, approver, review evidence | W3C PROV agent/attribution; FAIR stewardship | Identify responsibility and distinguish author self-check from independent review | Direct concept + internal control |
| stable IDs and related IDs across T007/T009/T010 | DataCite, DCMI, FAIR, W3C PROV | Preserve identity and links across dossiers, variables, datasets and derived outputs | Guidance + internal control |

## 4. Why the standards are complementary, not interchangeable

1. **PROV answers “how did this thing come to exist?”** It models entities, activities and agents and can represent derivation and attribution.
2. **Dublin Core answers “what is this resource?”** It supplies general descriptive terms and includes terms such as provenance, rights, license, spatial and temporal.
3. **DataCite answers “how can this research object be identified, cited and retrieved?”** It provides a structured citation-oriented metadata schema.
4. **FAIR answers “how should digital research objects be managed so people and machines can find, access, interoperate with and reuse them?”** It is a set of guiding principles, not a dataset-quality certificate.
5. **ISO 19115-1 answers “what metadata describe this geographic resource?”** It is relevant to GIS and spatial datasets.
6. **ISO 19157-1 answers “how is geographic data quality described, evaluated and reported?”** It does not decide the project's acceptable threshold.
7. **JCGM GUM answers “how should measurement uncertainty be evaluated and expressed?”** It should not be misrepresented as a universal uncertainty model for all simulation outputs.
8. **CC / SPDX help identify rights terms in their respective domains.** They do not replace checking the actual source's rights, third-party content and intended use.

## 5. T007 implementation decisions

The following are **project policy**, not claims that an external standard mandates these exact CSV columns or status values:

- Evidence classes: OBSERVED, MODEL_OUTPUT, DERIVED, ASSUMPTION, ILLUSTRATIVE.
- Record states: DRAFT, UNVERIFIED, IN_REVIEW, APPROVED, REJECTED, SUPERSEDED.
- Assumption states: OPEN, ACCEPTED, REJECTED, REPLACED.
- Explicit NOT_REPORTED / NOT_ASSESSED / NOT_APPLICABLE distinctions.
- A release gate requiring source traceability, license evidence, unit/spatial/temporal suitability and review evidence.
- Internal Data IDs and Assumption IDs and the linkages to T006, T009 and T010.
- A compact CSV schema rather than full implementation of PROV-O, ISO 19115-1 or DataCite XML/JSON.

## 6. Version and currency control

Checked on 2026-12-09. Re-check the publisher's canonical page before adopting a standard in a production pipeline.

- DataCite: cite **4.7** as the checked schema version.
- ISO 19115-1: the published reference is **ISO 19115-1:2014 with amendments**. A second-edition committee draft is in development; a draft is not a published International Standard.
- ISO 19157-1: cite **2023**.
- JCGM: the BIPM publication index lists the 2008 GUM and an **Amendment 1:2026**; the project must determine whether the amendment applies to a particular measurement method before claiming adoption.
- SPDX: version **3.29.0** was displayed on the checked license-list page.
- W3C PROV and DCMI references are stable published documents, but verify errata/version status when implementing machine-level mappings.

## 7. Canonical references

- W3C PROV Overview: https://www.w3.org/TR/prov-overview/
- W3C PROV Data Model: https://www.w3.org/TR/prov-dm/
- W3C PROV Ontology: https://www.w3.org/TR/prov-o/
- W3C PROV Primer: https://www.w3.org/TR/prov-primer/
- W3C PROV-DC mapping: https://www.w3.org/TR/prov-dc/
- DCMI Metadata Terms: https://www.dublincore.org/specifications/dublin-core/dcmi-terms/
- FAIR paper: https://doi.org/10.1038/sdata.2016.18
- DataCite Metadata Schema: https://schema.datacite.org/
- ISO 19115-1:2014: https://www.iso.org/standard/53798.html
- ISO 19115-1 second-edition committee draft status: https://www.iso.org/standard/91591.html
- ISO 19157-1:2023: https://www.iso.org/standard/78900.html
- JCGM Guides in Metrology: https://www.bipm.org/en/web/guest/publications/guides
- JCGM 100:2008: https://doi.org/10.59161/JCGM100-2008E
- Creative Commons chooser: https://creativecommons.org/chooser/
- SPDX License List: https://spdx.org/licenses/

## 8. Acceptance

This mapping is accepted as an **internal standards-reference traceability document** when reviewed for correct scope and links. It does not establish that all T007 fields are fully conformant to each standard, that all project datasets are FAIR, or that any data has passed scientific/legal review.
