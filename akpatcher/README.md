# AKPatcher 1.0.4

Supports the verified original Messenger 500.1.0.71.108 and 579.0.0.61.91 ARM64 APKs. Existing Messenger 500 options remain available. The 579 profile adds the E2 notification runtime: filtered mailbox events, a 60-second healthy fallback and a 15-second fallback when the listener is unavailable. Its actual 579 runtime identity is preserved; the installation version code matches the archived E2 build.

Package `com.leeorichi.akpatcher`, versionCode 6. Existing private signing keys, Files, Archive and themes are retained on update. Generated APKs use the user's signing key; retain a key backup for later updates. A different signing key cannot update an installed Messenger without uninstalling it.

E2 custom notifications have been observed on the test phone. Delivery immediately after process replacement remains under investigation; no battery or reliability guarantee is implied. Only the pinned original APK hashes are accepted.
