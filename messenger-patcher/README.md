# Messenger Patcher 1.0.1

Create a patched APK from the reviewed Messenger 500 original on your Android device. No root or computer is needed for patching. Source code is maintained in the private `leeorichi/MessengerPatcher` repository.

1. Download the original Messenger `500.1.0.71.108` arm64-v8a, 360–480dpi APK from Archive.
2. Open Messenger Patcher and choose that APK.
3. Select the local calling upgrade-policy bypass, version identity spoof and Facebook permission fix.
4. Create the patched APK, then save, share or install it through Android.
5. Test calling, new-message notifications and reactions after installation.

Only the original APK with SHA-256 `10c75726630aaa22bd3c242e20da00a0da3a56263098a9955c8e83ff90eeca96` is supported in this release. Other APK variants and versions are rejected instead of guessed.

The default reported version is `590.0.0.61.199`; the implementation remains Messenger 500. Remote calling compatibility can change independently of this tool.

Settings contains Vietnamese/English, light/dark/system themes, signing-key backup/import and an update check. Files and signing keys are processed on the device. No private key is bundled in the APK.

Use the same signing identity for subsequent patched APKs. A newly generated key cannot update an app signed by Meta or by a different key. If you already have a patched Messenger, import the key that signed it to keep installing updates over it. Back up encrypted message history and keep recovery credentials before uninstalling Messenger.

App updates use `https://raw.githubusercontent.com/leeorichi/app-store/main/messenger-patcher/version.json`.
