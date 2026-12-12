<!-- study-mode: true -->
# Leeorichi App Store & OTA Hub 📱💻🚀

Personal Multi-Platform App Showcase, Direct Distribution & Over-The-Air (OTA) Serverless Hub (Android & macOS).

Hosted on **GitHub Pages** at [leeorichi.cv](https://leeorichi.cv/), using a lightweight prebuilt site snapshot. Release binaries remain on GitHub.

The Android Appstore and web Archive read `archive-apk/index.json` from raw GitHub. Use AKPatcher → Archive to choose a signed APK and publish it. AKPatcher reads its app name, package, version, minimum Android version, size and icon, then commits the APK and index together. Automatic GitHub index builds are disabled. Uploading a bare APK through the GitHub website alone no longer updates the index. APK files in this folder are tracked with Git LFS. No catalog edit or app rebuild is needed for later additions.

## 🌐 Live Web Showcase
👉 **Official Domain:** **[https://leeorichi.cv/](https://leeorichi.cv/)**

---

## 📂 Repository Structure

```text
app-store/
├── index.html                           # Showcase Landing Page & Mini App Store
├── style.css                            # Modern Glassmorphic Dark UI
├── favicon.svg                          # Synced Brand Logo (Web & Appstore)
├── apps.json                            # Dynamic Catalog API for Leeorichi Appstore
├── appstore/                            # Official Android Appstore Client
│   ├── version.json                     # Self-OTA Endpoint for Leeorichi Appstore
│   ├── LeeorichiAppStore-v1.6.8.apk     # Versioned APK
│   ├── LeeorichiAppStore-latest.apk     # Latest APK permanent link
│   └── icon.svg                         # Synced Vector Icon
├── archive-apk/                         # APKs listed directly in the Android client's Archive tab
│   ├── index.json                        # Generated list read by Android and web
│   ├── icons/                            # Generated PNG icons from APKs
│   └── *.apk                             # Add files here; APKs use Git LFS
├── reelcast/                            # Project 1: ReelCast (Android & Android TV)
│   ├── version.json                     # OTA Update API endpoint for ReelCast
│   ├── ReelCast-v1.3.5.apk              # Versioned APK
│   ├── ReelCast-latest.apk              # Latest APK permanent link
│   └── icon.svg                         # Vector Icon
├── sync-clipboard/                      # Project 2: Sync Clipboard (E2EE) (Android & macOS)
│   ├── version.json                     # OTA Update API endpoint for Sync Clipboard
│   ├── SyncClipboard-v1.0.3.apk         # Versioned APK
│   ├── SyncClipboard-latest.apk         # Latest APK permanent link
│   ├── SyncClipboard-macOS-universal.zip# macOS Universal App
│   └── icon.svg                         # Vector Icon
├── mactools/                            # Project 3: MacTools (macOS Menu Bar System Monitor)
│   ├── version.json                     # OTA Update API endpoint for MacTools
│   ├── MacTools-v1.1.1-macOS-universal.zip # Versioned Universal Binary Release
│   ├── MacTools-latest.zip              # Latest ZIP permanent link
│   ├── MacTools-macOS-universal.zip     # Universal Binary permanent alias
│   └── icon.svg                         # Vector Icon
├── tiyo2mp3/                            # Project 4: TiYo2mp3 (Android Media Downloader)
│   ├── version.json                     # OTA Update API endpoint for TiYo2mp3
│   ├── TiYo2mp3-v1.0.4.apk              # Versioned APK
│   ├── TiYo2mp3-latest.apk              # Latest APK permanent link
│   └── icon.svg                         # Vector Icon
└── tvdimmer/                            # Project 5: TV Dimmer (Android TV Overlay & HUD)
    ├── version.json                     # OTA Update API endpoint for TV Dimmer
    ├── TvDimmer-v1.5.apk                # Versioned APK
    ├── TvDimmer-latest.apk              # Latest APK permanent link
    └── icon.svg                         # Vector Icon
```

---

## 📡 OTA Endpoints

### 0. Leeorichi Appstore (Android & Android TV)
- **Catalog Endpoint:** `https://raw.githubusercontent.com/leeorichi/app-store/refs/heads/main/apps.json`
- **Version Endpoint:** `https://raw.githubusercontent.com/leeorichi/app-store/refs/heads/main/appstore/version.json`
- **Latest APK Download:** `https://raw.githubusercontent.com/leeorichi/app-store/refs/heads/main/appstore/LeeorichiAppStore-latest.apk`

### 1. ReelCast (Android & Android TV)
- **Version Endpoint:** `https://leeorichi.cv/reelcast/version.json`
- **Latest APK Download:** `https://leeorichi.cv/reelcast/ReelCast-latest.apk`

### 2. Sync Clipboard (Android & macOS)
- **Version Endpoint:** `https://leeorichi.cv/sync-clipboard/version.json`
- **Latest APK Download:** `https://leeorichi.cv/sync-clipboard/SyncClipboard-latest.apk`
- **macOS Universal App:** `https://leeorichi.cv/sync-clipboard/SyncClipboard-macOS-universal.zip`

### 3. MacTools (macOS 13+)
- **Showcase Link:** `https://leeorichi.cv/#mactools`
- **Version Endpoint:** `https://leeorichi.cv/mactools/version.json`
- **Latest App Download (ZIP):** `https://leeorichi.cv/mactools/MacTools-latest.zip`
- **Universal App (M-Series & Intel):** `https://leeorichi.cv/mactools/MacTools-v1.1.1-macOS-universal.zip`

### 4. TiYo2mp3 (Android)
- **Version Endpoint:** `https://leeorichi.cv/tiyo2mp3/version.json`
- **Latest APK Download:** `https://leeorichi.cv/tiyo2mp3/TiYo2mp3-latest.apk`

### 5. TV Dimmer (Android TV)
- **Showcase Link:** `https://leeorichi.cv/#tvdimmer`
- **Version Endpoint:** `https://leeorichi.cv/tvdimmer/version.json`
- **Latest APK Download:** `https://leeorichi.cv/tvdimmer/TvDimmer-latest.apk`

---

## 📱 Apps Overview

| App Name | Platform | Version | Showcase Link | Download |
| :--- | :--- | :--- | :--- | :--- |
| **Leeorichi Appstore** | Android / TV | `v1.6.3` | [#leeorichi-appstore](https://leeorichi.cv/#leeorichi-appstore) | [Tải APK](https://raw.githubusercontent.com/leeorichi/app-store/refs/heads/main/appstore/LeeorichiAppStore-latest.apk) |
| **ReelCast** | Android / TV | `v1.3.1` | [#reelcast](https://leeorichi.cv/#reelcast) | [Tải APK](https://leeorichi.cv/reelcast/ReelCast-latest.apk) |
| **TiYo2mp3** | Android | `v1.0.4` | [#tiyo2mp3](https://leeorichi.cv/#tiyo2mp3) | [Tải APK](https://leeorichi.cv/tiyo2mp3/TiYo2mp3-latest.apk) |
| **Sync Clipboard** | Android / macOS / Web | `v1.0.3` | [#sync-clipboard](https://leeorichi.cv/#sync-clipboard) | [Tải APK](https://leeorichi.cv/sync-clipboard/SyncClipboard-latest.apk) • [Tải macOS](https://leeorichi.cv/sync-clipboard/SyncClipboard-macOS-universal.zip) |
| **MacTools** | macOS Universal | `v1.1.1` | [#mactools](https://leeorichi.cv/#mactools) | [Tải macOS ZIP](https://leeorichi.cv/mactools/MacTools-latest.zip) |
| **TV Dimmer** | Android TV | `v1.5` | [#tvdimmer](https://leeorichi.cv/#tvdimmer) | [Tải APK](https://leeorichi.cv/tvdimmer/TvDimmer-latest.apk) |
| **GitSync** | Android | `v1.1.0` | [#gitsync](https://leeorichi.cv/#gitsync) | [Tải APK](https://raw.githubusercontent.com/leeorichi/app-store/refs/heads/main/gitsync/GitSync-latest.apk) |

---

## 🚀 How to Add a New App / Release

1. **New Release for an Existing App (e.g. MacTools):**
   - Build universal `.app` bundle and zip into `mactools/MacTools-vX.Y.Z-macOS-universal.zip` and `mactools/MacTools-latest.zip`.
   - Update `mactools/version.json` with new `versionCode`, `versionName`, and `changelog`.
   - Commit & push:
     ```bash
     git add .
     git commit -m "release(mactools): update to vX.Y.Z"
     git push origin main
     ```

2. **Add a Brand New App:**
   - Create a new directory, e.g. `myapp/`.
   - Add `version.json`, release binaries (`.apk` or `.zip`), and `icon.svg`.
   - Add the app entry to `apps.json` (for Leeorichi Appstore) and add an App Card inside `index.html`.
   - Commit & push.

## AKPatcher

AKPatcher 1.1.0 has been withdrawn from public distribution. Generic APK tools are maintained on a separate private development branch `codex/general-apk-tools`, with standalone application ID `com.leeorichi.apktools`; no replacement APK is published in this update.

`archive-apk/Messenger-500-Fixed-reports-590.apk` is the previously tested fixed Messenger build: actual codebase 500, reported version 590. It uses a custom signing certificate and is distinct from Meta's original APKs. Optional display labels live in `archive-apk/labels.json`; AKPatcher generates metadata during confirmed uploads; the script remains available for manual recovery.

Primary web domain: `https://leeorichi.cv/`, configured in GitHub Pages with HTTPS enforcement. APKs, catalog and OTA metadata remain accessible through GitHub raw URLs.

## Lightweight local web publishing

Run `python3 scripts/build_site.py` locally, then commit `site/` together with source changes. GitHub Pages uses the deploy-only `deploy-site.yml`; no website/APK compilation runs in the Pages job. Cloudflare Pages reads `pages_build_output_dir = ./site` from `wrangler.jsonc`. The snapshot contains no APKs, ZIPs or other release binaries. Download links point directly to GitHub raw/media URLs, avoiding Cloudflare's per-asset size limit.

The parallel site for havanlong.cv is maintained in `leeorichi/appstore-domain-alias`. Run `python3 scripts/sync_site_mirror.py /path/to/mirror-checkout`, then commit/push that checkout to publish the same snapshot. Each GitHub Pages site has its own CNAME. Neither domain redirects to the other.

Archive changes do not require a website deployment. The web reads the GitHub index with a fresh URL when Archive opens, when focus returns and every 15 seconds while visible; the Refresh button forces a reload. Android AppStore 1.6.3 similarly reloads on resume and polls while Archive is visible. A failed request retains the most recent successful cache, rather than silently resurrecting an older bundled list.

AKPatcher 1.1.0 distribution has been withdrawn. Generic APK tooling continues separately on private branch `codex/general-apk-tools`; no replacement or forced downgrade is delivered by this website change.
