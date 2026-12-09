"""The offline demo runs, needs no network or credentials, and shows every platform fitting its limit."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestDemo(unittest.TestCase):
    def test_demo_runs_offline_and_every_platform_fits(self):
        with tempfile.TemporaryDirectory() as home:
            env = dict(os.environ, SOCIALFORGE_HOME=home, CLAUDE_MARKETING_HOME=home, PYTHONDONTWRITEBYTECODE="1")
            p = subprocess.run([sys.executable, "-B", str(ROOT / "demo" / "run_demo.py")], capture_output=True,
                               text=True, encoding="utf-8", env=env, cwd=ROOT, timeout=120)
        self.assertEqual(p.returncode, 0, p.stderr)
        for platform in ("x", "linkedin", "instagram", "facebook", "tiktok"):
            self.assertIn(platform, p.stdout)
        self.assertNotIn(" NO ", p.stdout)
        self.assertIn("bio-link", p.stdout)


if __name__ == "__main__":
    unittest.main()
