import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
SCRIPT = HERE / "dataset_lab.py"
FIXTURE = HERE / "fixtures" / "synthetic_points.csv"


class DatasetLabTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)

    def test_hash_and_verify(self):
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            manifest = temp / "manifest.json"
            result = self.run_cli("hash", "--file", FIXTURE, "--manifest", manifest)
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(manifest.read_text())
            self.assertEqual(len(payload["file"]["sha256"]), 64)
            verify = self.run_cli("verify", "--manifest", manifest)
            self.assertEqual(verify.returncode, 0, verify.stdout)

    def test_inspect_csv(self):
        result = self.run_cli("inspect", "--file", FIXTURE)
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["rows"], 4)
        self.assertIn("temperature_c", payload["numeric_summary"])

    def test_audit_never_auto_approves(self):
        manifest = HERE / "manifest.example.json"
        result = self.run_cli("audit", "--manifest", manifest)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["approval"], "NOT_APPROVED")

    def test_demo_simulation_outputs_frames(self):
        with tempfile.TemporaryDirectory() as temp:
            result = self.run_cli("simulate-demo", "--out", Path(temp) / "demo")
            self.assertEqual(result.returncode, 0, result.stderr)
            summary = json.loads((Path(temp) / "demo" / "simulation_summary.json").read_text())
            self.assertEqual(summary["classification"], "ILLUSTRATIVE_SYNTHETIC_NOT_SCIENTIFICALLY_CALIBRATED")
            self.assertTrue((Path(temp) / "demo" / "frames" / "frame_040.csv").exists())

    def test_exports(self):
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            gama = temp / "agents.csv"
            unity = temp / "points.json"
            self.assertEqual(self.run_cli("export-gama", "--input", FIXTURE, "--out", gama).returncode, 0)
            self.assertEqual(self.run_cli("export-unity", "--input", FIXTURE, "--out", unity).returncode, 0)
            self.assertEqual(len(list(csv.DictReader(gama.open()))), 4)
            self.assertEqual(len(json.loads(unity.read_text())["features"]), 4)


if __name__ == "__main__":
    unittest.main()
