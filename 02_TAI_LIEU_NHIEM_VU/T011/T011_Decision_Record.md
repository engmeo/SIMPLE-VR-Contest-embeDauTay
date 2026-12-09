# T011 — Prototype Selection Decision Record

**Version:** 0.1.0  
**Decision status:** PROVISIONAL SCOPE BASELINE / DELIVERY READINESS NOT VERIFIED

## 1. Decision

Preserve the eight-world universe, but do not attempt eight fully playable/scientifically modelled worlds in the first prototype.

The initial prototype slice is:
- NEXUS: central hub and mission navigation.
- ORION: AI Guide/adaptive guidance direction.
- AQUA, GAIA and TERRA: initial world scope.

NOVA, ATMOS, INFERNO, OMEGA and ENERGIA remain part of the broader universe and are deferred from the first playable slice. Deferral is not rejection and does not change their themes.

## 2. Why this is a scope decision, not a readiness claim

The Concept Note and current project scope establish the prototype slice. The available repository evidence does not yet establish:
- selected and licensed datasets for each world;
- domain-reviewed variables and causal models;
- calibration/validation evidence;
- measured implementation effort;
- tested runtime adapters or Unity/GAMA integration.

Therefore data readiness, model feasibility, effort and validation potential are marked NOT_ASSESSED rather than assigned invented 1–5 scores. Demo visibility is qualitative and refers to the intended player-facing design, not a tested build.

## 3. Scoring policy

Do not calculate a weighted total until the project owner approves weights and evidence sources. A numeric score is only permitted when the row cites:
1. evidence artifact and version;
2. named evaluator/date;
3. explicit 1–5 rubric definition;
4. confidence and unresolved assumptions.

Until then use SELECT_BASELINE, SELECT_PROTOTYPE_SCOPE or DEFER with written rationale.

## 4. Cross-world link decision

No cross-world link is selected as an implemented prototype dependency by this record. TERRA → AQUA sediment transfer remains a T010 candidate only: the consumer variable is absent from T009 and the mission/model boundary is unconfirmed. Do not use it as a required gameplay chain until the T010 gates pass.

The prototype must still demonstrate the Concept Note decision-stress-testing loop through approved mission mechanics and observable world-state/impact changes. The exact causal path must come from the approved mission design, not be invented by this prioritization document.

## 5. Reopen conditions

Reassess deferred worlds only when all applicable evidence exists:
- approved mission/story requirement;
- T006 concept-aligned dossier and domain reviewer;
- T007 dataset ID, license, provenance and quality assessment;
- T009 approved variables;
- T010 approved interface if cross-world;
- named implementation owner, effort estimate and runtime test plan.

## 6. Sign-off

Project owner confirmation and domain-owner reviews are still required. This record is a documented proposal, not a final scientific or production approval.
