# AKPatcher 1.1.0 — AK Patches Manager

Generic APK verification, signed copies, local created-file cleanup, and GitHub Archive upload/delete management. Choose an APK to load matching operations from [`patches/index.json`](../patches/index.json). The catalog matches package, version and optional SHA-256; it cannot execute scripts or downloaded code.

- Package: `com.leeorichi.akpatcher`. Install separately from the old `com.leeorichi.messengerpatcher` package. Export/import the old signing key before removing the old app if you need it.
- Output: `Downloads/AKPatches-Manager`. Delete a created APK and its local report from the Files tab, with confirmation.
- Archive: configure your own GitHub folder and encrypted PAT. Upload APK metadata/icons or select remote files to delete. One icon per package. Remote deletion updates index/labels and keeps shared icons; it does not purge Git history or LFS objects.
- Optional Shizuku profile manager, key backup/import, 9 palettes plus System, including the four aMD palettes.
- Built-ins: verify the APK and create a copy signed with your key. Manifest, DEX, permissions, package and version stay unchanged. Differently signed APKs cannot update an installed app. Version-gate bypass profiles are not included in this release.
- OTA: `https://raw.githubusercontent.com/leeorichi/app-store/main/akpatcher/version.json`.
