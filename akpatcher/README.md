# AKPatcher 1.0.5

Adds the pinned Messenger 579 E3 recovery profile alongside selectable E2 and existing Messenger 500 options. E3 uses the same six owned helper classes and manifest components as the title-only E3 test: private per-account unread count/pending notice state, a visible silent foreground recovery service, and non-exported boot/package-replaced recovery. The service status is title-only, with no body or subtext. All original Messenger methods and real579 identity/native payloads are preserved by the579 recipes.

Generated APKs use the user's own private signing key. Backup that key for future updates; an independently signed output cannot update an installation using another certificate. The app's credentials, key material and patch reports remain private. Public artifacts use `Download/leeorichi/AKPatcher/build` for generated APKs and `/download` for external downloads. Owned legacy outputs are migrated safely.

Only the reviewed original 500/579 APK hashes are supported. Full semantic fixture tests pass for500/E2/E3. The initial standalone E3 had a controlled process restart and new-message trial on a Realme; the current title-only build and this AKPatcher release have no new device/overnight validation while ADB is off. System/user force-stop restrictions remain respected.
