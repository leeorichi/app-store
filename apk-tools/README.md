# APK Tools

Standalone Android app: `com.leeorichi.apktools`. It installs separately from AKPatcher and does not replace it. Verify APK signatures, create signed copies, manage created files with compact actions, upload/delete APKs in a GitHub Archive, and use optional Shizuku profile tools. Includes System and aMD themes.

Available operations are matched by package, version and optional SHA-256 from `catalog.json`. Only built-in reviewed handlers run; the catalog contains no executable scripts or downloaded code. The current release supports verification and signing copies while preserving application payloads. It does not contain Messenger version-gate bypass profiles.

Outputs: `Downloads/APK-Tools`. GitHub Archive URL and PAT start blank. PAT is encrypted on the device. APK signing keys can be backed up/imported as password-protected .p12 files. Different signing keys cannot update each other's installed apps.

OTA metadata: `https://raw.githubusercontent.com/leeorichi/app-store/main/apk-tools/version.json`.
