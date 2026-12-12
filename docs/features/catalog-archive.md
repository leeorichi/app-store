<!-- study-mode: true -->

## Catalog and releases

apps.json and per-app version.json provide metadata to website and Android clients. Use raw.githubusercontent.com/leeorichi/app-store/refs/heads/main/ URLs, unique versioned downloads and SHA-256. Keep current/immediate previous/latest artifacts for normal apps.

## Archive

archive-apk/index.json and labels describe favorite APKs; icons are package-named. Git LFS payloads use media.githubusercontent.com downloads. Preserve user favorites, E2/N9 rollback builds and unrelated entries. Every entry should carry the real APK SHA, not the hash of an LFS pointer. Archive updates do not require rebuilding Android AppStore.

## Runtime states

Archive refresh handles loading, failed refresh, stale cached data and valid empty arrays. Never claim fresh data after a failed request. Client reuse requires access to the stored file and exact trusted server checksum. Public Archive APKs are retained after install; temporary ordinary installers are a separate client cleanup concern.

## Release review

Reviewed for AppStore 1.6.8, NoticeFix 1.1.3 and ReelCast 1.3.5 on 2026-12-12; see [release details](releases-2026-12-12.md). Favorite Archive entries were not modified.
