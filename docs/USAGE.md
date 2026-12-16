<!-- study-mode: true -->

## How do I install an app?

Open [Leeorichi AppStore](https://leeorichi.cv/), select an app and download its APK. Open the downloaded file, allow installation from the downloading app when Android asks, and confirm installation. Install updates over the existing app when the package and signing key are compatible. A download alone does not install an app.

## How do I use the Android AppStore?

Browse or search for an app, then download and install it. Use Archive for saved APK releases. Refresh the list when an app or Archive item changes; when offline, the last successfully loaded list may be shown. With no saved list, connect to the network and refresh.

Downloads are stored under `Download/leeorichi/Leeorichi-AppStore/download/`. A matching existing Archive download can be reused without downloading it again. Archive copies are kept after installation. Android or the device's battery settings may interrupt a background download; reopen AppStore to inspect its status.

## How do app updates work?

Tap the current version badge or Check for update where available. Optional updates offer Later. A required update found while using an app can be postponed for that session; it becomes required when you open the app again. An update already required when opening the app must be installed before continuing. If downloading or installation fails, retry. Android still asks you to confirm installation.

## How do I use AKPatcher?

See the [AKPatcher guide](../akpatcher/README.md). Choose a supported original APK, select a patch option, create the patched APK and review it in Files. Keep a backup of your signing key if you want future patched APKs to update an existing installation.

## How do I use NoticeFix app cleanup?

Open App Manager to search installed apps in your Android profile. All apps is selected by default. Use User or System to narrow the list. In Notification apps, Add app can find installed user and system apps. Protected apps are read-only. NoticeFix creates and verifies an APK backup before removal. Review the selected package and confirm the operation. APK backups do not contain an app's account or private data.

Use Backups to review and restore a saved APK. Device or ROM restrictions can block removal of system apps. If removal fails, review the error; Disable instead is a separate action requiring confirmation. Use Logs to search actions and filter results. Privileged cleanup operations use the local Wireless debugging connection.

## Where are files saved?

Managed shared files use `Download/leeorichi/<app-name>/`: downloaded files use `download/`, and generated files use `build/`. For example, AKPatcher outputs use `Download/leeorichi/AKPatcher/build/` and NoticeFix APK backups use `Download/leeorichi/NoticeFix/build/backups/`. Existing files or destinations selected by you may remain in their original locations.

## What should I do about a signature conflict?

An APK signed with a different key cannot update an existing installation with the same package name. Use an APK signed with the matching key when possible. Removing an app can delete its data; save important data first. Do not remove another user's or profile's apps without reviewing which installation is affected.


## How do I protect Videos from being enabled again?

In NoticeFix Cleanup, find Videos (`com.heytap.yoli`) for user0 and enable Keep disabled after reviewing the confirmation. Keep local Wireless debugging connected. Status shows the last check; Android can delay scheduled background checks. Turn protection off before manually enabling or restoring Videos. This guard currently covers only this package and user.

## What if Android refuses removal?

After a compatible ROM-removal failure, NoticeFix offers Uninstall with Android for your explicit confirmation. The ROM can still refuse it. Eligible non-core apps can instead be disabled after backup and review; core and protected apps stay read-only. Existing verified APK backups are reused, with a sibling SHA-256 file for each APK.

## What does the TV APK-verification control change?

In NoticeFix Tools, Caffeine appears first. Review the TV/ADB APK-verification control before applying it with local Wireless debugging. It changes the device-wide package-verifier setting and reads the value back; Restore returns the original value. Reduced verification means you must check APK sources carefully. Some ROM or policy checks can remain active, so this does not guarantee every blocked APK will install.


## How do I use Remote ADB in NoticeFix?

Open the side menu → Remote ADB. Enable Network/Wireless debugging on the other Android device, connect both devices to the same Wi-Fi, then scan or enter its IPv4 address and connection port. For code pairing, use the separate pairing port and six-digit code shown on that device, then connect using its connection port. Legacy network debugging may ask you to approve NoticeFix's ADB key on the target. Overview pairs to this device. Remote ADB pairs separately to the selected target.

Verify the model, address and current Android user displayed above Terminal. A quick-command button fills the shell field and scrolls to it. Edit the command if needed, press Review & run, check the target and exact command, then confirm. Selecting a template alone does not run it. The disable-APK-verification template changes a device-wide package-verifier flag; other ROM/Play Protect restrictions can remain. Read its initial value before making manual changes if you need to restore it later. The remote template does not create the automatic restore point provided by the separate local Tools control.

Each terminal command uses its own non-interactive shell. Stop disconnects but does not undo an action already started on the target. Leaving Remote ADB disconnects; reconnect explicitly to use it again. Wi-Fi isolation, disabled debugging or an unavailable pairing/connection port can prevent connection.

## How do I pair NoticeFix and add the debugging tiles?

On Android 11 or newer, enable Developer options and Wireless debugging, then select Pair device in NoticeFix Overview. In Android Settings, choose Pair device with pairing code. When NoticeFix detects the pairing dialog, expand its notification and reply with the six-digit code. Use Enter code here with split screen if notifications are unavailable. If automatic connection fails, open Connect and enter the connection port from the main Wireless debugging screen. NoticeFix stores the last verified port. Disconnect pauses automatic reconnection until you tap Connect.

Add Developer options and Wireless debugging from Android Quick Settings edit mode. The tiles open the corresponding Settings pages. If your phone keeps Wireless debugging inside Developer options, open it from that page.

## How do I keep the screen on in other apps?

In NoticeFix Tools → Caffeine, tap Keep screen on in other apps and allow Display over other apps for NoticeFix. Choose a Caffeine duration as usual. Stop Caffeine from the notification, the tile or Tools when finished.
