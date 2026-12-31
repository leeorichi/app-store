#!/usr/bin/env python3
"""Prepare static Pages assets locally; release binaries stay on GitHub downloads."""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "site"
SKIP = {".git", ".github", ".wrangler", "site", "scripts", "node_modules", "build", "__pycache__"}
EXTENSIONS = {".html", ".css", ".js", ".json", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".ico", ".woff", ".woff2", ".ttf", ".wasm", ".webmanifest", ".txt", ".mp3", ".ogg"}
SPECIAL = {"CNAME", "_headers", "_redirects", ".nojekyll"}
MAX_FILE = 24 * 1024 * 1024
APP_CARD = re.compile(r'^[ \t]*<article id="([^"]+)" class="app-card"(?=[\s>]).*?</article>\n?', re.MULTILINE | re.DOTALL)

def build():
    catalog = json.loads((ROOT / "apps.json").read_text())
    deprecated_ids = {
        app["id"]
        for group in ("deprecatedApps", "deprecatedWebApps")
        for app in catalog.get(group, [])
    }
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
        if rel == Path("index.html"):
            html = source.read_text(encoding="utf-8")
            html = APP_CARD.sub(
                lambda card: "" if card[1] in deprecated_ids else card[0],
                html,
            )
            destination.write_text(html, encoding="utf-8")
        else:
            shutil.copy2(source, destination)
        files.append({"path": str(rel), "bytes": destination.stat().st_size})
    (OUTPUT / ".nojekyll").touch()
    report = {"files": len(files), "bytes": sum(f["bytes"] for f in files), "largestBytes": max((f["bytes"] for f in files), default=0), "releaseBinariesIncluded": False}
    (OUTPUT / "site-build.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))

if __name__ == "__main__":
    build()
