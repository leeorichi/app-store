<!-- study-mode: true -->

## System responsibilities

Android source lives in private per-app repositories: LeeorichiAppStore, MessengerPatcher/AKPatcher, NoticeFix, ReelCast and existing legacy apps. The app-store artifact/catalog website repository is intentionally public. appstore-domain-alias is also public but now hosts a separate havanlong.cv landing/game linking to leeorichi.cv. Never overwrite it with an AppStore snapshot.

## Source, artifacts and metadata

Review source and preserve user changes; coordinate parallel work by repository/file ownership. Build/test locally, verify application ID/version/minSDK/signature/SHA, then push private source before publishing versioned APK/latest aliases and JSON. A docs-only retrofit changes no APK version. Keep secrets, signing stores/passwords, PATs, fixtures, local SDK properties and raw private device logs out of Git.

## Shared storage and download lifecycle

Authored/touched Android code uses Download/leeorichi/<app-name>/download for external files and build for app-generated files. Provision after first launch with scoped storage or appropriate legacy permission; private state stays private. Migrate only owned files. Existing legacy binaries may still use older locations: document this truth rather than claim a migration from docs alone. Require server SHA before trusting cached Archive APKs, retain favorite Archive copies, and clean ordinary installers only after confirmed success. Uninstall/cleanup requires explicit package/profile review and Android confirmation or authorized privilege.

## Data delivery

Clients read raw GitHub refs/heads/main catalogs/Archive/version JSON. Retain only validated last-good data for offline use; malformed responses cannot overwrite it. Metadata-only app additions/deletions do not require an Android rebuild. Archive hashes must be APK bytes or verified Git LFS object IDs, never pointer-file hashes.

## Upstore workflow

Update DESIGN_SYSTEM.md, WORKFLOW.md and main docs/features for every participating project. Run relevant tests/build/lint; preserve existing features and key identity. Publish normal artifacts with current+previous+latest retention, but do not prune the user's Archive favorites. Run scripts/build_site.py locally and verify site contains no APK/ZIP or oversize asset. Pages only deploys the prebuilt snapshot. Verify public JSON, downloaded hashes, live pages, successful deploy and actual repository visibility. Do not enable an automatic Archive index build without a separate request.

## Consent and reporting

Never auto-send messages, erase app data, uninstall a phone package, grant hidden privileges or pretend unavailable Settings destinations succeeded. Guard system/profile restrictions and offer an honest manual route. Report build/host checks separately from actual-device and overnight validation. End each upstore with the user's Vietnamese checklist: public web build/push/deploy, private Leeorichi AppStore source+APK, and each task app's private source+APK.

## Design documentation conventions

Use Study Mode metadata and flat level-two topics for design/workflow/feature documents. Link from each project workflow to this shared workflow. Record actual palette/resources, states, platform constraints and release changes; do not fabricate support. Read the user's canonical ~/.gemini/config/GEMINI.md preferences before changing workflow.
