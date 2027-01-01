import json
import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_live  # noqa: E402

SNAP = ROOT / "tests/fixtures/snapshot.json"
README = (ROOT / "README.md").read_text(encoding="utf-8")


class Live(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(SNAP.read_text())
        self.dir = Path(tempfile.mkdtemp())

    def draw(self):
        build_live.check(self.d)
        build_live.dashboard(self.d, self.dir)
        build_live.constellation(self.d, self.dir)
        return {p.name: p.read_text() for p in self.dir.glob("*.svg")}

    def test_values_reach_the_panels(self):
        out = self.draw()
        self.assertEqual(len(out), 4)
        self.assertIn("Public repositories: 12", out["dashboard.svg"])
        self.assertIn("61 contributions on 14 days", out["constellation.svg"])

    def test_hostile_or_odd_commit_text(self):
        for msg in ('"><script>x</script>&', "नमस्ते 🚀", "x" * 500, ""):
            self.d["commits"][0]["message"] = msg
            for svg in self.draw().values():
                self.assertNotIn("<script", svg)
                ET.fromstring(svg)

    def test_no_contributions(self):
        self.d["days"] = dict.fromkeys(self.d["days"], 0)
        self.d["total"] = 0
        self.assertEqual(build_live.status(self.d), "QUIET")
        self.draw()

    def test_unlisted_repository_is_refused(self):
        self.d["commits"][0]["repo"] = "some-other-repo"
        with self.assertRaises(AssertionError):
            build_live.check(self.d)

    def test_bad_data_is_refused(self):
        self.d["total"] += 1
        with self.assertRaises(AssertionError):
            build_live.check(self.d)


class Readme(unittest.TestCase):
    def test_local_images_exist_and_parse(self):
        refs = set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', README))
        self.assertTrue(refs)
        for r in refs:
            ET.parse(ROOT / r)
        self.assertEqual(refs, {str(p.relative_to(ROOT)) for p in (ROOT / "assets").rglob("*.svg")}, "unused or missing asset")

    def test_every_image_has_alt_text(self):
        for tag in re.findall(r"<img[^>]+>", README):
            self.assertRegex(tag, r'alt="[^"]{8,}"')

    def test_only_markup_github_keeps(self):
        self.assertNotRegex(README, r"<(script|style|iframe|object)|\sstyle=|\sclass=|\son\w+=")

    def test_assets_match_their_source(self):
        before = {p: p.read_bytes() for p in (ROOT / "assets").rglob("*.svg")}
        subprocess.run([sys.executable, str(ROOT / "scripts/build_static.py")], check=True, capture_output=True)
        changed = [p.name for p, b in before.items() if p.read_bytes() != b]
        self.assertFalse(changed, "run scripts/build_static.py and commit the result")


if __name__ == "__main__":
    unittest.main()
