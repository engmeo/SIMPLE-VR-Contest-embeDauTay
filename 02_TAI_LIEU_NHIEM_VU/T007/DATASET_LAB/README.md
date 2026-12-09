# T007 Dataset Lab — validation and simulation substitute

**Purpose:** provide a reproducible Python-based pre-integration test bench for acquired datasets, without requiring GAMA or Unity to be installed.

This is a **data QA + reference simulation + export adapter**, not a replacement for every GAMA/Unity capability and not proof of scientific validity.

## What it can do

| Stage | Automated capability | What still needs a human |
|---|---|---|
| File integrity | SHA-256, byte size, manifest update, re-hash verification | Confirm that the downloaded file is the intended official product |
| Format/schema | CSV/JSON/GeoJSON parsing, required fields, basic numeric summaries, coordinate range checks | Confirm semantics, units, CRS, scale factors and product-specific quality flags |
| License evidence | Check that source URL, license identifier, license URL, attribution and reviewer fields are recorded | Interpret actual terms, restrictions, attribution and redistribution rights; tool never declares legal approval |
| Representativeness | Report extent, time fields if provided, missingness, coordinate ranges and sample counts | Decide whether station/footprint/grid coverage represents the chosen AOI and research question |
| Simulation | Run an explicit 2D diffusion reference model on a small scalar grid; deterministic output and metrics | Choose a scientifically justified model, parameters, boundary conditions and validate against independent observations |
| GAMA handoff | Export point records to a clean agent CSV with x/y and selected attributes | Import into GAMA and check model-specific species/geometry behavior |
| Unity handoff | Export normalized JSON with coordinates, properties and CRS metadata | Import in Unity, apply coordinate transform, inspect rendering, interaction, frame rate and VR behavior |

## Quick start

Requires Python 3.12+; the core CLI uses only the Python standard library.

```powershell
# From repository root
$lab = "02_TAI_LIEU_NHIEM_VU/T007/DATASET_LAB"

# Hash the real file and record its checksum in a manifest
python "$lab/dataset_lab.py" hash --file "data/raw/example.csv" --manifest "data/manifests/example.json"

# Recompute and verify the recorded checksum
python "$lab/dataset_lab.py" verify --manifest "data/manifests/example.json"

# Inspect a CSV or GeoJSON file
python "$lab/dataset_lab.py" inspect --file "data/raw/example.csv"

# Validate a manifest; legal review is deliberately not auto-approved
python "$lab/dataset_lab.py" audit --manifest "data/manifests/example.json"

# Run a clearly labelled synthetic reference simulation
python "$lab/dataset_lab.py" simulate-demo --out "build/dataset_lab_demo"

# Export point CSV for GAMA agents and Unity-side JSON
python "$lab/dataset_lab.py" export-gama --input "$lab/fixtures/synthetic_points.csv" --out "build/gama_agents.csv"
python "$lab/dataset_lab.py" export-unity --input "$lab/fixtures/synthetic_points.csv" --out "build/unity_points.json"
```

## Manifest contract

See [manifest.example.json](manifest.example.json). The SHA-256 value must be computed from the actual bytes. Download timestamp and product/version must come from the acquisition record, not be guessed. License review stays `PENDING_REVIEW` until a named human reviewer records the exact terms and evidence.

## Reference simulation

The demo uses the explicit discrete diffusion equation:

`u_next = u + alpha * (left + right + up + down - 4*u)`

with fixed zero-flux boundaries and a small stability-safe alpha. It demonstrates the execution pipeline, reproducibility and data handoff only. It is not a calibrated water, climate, fire, ecology, waste or energy model.

## GAMA / Unity interoperability

The two exporters intentionally create simple interchange files:
- GAMA CSV: one row per point/agent with numeric x/y and selected attributes.
- Unity JSON: a FeatureCollection-like object with CRS label, source metadata and point properties.

Coordinate values are not silently reprojected. If source coordinates are longitude/latitude, convert them into a suitable local/project coordinate system before treating them as Unity metres or GAMA world units.

## Data storage policy

Do not commit large raw datasets, restricted data, API keys or credentials. Keep raw data outside Git or in approved external storage. Commit only small synthetic fixtures, manifests with non-sensitive metadata, scripts and QA reports. Add real file checksums and controlled file locations to T007 Data Register.

## Exit criteria before marking a dataset APPROVED_FOR_SPECIFIED_USE

1. Exact source product/version, variables, AOI and time range are recorded.
2. Actual downloaded bytes are hashed and re-verification passes.
3. Format/schema, units, CRS, missing values and quality flags are reviewed.
4. License/attribution review has named reviewer and evidence URL.
5. Representativeness and uncertainty are documented for the intended use.
6. Reference simulation/export succeeds on a subset.
7. GAMA/Unity target-specific import test is later recorded separately.
8. Scientific owner approves the exact use, not the dataset universally.
