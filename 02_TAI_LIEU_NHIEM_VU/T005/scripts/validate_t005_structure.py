from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
T005 = ROOT / "02_TAI_LIEU_NHIEM_VU" / "T005"
WORLDS = ["AQUA", "GAIA", "TERRA", "NOVA", "ATMOS", "INFERNO", "OMEGA", "ENERGIA"]
required = [
    T005 / "README.md",
    T005 / "T005_Repository_Convention.md",
    T005 / "T005_Repository_Structure_Specification.md",
    T005 / "T005_Folder_Ownership_Matrix.md",
    T005 / "T005_Naming_Version_Policy.md",
    T005 / "T005_Acceptance_Checklist.md",
    ROOT / ".gitignore",
    ROOT / ".gitattributes",
]
templates = [
    "README_TASK.md", "README_WORLD.md", "README_PROJECT.md",
    "README_GAMA_MODEL.md", "README_DATASET.md", "README_ASSET.md",
    "README_TEST.md", "project_registry.example.yml", "external_resources.example.yml", "project_registry.example.yml",\n    "external_resources.example.yml",
]
errors = []
for path in required:
    if not path.is_file():
        errors.append(f"Missing required file: {path.relative_to(ROOT)}")
for name in templates:
    if not (T005 / "templates" / name).is_file():
        errors.append(f"Missing template: templates/{name}")

spec_path = T005 / "T005_Repository_Structure_Specification.md"
if spec_path.exists():
    spec = spec_path.read_text(encoding="utf-8")
    for world in WORLDS:
        if world not in spec:
            errors.append(f"World ID missing from structure specification: {world}")
    for fragment in [
        "01_GAMA/models/worlds", "02_UNITY/Assets/01_Worlds",
        "03_DU_LIEU_KHOA_HOC_GIS", "04_TAI_NGUYEN_3D",
        "06_KIEM_THU_DANH_GIA", "RAW", "PROCESSED", "DERIVED",
    ]:
        if fragment not in spec:
            errors.append(f"Structure specification missing required section: {fragment}")

convention = T005 / "T005_Repository_Convention.md"
if convention.exists():
    body = convention.read_text(encoding="utf-8")
    for name in ["T005_Repository_Structure_Specification.md", "T005_Folder_Ownership_Matrix.md"]:
        if name not in body:
            errors.append(f"Convention does not link to {name}")
    for name in templates:
        if name not in body:
            errors.append(f"Convention does not index template {name}")

if errors:
    print("T005 STRUCTURE VALIDATION: FAIL")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print("T005 STRUCTURE VALIDATION: PASS")
print(f"- {len(required)} core files checked")
print(f"- {len(templates)} reusable templates checked")
print(f"- {len(WORLDS)} world IDs checked")
print("- required GAMA, Unity, GIS, 3D, test and data-class sections checked")
