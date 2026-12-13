# AKPatcher

Patch supported original Messenger 500 or 579 APKs on your Android phone. Download the current app from [Leeorichi AppStore](https://leeorichi.cv/#akpatcher).

## Create a patched APK

1. Select a supported original APK from your phone.
2. Choose a patch option. N14 is the recommended Messenger 579 option; Messenger 500 and the earlier E3/E2 options remain available.
3. Start patching, then open Files to install, share or upload the result.

N14 provides custom new-message notifications, sender names when available, alerts while another chat is open and a separate silent watcher status. If the sender cannot be identified, the notification uses a generic title. Android notification-channel settings still control sound and banners.

## Find generated files

Patched APKs are saved under `Download/leeorichi/AKPatcher/build/`. External downloads use the sibling `download/` folder. Use Files to review or delete outputs you no longer need.

## Keep your signing key

Export a signing-key backup from Settings before removing or replacing your patching app. A future APK needs the matching signing key to update an existing patched installation. A different key can produce a signature conflict. Keep key backups and passwords somewhere private; do not upload them to Archive.

## Upload to your GitHub Archive

In Settings, enter your own Archive folder URL and a GitHub token with the required repository permissions. In Archive, select a generated or local APK, review its information and upload it. You can also review and delete unwanted Archive files. Keep the token private and never include it in an APK description or release note.

## Updates

Tap the version badge or update check in Settings. See [update behavior](../docs/USAGE.md) for optional and required updates.

## N14 overnight-tested release

AKPatcher 1.0.7 keeps the same N14 recipe confirmed to deliver notifications overnight in user testing. Sender names remain best effort, with a generic fallback and separate silent watcher status. Existing Messenger 500, E3 and E2 options remain available. The Archive now lists this accepted APK as Messenger 579 N14; battery usage and other-device compatibility have not been established.
