#!/usr/bin/env python3
"""Read APK metadata and render archive icons into a raw-GitHub catalog."""

import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from urllib.parse import quote

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "archive-apk"
ICONS = ARCHIVE / "icons"
MEDIA_BASE = "https://media.githubusercontent.com/media/leeorichi/app-store/main/archive-apk/"
RAW_BASE = "https://raw.githubusercontent.com/leeorichi/app-store/refs/heads/main/archive-apk/"


def find_aapt():
    explicit = os.environ.get("AAPT")
    if explicit:
        return explicit
    sdk = os.environ.get("ANDROID_HOME") or os.environ.get("ANDROID_SDK_ROOT") or str(Path.home() / "Library/Android/sdk")
    builds = sorted((Path(sdk) / "build-tools").glob("*/aapt"), reverse=True)
    return str(builds[0]) if builds else shutil.which("aapt")


AAPT = find_aapt()
if not AAPT:
    raise SystemExit("Android build-tools aapt is required")


def aapt(apk, *args):
    command = [AAPT, "dump", *args, str(apk)]
    if args[0] == "xmltree":
        command = [AAPT, "dump", "xmltree", str(apk), args[1]]
    return subprocess.run(command, check=True, capture_output=True, text=True, errors="replace").stdout


def value(text, key):
    match = re.search(rf"\b{key}='([^']*)'", text)
    return match.group(1) if match else ""


def resource_paths(text):
    result = {}
    pattern = r'resource (0x[0-9a-f]+)[^\n]*t=0x03[^\n]*\n\s+\(string8\) "([^"]+)"'
    for resource_id, path in re.findall(pattern, text):
        result.setdefault(resource_id, []).append(path)
    return result


def image_from_resource(apk, archive, paths, resource_id):
    candidates = paths.get(resource_id, [])
    pictures = []
    for path in candidates:
        if path.lower().endswith((".png", ".webp", ".jpg")):
            try:
                picture = Image.open(io.BytesIO(archive.read(path))).convert("RGBA")
                pictures.append(picture)
            except (KeyError, OSError):
                pass
    if pictures:
        return max(pictures, key=lambda picture: picture.width * picture.height)
    for path in candidates:
        if path.lower().endswith(".xml"):
            tree = aapt(apk, "xmltree", path)
            color = re.search(r"android:color[^\n]*0x([0-9a-fA-F]{8})", tree)
            if color:
                raw = color.group(1)
                rgba = tuple(int(raw[i:i + 2], 16) for i in (2, 4, 6, 0))
                return Image.new("RGBA", (256, 256), rgba)
    return None


def render_icon(apk, archive, icon_path, paths, destination):
    try:
        if icon_path.lower().endswith((".png", ".webp", ".jpg")):
            icon = Image.open(io.BytesIO(archive.read(icon_path))).convert("RGBA")
        else:
            tree = aapt(apk, "xmltree", icon_path)
            layers = {}
            for layer in ("background", "foreground"):
                found = re.search(rf"E: {layer}[^\n]*\n\s+A: android:drawable[^\n]*@(0x[0-9a-f]+)", tree)
                if found:
                    layers[layer] = image_from_resource(apk, archive, paths, found.group(1))
            foreground = layers.get("foreground")
            if foreground is None:
                return False
            background = layers.get("background")
            if background is None:
                background = Image.new("RGBA", foreground.size, "#ffffff")
            icon = Image.alpha_composite(background.resize(foreground.size), foreground)
        icon.thumbnail((256, 256), Image.Resampling.LANCZOS)
        icon.save(destination, "PNG", optimize=True)
        return True
    except (KeyError, OSError, subprocess.CalledProcessError):
        return False


def apk_size(path):
    with path.open("rb") as apk:
        header = apk.read(512)
    if header.startswith(b"version https://git-lfs.github.com/spec/v1\n"):
        match = re.search(rb"(?m)^size (\d+)$", header)
        if match:
            return int(match.group(1))
    return path.stat().st_size


ICONS.mkdir(exist_ok=True)
labels_path = ARCHIVE / "labels.json"
labels = json.loads(labels_path.read_text(encoding="utf-8")) if labels_path.exists() else {}
files = []
for apk in sorted(ARCHIVE.glob("*.apk"), key=lambda path: path.name.casefold()):
    package_name = ""
    version_name = ""
    version_code = 0
    app_name = apk.stem
    min_sdk = 0
    icon_url = ""
    try:
        with zipfile.ZipFile(apk) as archive:
            badge = aapt(apk, "badging")
            package_line = next((line for line in badge.splitlines() if line.startswith("package:")), "")
            application_line = next((line for line in badge.splitlines() if line.startswith("application:")), "")
            sdk_line = next((line for line in badge.splitlines() if line.startswith("sdkVersion:")), "")
            package_name = value(package_line, "name")
            version_name = value(package_line, "versionName")
            version_code = int(value(package_line, "versionCode") or 0)
            app_name = value(application_line, "label") or package_name or apk.stem
            min_sdk_match = re.search(r"'(\d+)'", sdk_line)
            min_sdk = int(min_sdk_match.group(1)) if min_sdk_match else 0
            icon_path = value(application_line, "icon")
            icon_name = (package_name if re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z][A-Za-z0-9_]*)+", package_name) else hashlib.sha256(apk.name.encode()).hexdigest()[:16]) + ".png"
            icon_file = ICONS / icon_name
            if (icon_path and render_icon(apk, archive, icon_path, resource_paths(aapt(apk, "--values", "resources")), icon_file)) or icon_file.is_file():
                icon_url = RAW_BASE + "icons/" + icon_name
            else:
                icon_file.unlink(missing_ok=True)
    except (zipfile.BadZipFile, subprocess.CalledProcessError, OSError, ValueError) as error:
        print(f"Could not read metadata for {apk.name}: {error}", file=sys.stderr)
    entry = {
            "name": apk.name,
            "path": f"archive-apk/{apk.name}",
            "type": "file",
            "size": apk_size(apk),
            "download_url": MEDIA_BASE + quote(apk.name, safe=""),
            "packageName": package_name,
            "appName": app_name,
            "versionCode": version_code,
            "versionName": version_name,
            "minSdkVersion": min_sdk,
            "iconUrl": icon_url,
    }
    for key in ("appName", "actualVersionName", "description", "patched"):
        if key in labels.get(apk.name, {}):
            entry[key] = labels[apk.name][key]
    files.append(entry)

used_icons = {Path(item["iconUrl"]).name for item in files if item["iconUrl"]}
for icon in ICONS.glob("*.png"):
    if icon.name not in used_icons:
        icon.unlink()

(ARCHIVE / "index.json").write_text(json.dumps(files, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
