#!/usr/bin/env python3
"""T007 Dataset Lab: integrity, lightweight QA, reference simulation and exports.

Core features use only Python's standard library. This tool never grants legal
approval or scientific approval automatically.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import mimetypes
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

WORLDS = {"AQUA", "GAIA", "TERRA", "NOVA", "ATMOS", "INFERNO", "OMEGA", "ENERGIA"}
REVIEW_STATES = {"PENDING_REVIEW", "REVIEWED_COMPATIBLE", "REVIEWED_RESTRICTED", "REJECTED"}
EVIDENCE = {"OBSERVED", "MODEL_OUTPUT", "DERIVED", "ASSUMPTION", "ILLUSTRATIVE"}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_manifest(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Manifest root must be a JSON object.")
    return data


def save_manifest(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def cmd_hash(args: argparse.Namespace) -> int:
    file_path = args.file.resolve()
    if not file_path.is_file():
        raise FileNotFoundError(file_path)
    digest = sha256_file(file_path)
    if args.manifest:
        manifest_path = args.manifest.resolve()
        manifest = load_manifest(manifest_path) if manifest_path.exists() else {}
        manifest.setdefault("file", {})
        manifest["file"].update({
            "path": str(file_path),
            "sha256": digest,
            "size_bytes": file_path.stat().st_size,
            "hash_algorithm": "SHA-256",
            "hash_computed_at_utc": datetime.now(timezone.utc).isoformat(),
        })
        save_manifest(manifest_path, manifest)
    print(json.dumps({"file": str(file_path), "size_bytes": file_path.stat().st_size, "sha256": digest}, indent=2))
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    manifest = load_manifest(args.manifest)
    record = manifest.get("file", {})
    path = Path(record.get("path", ""))
    if not path.is_absolute():
        path = (args.manifest.parent / path).resolve()
    if not path.is_file():
        print(f"FAIL: file not found: {path}")
        return 2
    actual = sha256_file(path)
    expected = record.get("sha256")
    if not expected:
        print("FAIL: manifest has no recorded SHA-256; run hash first.")
        return 2
    result = {
        "file": str(path),
        "expected_sha256": expected,
        "actual_sha256": actual,
        "size_bytes": path.stat().st_size,
        "integrity": "PASS" if actual.lower() == expected.lower() else "FAIL",
    }
    print(json.dumps(result, indent=2))
    return 0 if result["integrity"] == "PASS" else 2


def inspect_csv(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames:
            raise ValueError("CSV has no header.")
        columns = reader.fieldnames
        rows = list(reader)
    numeric: dict[str, dict[str, float | int | None]] = {}
    for column in columns:
        values: list[float] = []
        for row in rows:
            raw = (row.get(column) or "").strip()
            if not raw:
                continue
            try:
                value = float(raw)
                if math.isfinite(value):
                    values.append(value)
            except ValueError:
                pass
        if values:
            numeric[column] = {
                "count": len(values),
                "missing_or_non_numeric": len(rows) - len(values),
                "min": min(values),
                "max": max(values),
                "mean": statistics.fmean(values),
            }
    coordinate_warnings = []
    for key in ("longitude", "lon", "x"):
        if key in columns:
            vals = [float(r[key]) for r in rows if (r.get(key) or "").strip()]
            if key in ("longitude", "lon") and any(v < -180 or v > 180 for v in vals):
                coordinate_warnings.append(f"{key} outside longitude range [-180, 180]")
    for key in ("latitude", "lat", "y"):
        if key in columns:
            vals = [float(r[key]) for r in rows if (r.get(key) or "").strip()]
            if key in ("latitude", "lat") and any(v < -90 or v > 90 for v in vals):
                coordinate_warnings.append(f"{key} outside latitude range [-90, 90]")
    return {
        "format": "CSV",
        "rows": len(rows),
        "columns": columns,
        "numeric_summary": numeric,
        "coordinate_warnings": coordinate_warnings,
    }


def inspect_geojson(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    features = data.get("features", []) if data.get("type") == "FeatureCollection" else [data]
    types: dict[str, int] = {}
    invalid = 0
    for feature in features:
        geom = (feature or {}).get("geometry") or {}
        kind = geom.get("type", "NULL")
        types[kind] = types.get(kind, 0) + 1
        coords = geom.get("coordinates")
        if kind == "Point" and (not isinstance(coords, list) or len(coords) < 2):
            invalid += 1
    return {"format": "GeoJSON", "features": len(features), "geometry_types": types, "invalid_points": invalid}


def cmd_inspect(args: argparse.Namespace) -> int:
    path = args.file
    if not path.is_file():
        raise FileNotFoundError(path)
    suffix = path.suffix.lower()
    if suffix == ".csv":
        result = inspect_csv(path)
    elif suffix in {".json", ".geojson"}:
        result = inspect_geojson(path)
    else:
        result = {
            "format": suffix.lstrip(".").upper() or "UNKNOWN",
            "size_bytes": path.stat().st_size,
            "mime_guess": mimetypes.guess_type(path.name)[0],
            "note": "Container/format-specific deep inspection requires an optional reader or source-specific QA profile.",
        }
    result.update({"file": str(path), "size_bytes": path.stat().st_size, "sha256": sha256_file(path)})
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def cmd_audit(args: argparse.Namespace) -> int:
    m = load_manifest(args.manifest)
    errors: list[str] = []
    warnings: list[str] = []
    for key in ("data_id", "world", "dataset_name", "provider", "source_url", "product_version", "file", "license_review"):
        if not m.get(key):
            errors.append(f"Missing required manifest field: {key}")
    if m.get("world") not in WORLDS:
        errors.append("world must be one of the eight canonical world IDs.")
    if m.get("evidence_class") not in EVIDENCE:
        errors.append("evidence_class is missing or invalid.")
    lic = m.get("license_review", {})
    if lic.get("review_status") not in REVIEW_STATES:
        errors.append("license_review.review_status is missing or invalid.")
    if lic.get("review_status") == "REVIEWED_COMPATIBLE":
        for key in ("license_id", "license_url", "attribution", "reviewer", "reviewed_at", "evidence_url"):
            if not lic.get(key):
                errors.append(f"Compatible license review requires license_review.{key}.")
    elif lic.get("review_status") == "PENDING_REVIEW":
        warnings.append("Legal/rights review is still pending; do not redistribute or mark approved.")
    file_record = m.get("file", {})
    if not file_record.get("sha256"):
        warnings.append("No SHA-256 recorded; run the hash command on the actual downloaded file.")
    if not m.get("spatial") or not m.get("temporal"):
        warnings.append("Spatial or temporal metadata is incomplete.")
    report = {
        "manifest": str(args.manifest),
        "structural_result": "PASS" if not errors else "FAIL",
        "approval": "NOT_APPROVED",
        "errors": errors,
        "warnings": warnings,
        "important": "This audit checks metadata completeness only; it is not a legal opinion or scientific validation.",
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not errors else 2


def cmd_simulate_demo(args: argparse.Namespace) -> int:
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    n, steps, alpha = 31, 40, 0.12
    grid = [[0.0 for _ in range(n)] for _ in range(n)]
    grid[n // 2][n // 2] = 100.0
    frames_dir = out / "frames"
    frames_dir.mkdir(exist_ok=True)
    summary = []
    for step in range(steps + 1):
        total = sum(map(sum, grid))
        maximum = max(max(row) for row in grid)
        summary.append({"step": step, "total": total, "maximum": maximum})
        if step in (0, 1, 5, 10, 20, 40):
            with (frames_dir / f"frame_{step:03d}.csv").open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(["row", "column", "value"])
                for y, row in enumerate(grid):
                    for x, value in enumerate(row):
                        writer.writerow([y, x, f"{value:.8f}"])
        if step == steps:
            break
        nxt = [row[:] for row in grid]
        for y in range(1, n - 1):
            for x in range(1, n - 1):
                lap = grid[y-1][x] + grid[y+1][x] + grid[y][x-1] + grid[y][x+1] - 4 * grid[y][x]
                nxt[y][x] = grid[y][x] + alpha * lap
        grid = nxt
    report = {
        "model": "2D explicit finite-difference diffusion demo",
        "classification": "ILLUSTRATIVE_SYNTHETIC_NOT_SCIENTIFICALLY_CALIBRATED",
        "grid": [n, n],
        "steps": steps,
        "alpha": alpha,
        "boundary": "fixed zero-flux-like no-update outer ring",
        "metrics": summary,
        "interpretation": "Pipeline smoke test only. Not an AQUA/ATMOS/GAIA/etc. validated process model.",
    }
    (out / "simulation_summary.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"result": "PASS", "output": str(out), "frames": 6, "summary": str(out / "simulation_summary.json")}, indent=2))
    return 0


def read_points(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or not {"x", "y"}.issubset(reader.fieldnames):
            raise ValueError("Point CSV must contain numeric x and y columns.")
        rows = list(reader)
        fields = reader.fieldnames
    for index, row in enumerate(rows, start=1):
        try:
            float(row["x"]); float(row["y"])
        except (TypeError, ValueError):
            raise ValueError(f"Row {index} has non-numeric x/y coordinates.")
    return rows, fields


def cmd_export_gama(args: argparse.Namespace) -> int:
    rows, fields = read_points(args.input)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({"result": "PASS", "target": "GAMA agent CSV", "rows": len(rows), "output": str(args.out)}, indent=2))
    return 0


def cmd_export_unity(args: argparse.Namespace) -> int:
    rows, fields = read_points(args.input)
    features = []
    for row in rows:
        properties = {key: value for key, value in row.items() if key not in {"x", "y"}}
        features.append({"position": {"x": float(row["x"]), "y": 0.0, "z": float(row["y"])}, "properties": properties})
    payload = {
        "format": "T007_DATASET_LAB_POINT_FEATURES_V1",
        "coordinate_note": "x/y copied without reprojection; Unity position is a placeholder mapping, not guaranteed metres.",
        "source_columns": fields,
        "features": features,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"result": "PASS", "target": "Unity JSON interchange", "features": len(features), "output": str(args.out)}, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("hash", help="Compute SHA-256 from actual file bytes.")
    p.add_argument("--file", type=Path, required=True); p.add_argument("--manifest", type=Path)
    p.set_defaults(func=cmd_hash)
    p = sub.add_parser("verify", help="Recompute and compare SHA-256 from manifest.")
    p.add_argument("--manifest", type=Path, required=True); p.set_defaults(func=cmd_verify)
    p = sub.add_parser("inspect", help="Inspect CSV/JSON/GeoJSON and compute file hash.")
    p.add_argument("--file", type=Path, required=True); p.set_defaults(func=cmd_inspect)
    p = sub.add_parser("audit", help="Check manifest and license-review evidence completeness.")
    p.add_argument("--manifest", type=Path, required=True); p.set_defaults(func=cmd_audit)
    p = sub.add_parser("simulate-demo", help="Run synthetic diffusion pipeline smoke test.")
    p.add_argument("--out", type=Path, required=True); p.set_defaults(func=cmd_simulate_demo)
    p = sub.add_parser("export-gama", help="Export point CSV for GAMA agent import.")
    p.add_argument("--input", type=Path, required=True); p.add_argument("--out", type=Path, required=True); p.set_defaults(func=cmd_export_gama)
    p = sub.add_parser("export-unity", help="Export point JSON interchange for Unity import.")
    p.add_argument("--input", type=Path, required=True); p.add_argument("--out", type=Path, required=True); p.set_defaults(func=cmd_export_unity)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
