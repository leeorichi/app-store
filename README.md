# Leeorichi App Store & OTA Hub 📱💻🚀

Personal Multi-Platform App Showcase, Direct Distribution & Over-The-Air (OTA) Serverless Hub (Android & macOS).

Hosted globally via **Cloudflare Pages**.

The Android Appstore and web Archive read `archive-apk/index.json` from raw GitHub. Add an `.apk` to `archive-apk/` and push it; GitHub Actions extracts its app name, package, version, minimum Android version, size and icon. APK files in this folder are tracked with Git LFS. No catalog edit or app rebuild is needed for later additions.

## 🌐 Live Web Showcase
👉 **Official Domain:** **[https://leeorichi.pages.dev/](https://leeorichi.pages.dev/)**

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
│   ├── LeeorichiAppStore-v1.6.1.apk     # Versioned APK
│   ├── LeeorichiAppStore-latest.apk     # Latest APK permanent link
│   └── icon.svg                         # Synced Vector Icon
├── archive-apk/                         # APKs listed directly in the Android client's Archive tab
│   ├── index.json                        # Generated list read by Android and web
│   ├── icons/                            # Generated PNG icons from APKs
│   └── *.apk                             # Add files here; APKs use Git LFS
├── reelcast/                            # Project 1: ReelCast (Android & Android TV)
│   ├── version.json                     # OTA Update API endpoint for ReelCast
│   ├── ReelCast-v1.3.1.apk              # Versioned APK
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
- **Catalog Endpoint:** `https://raw.githubusercontent.com/leeorichi/app-store/main/apps.json`
- **Version Endpoint:** `https://raw.githubusercontent.com/leeorichi/app-store/main/appstore/version.json`
- **Latest APK Download:** `https://raw.githubusercontent.com/leeorichi/app-store/main/appstore/LeeorichiAppStore-latest.apk`

### 1. ReelCast (Android & Android TV)
- **Version Endpoint:** `https://leeorichi.pages.dev/reelcast/version.json`
- **Latest APK Download:** `https://leeorichi.pages.dev/reelcast/ReelCast-latest.apk`

### 2. Sync Clipboard (Android & macOS)
- **Version Endpoint:** `https://leeorichi.pages.dev/sync-clipboard/version.json`
- **Latest APK Download:** `https://leeorichi.pages.dev/sync-clipboard/SyncClipboard-latest.apk`
- **macOS Universal App:** `https://leeorichi.pages.dev/sync-clipboard/SyncClipboard-macOS-universal.zip`

### 3. MacTools (macOS 13+)
- **Showcase Link:** `https://leeorichi.pages.dev/#mactools`
- **Version Endpoint:** `https://leeorichi.pages.dev/mactools/version.json`
- **Latest App Download (ZIP):** `https://leeorichi.pages.dev/mactools/MacTools-latest.zip`
- **Universal App (M-Series & Intel):** `https://leeorichi.pages.dev/mactools/MacTools-v1.1.1-macOS-universal.zip`

### 4. TiYo2mp3 (Android)
- **Version Endpoint:** `https://leeorichi.pages.dev/tiyo2mp3/version.json`
- **Latest APK Download:** `https://leeorichi.pages.dev/tiyo2mp3/TiYo2mp3-latest.apk`

### 5. TV Dimmer (Android TV)
- **Showcase Link:** `https://leeorichi.pages.dev/#tvdimmer`
- **Version Endpoint:** `https://leeorichi.pages.dev/tvdimmer/version.json`
- **Latest APK Download:** `https://leeorichi.pages.dev/tvdimmer/TvDimmer-latest.apk`

---

## 📱 Apps Overview

| App Name | Platform | Version | Showcase Link | Download |
| :--- | :--- | :--- | :--- | :--- |
| **Leeorichi Appstore** | Android / TV | `v1.6.1` | [#leeorichi-appstore](https://leeorichi.pages.dev/#leeorichi-appstore) | [Tải APK](https://raw.githubusercontent.com/leeorichi/app-store/main/appstore/LeeorichiAppStore-latest.apk) |
| **ReelCast** | Android / TV | `v1.3.1` | [#reelcast](https://leeorichi.pages.dev/#reelcast) | [Tải APK](https://leeorichi.pages.dev/reelcast/ReelCast-latest.apk) |
| **TiYo2mp3** | Android | `v1.0.4` | [#tiyo2mp3](https://leeorichi.pages.dev/#tiyo2mp3) | [Tải APK](https://leeorichi.pages.dev/tiyo2mp3/TiYo2mp3-latest.apk) |
| **Sync Clipboard** | Android / macOS / Web | `v1.0.3` | [#sync-clipboard](https://leeorichi.pages.dev/#sync-clipboard) | [Tải APK](https://leeorichi.pages.dev/sync-clipboard/SyncClipboard-latest.apk) • [Tải macOS](https://leeorichi.pages.dev/sync-clipboard/SyncClipboard-macOS-universal.zip) |
| **MacTools** | macOS Universal | `v1.1.1` | [#mactools](https://leeorichi.pages.dev/#mactools) | [Tải macOS ZIP](https://leeorichi.pages.dev/mactools/MacTools-latest.zip) |
| **TV Dimmer** | Android TV | `v1.5` | [#tvdimmer](https://leeorichi.pages.dev/#tvdimmer) | [Tải APK](https://leeorichi.pages.dev/tvdimmer/TvDimmer-latest.apk) |
| **GitSync** | Android | `v1.1.0` | [#gitsync](https://leeorichi.pages.dev/#gitsync) | [Tải APK](https://raw.githubusercontent.com/leeorichi/app-store/main/gitsync/GitSync-latest.apk) |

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

## Messenger Patcher

Messenger Patcher 1.0.1 is available in the catalog for Android 9 and later. It patches the exact verified Messenger 500 original APK on the device, supports a local signing identity with encrypted backup/import, and publishes an APK plus JSON report. Source lives in the private `leeorichi/MessengerPatcher` repository.

`archive-apk/Messenger-500-Fixed-reports-590.apk` is the previously tested fixed Messenger build: actual codebase 500, reported version 590. It uses a custom signing certificate and is distinct from Meta's original APKs. Optional display labels live in `archive-apk/labels.json`; ordinary uploaded APKs still get their metadata automatically.
