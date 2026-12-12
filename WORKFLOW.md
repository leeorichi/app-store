<!-- study-mode: true -->

## Leeorichi AppStore Web: source and release workflow

This source/release repository https://github.com/leeorichi/app-store is intentionally PUBLIC. Build the lightweight site/ locally via scripts/build_site.py; GitHub Pages deploys that snapshot only. Root APK/ZIP downloads remain on GitHub, never in Pages artifacts. The separate havanlong.cv landing must not be overwritten by mirror sync. Parent release work owns APKs/JSON; docs-only collaborators must not stage those files.

## Upstore checklist

Review actual source changes and update DESIGN_SYSTEM.md and docs/features. Run checks appropriate to code changes; documentation-only updates need link/structure verification, not an APK rebuild. For app releases verify package/version/signature/SHA, push private source, then publish versioned/latest artifacts and JSON in the public AppStore. Preserve the immediate previous release and favorite Archive APKs. Report device-test gaps honestly.

## Shared system rules

See https://github.com/leeorichi/app-store/blob/main/docs/SYSTEM_WORKFLOW.md. New authored Android work uses Download/leeorichi/<app-name>/download and build; sensitive data stays private. An app can provision shared folders only after first launch and required Android permissions. Documentation of an older implementation is not evidence that its storage has already migrated.
