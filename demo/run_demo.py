#!/usr/bin/env python3
"""Offline demo: adapt one source post for several platforms with scripts/adapt_copy.py.

    python demo/run_demo.py

No network, no credentials, no model calls, standard library only. It shows each platform's limit,
how long the adapted copy is, how the call to action is delivered (a direct link, or "link in bio"),
and where hashtags go. Nothing is written outside a throw-away temp folder.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ADAPT = ROOT / "scripts" / "adapt_copy.py"
SOURCE = (ROOT / "demo" / "source-post.txt").read_text(encoding="utf-8").strip()
PLATFORMS = ["x", "linkedin", "instagram", "facebook", "tiktok"]


def adapt(platform: str, env: dict) -> dict:
    proc = subprocess.run([sys.executable, "-B", str(ADAPT), "--text", SOURCE, "--platform", platform,
                           "--cta", "https://example.com/story"],
                          capture_output=True, text=True, encoding="utf-8", env=env, cwd=ROOT)
    return json.loads(proc.stdout)


def main() -> int:
    with tempfile.TemporaryDirectory() as home:
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", SOCIALFORGE_HOME=home, CLAUDE_MARKETING_HOME=home)
        print(f"Source post: {len(SOURCE)} characters\n")
        print(f"{'platform':<10} {'limit':>6} {'adapted':>8}  {'fits':<5} CTA delivered as")
        for platform in PLATFORMS:
            d = adapt(platform, env)
            print(f"{platform:<10} {d['char_limit']:>6} {d['post_char_count']:>8}  "
                  f"{'yes' if d['within_limit'] else 'NO':<5} {d.get('cta_mechanism')}"
                  + (f"  (hashtags: {d['hashtag_placement']})" if d.get("hashtags") else ""))
            if platform == "x":
                print(f"           x copy: {d['post_text'][:110]}...")
    print("\nThe full plugin adds brand-faithful image compositing, video, C2PA signing and a review gallery;"
          " this demo runs only the deterministic copy step.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
