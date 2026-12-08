from pathlib import Path
import re
import sys
import tempfile
import shutil
import xml.etree.ElementTree as ET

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
    ROOT / ".github" / "workflows" / "validate-t005.yml",
    ROOT / "03_KIEN_TRUC_TOAN_CUC" / "03_KIEN_TRUC_TICH_HOP" / "ARCH_GAMA_UNITY_RUNTIME_INTEGRATION.md",
    ROOT / "05_QUAN_LY_DU_AN" / "02_DANH_MUC_ASSET" / "README.md",
]
templates = [
    "README_TASK.md", "README_WORLD.md", "README_PROJECT.md",
    "README_GAMA_MODEL.md", "README_DATASET.md", "README_ASSET.md",
    "README_TEST.md", "project_registry.example.yml",
    "external_resources.example.yml", "TEST_NEW_MEMBER_HANDOVER.md",
]
errors = []
checks = []

def require(condition, message):
    if not condition:
        errors.append(message)

for path in required:
    require(path.is_file(), f"Missing required file: {path.relative_to(ROOT)}")
checks.append(f"{len(required)} required files")

for name in templates:
    require((T005 / "templates" / name).is_file(), f"Missing template: templates/{name}")
checks.append(f"{len(templates)} reusable templates")

spec_path = T005 / "T005_Repository_Structure_Specification.md"
if spec_path.exists():
    spec = spec_path.read_text(encoding="utf-8")
    for world in WORLDS:
        require(world in spec, f"World ID missing from structure specification: {world}")
    for fragment in [
        "01_GAMA/models/worlds", "02_UNITY/Assets/01_Worlds",
        "03_DU_LIEU_KHOA_HOC_GIS", "04_TAI_NGUYEN_3D",
        "06_KIEM_THU_DANH_GIA", "06_INTEGRATION_GATEWAY", "RAW", "PROCESSED", "DERIVED",
    ]:
        require(fragment in spec, f"Structure specification missing required section: {fragment}")
    for world in WORLDS:
        require(f"models/worlds/{world}/" in spec, f"Missing GAMA world path: {world}")
        require(f"Assets/01_Worlds/{world}/" in spec, f"Missing Unity world path: {world}")
        require(f"01_RAW/{world}/" in spec, f"Missing RAW dataset path: {world}")
checks.append("8 world placement paths across GAMA, Unity and GIS")

architecture_path = ROOT / "03_KIEN_TRUC_TOAN_CUC" / "03_KIEN_TRUC_TICH_HOP" / "ARCH_GAMA_UNITY_RUNTIME_INTEGRATION.md"
if architecture_path.exists():
    architecture = architecture_path.read_text(encoding="utf-8")
    require("models/worlds/{WORLD_ID}/" in architecture, "Integration architecture must use canonical GAMA model path")
    require("03_DU_LIEU_KHOA_HOC_GIS/" in architecture and "01_RAW/{WORLD_ID}/" in architecture, "Integration architecture must use canonical GIS path")
    require("05_XR_WEB_TICH_HOP/" in architecture and "06_INTEGRATION_GATEWAY/" in architecture, "Integration architecture must use canonical Gateway path")
    for obsolete in ["01_GAMA/worlds/{WORLD_ID}/", "03_GIS_SCIENTIFIC_DATA/worlds/", "05_XR_WEB_INTEGRATION/integration-gateway/"]:
        require(obsolete not in architecture, f"Obsolete non-canonical path remains in integration architecture: {obsolete}")
checks.append("Integration architecture canonical paths")

convention_path = T005 / "T005_Repository_Convention.md"
if convention_path.exists():
    body = convention_path.read_text(encoding="utf-8")
    for name in [
        "T005_Repository_Structure_Specification.md",
        "T005_Folder_Ownership_Matrix.md",
        "T005_Naming_Version_Policy.md",
        "T005_Acceptance_Checklist.md",
        "Asset Bible",
    ] + templates:
        require(name in body, f"Convention does not index {name}")
checks.append("Convention index")

# Validate relative Markdown links in all T005 Markdown files. Generated DOCX/PDF
# are intentionally not linked until the main-branch publishing workflow creates them.
link_re = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
markdown_files = list(T005.rglob("*.md"))
checked_links = 0
for md in markdown_files:
    text = md.read_text(encoding="utf-8")
    for match in link_re.finditer(text):
        destination = match.group(1).strip().split()[0].strip("<>")
        if not destination or re.match(r"^(?:https?://|mailto:|#)", destination, re.I):
            continue
        destination = destination.split("#", 1)[0].split("?", 1)[0]
        if not destination:
            continue
        target = (md.parent / destination).resolve()
        try:
            target.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"Link escapes repository: {md.relative_to(ROOT)} -> {destination}")
            continue
        checked_links += 1
        require(target.exists(), f"Broken Markdown link: {md.relative_to(ROOT)} -> {destination}")
checks.append(f"{checked_links} internal Markdown links across {len(markdown_files)} Markdown files")

# Draw.io is XML; malformed diagrams should fail validation.
diagram = T005 / "T005_Repository_Map.drawio"
if diagram.exists():
    try:
        root = ET.parse(diagram).getroot()
        require(root.tag == "mxfile", "Draw.io root element must be <mxfile>")
    except ET.ParseError as exc:
        errors.append(f"Invalid Draw.io XML: {exc}")
else:
    errors.append("Missing Draw.io repository map")
checks.append("Draw.io XML parse")

# Ensure project ignore rules are scoped and Unity GUID metadata remains trackable.
gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8") if (ROOT / ".gitignore").exists() else ""
attributes = (ROOT / ".gitattributes").read_text(encoding="utf-8") if (ROOT / ".gitattributes").exists() else ""
require("/07_NOI_DUNG_THUC_THI/02_UNITY/" in gitignore, "Unity ignore rules must be scoped to canonical Unity project")
require("*.meta" not in gitignore, "Unity .meta files must not be globally ignored")
require("*.gaml text" in attributes, ".gitattributes must classify GAML as text")
require("*.meta text" in attributes, ".gitattributes must preserve Unity metadata as text")
require("*.gpkg binary" in attributes, ".gitattributes must classify GeoPackage as binary")
require("*.xlsx binary" in attributes, ".gitattributes must classify XLSX registries as binary")
checks.append("Scoped ignore and text/binary attributes")

# Asset Bible registry must distinguish inventory metadata from production binaries.
asset_registry = ROOT / "05_QUAN_LY_DU_AN" / "02_DANH_MUC_ASSET" / "README.md"
if asset_registry.exists():
    registry_text = asset_registry.read_text(encoding="utf-8")
    for fragment in ["THE_INFINITE_EARTH_ASSET_BIBLE_REDESIGNED.xlsx", "978 Asset ID", "AST-0001", "Canon", "Đề xuất mở rộng", "01_SOURCE", "02_EXPORT", "06_ANIMATION"]:
        require(fragment in registry_text, f"Asset Bible registry missing required detail: {fragment}")
checks.append("Asset Bible registry, Asset ID and production path mapping")

# Smoke-test that a task template can be copied without modifying the source template.
task_template = T005 / "templates" / "README_TASK.md"
if task_template.exists():
    with tempfile.TemporaryDirectory() as temp_dir:
        copied = Path(temp_dir) / "T999" / "README.md"
        copied.parent.mkdir(parents=True)
        shutil.copy2(task_template, copied)
        require(copied.is_file() and copied.read_text(encoding="utf-8").startswith("# Txxx"),
                "Task template copy smoke test failed")
checks.append("Task-template copy smoke test")

if errors:
    print("T005 STRUCTURE VALIDATION: FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("T005 STRUCTURE VALIDATION: PASS")
for item in checks:
    print(f"- {item}")
print(f"- {len(WORLDS)} world IDs checked")
