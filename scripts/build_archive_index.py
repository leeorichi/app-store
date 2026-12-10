#!/usr/bin/env python3
"""Build the lightweight Archive catalog from files in archive-apk/."""

import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "archive-apk"
OUTPUT = ARCHIVE / "index.json"
MEDIA_BASE = "https://media.githubusercontent.com/media/leeorichi/app-store/main/archive-apk/"


def apk_size(path: Path) -> int:
    with path.open("rb") as apk:
        header = apk.read(512)
    if header.startswith(b"version https://git-lfs.github.com/spec/v1\n"):
        match = re.search(rb"(?m)^size (\d+)$", header)
        if match:
            return int(match.group(1))
    return path.stat().st_size


files = []
for apk in sorted(ARCHIVE.glob("*.apk"), key=lambda path: path.name.casefold()):
    files.append(
        {
            "name": apk.name,
            "path": f"archive-apk/{apk.name}",
            "type": "file",
            "size": apk_size(apk),
            "download_url": MEDIA_BASE + quote(apk.name, safe=""),
        }
    )

OUTPUT.write_text(json.dumps(files, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
