#!/usr/bin/env python3
"""Prepare static Pages assets locally; release binaries stay on GitHub downloads."""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "site"
SKIP = {".git", ".github", ".wrangler", "site", "scripts", "node_modules", "build", "__pycache__"}
EXTENSIONS = {".html", ".css", ".js", ".json", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".ico", ".woff", ".woff2", ".ttf", ".wasm", ".webmanifest", ".txt", ".mp3", ".ogg"}
SPECIAL = {"CNAME", "_headers", "_redirects", ".nojekyll"}
MAX_FILE = 24 * 1024 * 1024

def build():
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()
    files = []
    for source in ROOT.rglob("*"):
        rel = source.relative_to(ROOT)
        if any(part in SKIP for part in rel.parts) or source.is_symlink() or not source.is_file():
            continue
        if source.suffix.lower() not in EXTENSIONS and source.name not in SPECIAL:
            continue
        if source.stat().st_size > MAX_FILE:
            raise SystemExit(f"Static asset too large for Pages: {rel}")
        destination = OUTPUT / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        files.append({"path": str(rel), "bytes": source.stat().st_size})
    (OUTPUT / ".nojekyll").touch()
    report = {"files": len(files), "bytes": sum(f["bytes"] for f in files), "largestBytes": max((f["bytes"] for f in files), default=0), "releaseBinariesIncluded": False}
    (OUTPUT / "site-build.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))

if __name__ == "__main__":
    build()
