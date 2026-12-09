# Dataset Acquisition Checklist

Use one copy of this checklist per exact product/version and intended use.

## A. Scientific fit
- [ ] Approved world research question and system boundary exist in T006.
- [ ] AOI/geographic coverage selected and justified.
- [ ] Time range and temporal support selected.
- [ ] Variables and units match T009 or a pending variable proposal is documented.
- [ ] Spatial support is understood (point, line, polygon, raster cell, grid, national aggregate).
- [ ] Dataset is suitable for the intended visualization/simulation scale.
- [ ] Evidence class is assigned correctly (OBSERVED, MODEL_OUTPUT, DERIVED, ASSUMPTION, ILLUSTRATIVE).

## B. Product identity
- [ ] Exact product title and provider.
- [ ] Collection/version/processing level.
- [ ] Product documentation and methodology URL.
- [ ] Publication/update date and data reference period.
- [ ] File format and selected variables/bands.
- [ ] Quality flags and nodata conventions.

## C. Rights and attribution
- [ ] Exact product-level license/terms inspected.
- [ ] Redistribution and modification conditions understood.
- [ ] Commercial/non-commercial restrictions checked if relevant.
- [ ] Attribution text and citation instructions retained.
- [ ] Legal review recorded; unresolved rights stay PENDING_REVIEW.

## D. File acquisition and integrity
- [ ] Original file downloaded from the authoritative source.
- [ ] Original filename retained.
- [ ] Download/access timestamp recorded in ISO 8601.
- [ ] File size recorded.
- [ ] SHA-256 computed from the actual downloaded bytes.
- [ ] File stored in approved raw-data storage.
- [ ] Credentials/secrets are not included in Git.

## E. Data quality and representativeness
- [ ] File opens and schema matches documentation.
- [ ] Coordinates and CRS checked.
- [ ] Units and scale factors checked.
- [ ] Temporal coverage and time zone/calendar checked.
- [ ] Missing values, duplicates and quality flags assessed.
- [ ] Spatial/temporal representativeness assessed for the AOI.
- [ ] Uncertainty and known biases documented.
- [ ] Independent reference/validation data identified where needed.

## F. Integration
- [ ] T007 Data Register record created.
- [ ] Assumptions entered in Assumption Register.
- [ ] T006 Data Inventory references Data IDs.
- [ ] T009 variables match units and semantics.
- [ ] T010 data contract includes spatial/time mapping and provenance.
- [ ] Reproducible processing script and software version recorded.
- [ ] Unity/GAMA import test performed on a small subset.
- [ ] Reviewer, review date and evidence link recorded.

**Approval rule:** all applicable items must have evidence before APPROVED_FOR_SPECIFIED_USE. A checked box without an evidence path is not a completed review.
