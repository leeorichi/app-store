# APK operation catalog

Edit `index.json` and publish it with the AppStore web repository. AKPatcher refreshes this catalog when an APK is selected or when Refresh is tapped. The app keeps a validated offline copy.

Each profile specifies `packageName` (exact package or `*`), optional `versionCodes` and `sha256`, and an operations list. Multiple matching profiles are merged. Current built-in operations are `verify_apk` and `resign_apk`. The catalog contains display metadata and compatibility rules only. Unknown operations are displayed as unavailable and require a reviewed app update; scripts, DEX files, arbitrary byte edits and executable download URLs are not executed.

The new package is `com.leeorichi.akpatcher`. Verification is selected by default. Signing a copy always requires an explicit selection. App payloads, package/version and permissions remain unchanged.
