<!-- study-mode: true -->

## Leeorichi AppStore Web: design system

The existing responsive bilingual card catalog is the visual source of truth (index.html and its style tokens). Preserve search/platform filters, version/size/OS labels, readable action rows, modal keyboard dismissal and application icon parity. Archive cards are rendered from live metadata with textContent for untrusted names/descriptions. Keep old useful states and avoid decorative UI changes during metadata-only releases.

## States and accessibility

Use the shipped resources as the visual source of truth. Preserve loading, empty, ready, error and permission-denied states. Controls require meaningful labels and visible keyboard/TV focus where supported. Do not represent an unverified action as successful. Keep launcher and AppStore icons consistent.

## Release maintenance

Update this file, WORKFLOW.md and feature documents at every upstore. This documentation retrofit changes no Android binary, package ID, signer or existing user data. No screenshots were captured for this pass.
