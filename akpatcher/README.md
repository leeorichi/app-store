# AKPatcher

Patch supported original Messenger 500 or 579 APKs on your Android phone. Download the current app from [Leeorichi AppStore](https://leeorichi.cv/#akpatcher).

## Create a patched APK

1. Select a supported original APK from your phone.
2. Choose the calling upgrade-policy patch, version identity or Facebook permission fix. For Messenger 579, turn on **Notification watcher** to add N14 message alerts. Keep it off if Facebook already provides your message notifications. E3 and E2 are also available.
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

## Version 1.0.8

Messenger 579 can use the three original patches with or without a notification watcher. When enabled, the watcher initially selects N14. Turn off sender names for E3 or turn off automatic recovery for E2.
