import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "skills" / "repo-architecture-mindmap" / "scripts" / "analyze_repo_and_render.py"
TEMPLATE_SPEC = REPO_ROOT / "skills" / "repo-architecture-mindmap" / "templates" / "custom-mindmap-spec.json"

class TestRepoArchitectureMindmap(unittest.TestCase):
    def test_generates_5_md_docs_and_png_gif_mp4_from_spec(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "out"
            res = subprocess.run(
                [sys.executable, str(SCRIPT), "--spec", str(TEMPLATE_SPEC), "--output", str(out_dir)],
                capture_output=True, text=True, check=True
            )
            self.assertIn("SUCCESS: Generated 5 Markdown docs", res.stdout)
            for fname in [
                "00-INDEX.md",
                "01-ARCHITECTURE-OVERVIEW.md",
                "02-MODULE-CATALOG.md",
                "03-DEPENDENCY-AND-CALL-GRAPH.md",
                "04-CODE-REVIEW-AND-SECURITY-AUDIT.md",
                "architecture-mindmap.json",
            ]:
                p = out_dir / "docs" / fname
                self.assertTrue(p.exists() and p.stat().st_size > 0, f"Missing or empty {fname}")

            for vname in [
                "architecture_mindmap.png",
                "architecture_mindmap.gif",
                "architecture_mindmap.mp4",
            ]:
                vp = out_dir / "visuals" / vname
                self.assertTrue(vp.exists() and vp.stat().st_size > 1000, f"Missing or too small {vname}")

    def test_local_repo_scan(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "self_scan"
            subprocess.run(
                [sys.executable, str(SCRIPT), "--repo", str(REPO_ROOT / "skills"), "--output", str(out_dir)],
                capture_output=True, text=True, check=True
            )
            ir = json.loads((out_dir / "docs" / "architecture-mindmap.json").read_text(encoding="utf-8"))
            self.assertGreater(ir["total_files"], 0)
            self.assertGreater(ir["total_loc"], 0)


    def test_renders_all_five_excalidraw_uml_types(self):
        uml_script = REPO_ROOT / "skills" / "repo-architecture-mindmap" / "scripts" / "render_uml_excalidraw.py"
        cases = [
            ("sequence", REPO_ROOT / "examples" / "uml-showcase" / "sequence-activation" / "spec.json"),
            ("activity", REPO_ROOT / "examples" / "uml-showcase" / "activity-workflow" / "spec.json"),
            ("class",    REPO_ROOT / "examples" / "uml-showcase" / "class-diagram" / "spec.json"),
            ("state",    REPO_ROOT / "examples" / "uml-showcase" / "state-transition" / "spec.json"),
            ("erd",      REPO_ROOT / "examples" / "uml-showcase" / "erd-schema" / "spec.json"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for dtype, spec_path in cases:
                out_dir = Path(tmp) / dtype
                subprocess.run(
                    [sys.executable, str(uml_script), "--spec", str(spec_path), "--output", str(out_dir)],
                    capture_output=True, text=True, check=True
                )
                for ext in (".excalidraw", ".png", ".gif", ".mp4"):
                    p = out_dir / f"uml_{dtype}{ext}"
                    self.assertTrue(p.exists() and p.stat().st_size > 1000, f"Missing {p.name}")

if __name__ == "__main__":
    unittest.main()