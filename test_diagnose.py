import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("diagnose.py").resolve()

class Checkup(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "my site"
        self.pages = self.root / "src/pages"
        self.pages.mkdir(parents=True)
        (self.pages / "index.astro").write_text("hello")
        (self.root / "package.json").write_text(json.dumps({
            "dependencies": {"astro": "7"},
            "scripts": {"build": "astro build", "prebuild": "touch unwanted"}}))
        (self.root / "package-lock.json").touch()
        (self.root / ".env").write_text("PRIVATE=neverprintthis")

    def run_check(self, code, phrase, host="pages", root=None):
        before = {p:p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(root or self.root),
                                 "--host", host], cwd=self.root, text=True, capture_output=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        self.assertIn(phrase, result.stdout)
        self.assertNotIn("neverprintthis", result.stdout + result.stderr)
        self.assertEqual(before, {p:p.read_bytes() for p in self.root.rglob("*") if p.is_file()})

    def test_download(self):
        self.run_check(0, "Normal for a download")

    def test_parent(self):
        self.run_check(2, "my site", root=self.root.parent)

    def test_wrong_case(self):
        (self.pages / "index.astro").rename(self.pages / "Index.astro")
        self.run_check(1, "Capitalization")

    def test_missing(self):
        (self.pages / "index.astro").unlink()
        self.run_check(1, "No standard index")

    def test_empty_dist(self):
        (self.root / "dist").mkdir()
        self.run_check(1, "without index.html")

    def test_worker(self):
        (self.root / "wrangler.toml").write_text('[assets]\ndirectory = "./public"')
        self.run_check(1, "differs from dist", "worker")

    def test_server(self):
        (self.root / "astro.config.mjs").write_text("export default {output:'server'}")
        self.run_check(1, "Keep your current settings")

    def test_malformed(self):
        (self.root / "package.json").write_text("{neverprintthis")
        self.run_check(2, "line 1")

    def test_custom_commands(self):
        for command in ('echo "astro build"', 'astro build --outDir public-site'):
            manifest = self.root / "package.json"
            data = json.loads(manifest.read_text())
            data["scripts"]["build"] = command
            manifest.write_text(json.dumps(data))
            self.run_check(1, "Custom build script")

    def test_starter(self):
        self.run_check(0, "point at dist", "worker", SCRIPT.parent / "site")
