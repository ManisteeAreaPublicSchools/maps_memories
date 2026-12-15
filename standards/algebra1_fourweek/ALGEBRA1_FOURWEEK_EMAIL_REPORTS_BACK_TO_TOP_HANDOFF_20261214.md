# Algebra 1 Four-Week — Email Progress Reports Back to Top

Date: December 14, 2026. Local-only source transfer; no Google Apps Script changes, no sends, no grade changes.

## Teacher request

Add a visible **Back to Top** button in the unused upper-right area of the bottom email action controls (right of the verified guardians/support staff BCC row), for navigation through 78 individual student reports.

## UI behavior and preserved safeguards

- The button is positioned at the right of the BCC choices; responsive layout wraps when the browser is narrow.
- On click, smoothly scroll to `#fwComposeTopAnchor` at the top of the Email Progress Reports composer. The target is programmatically focusable for keyboard navigation.
- No API requests, saved-note modifications, checkbox changes, review-attestation clearing, report generation, email sending, or permission changes occur on navigation.
- Existing three-across lower row (Generate Email Sender JSON / Open Google Email Sender / Preview Selected Student Email) stays intact.
- Automatic private saving, clear-all confirmation, missing-selection validation, and private-student handling remain intact. The manual Save Private Notes button stays removed.
- Older email/reporting functions and backend remain untouched.

## Source authority

Read latest installed mirrored files from Google Drive on December 14, after the automatic-save-only transfer; exact SHA-256 before replacement:
- `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js`: `2d8c978afc0d0656fe7347611b02a91417d88b5da689581850e3508389d4bfbf`
- `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.css`: `38360f60aefa5f045031115f118d7d02b10fbb570565dae86ece1b09e5f023c0`
- `Algebra1_FourWeek_Tool/app/tests/test_email_sender_controls_20261214.js`: `18f2f40951230c39682043aef69024141d26d295c75815afbe9dde4532096cac`
- `Algebra1_FourWeek_Tool/app/tests/test_fourweek_email_composer_selection_and_preview_20261214.js`: `92589b6b8e9d0b2e8ef6a7bf3e998c906fd8d2a89def48c3842ffa4d44bab711`

The installer must reject any SHA mismatch; do not force-overwrite.

## Tests

- `node --check` on modified JavaScript and test files.
- `node app/tests/test_email_sender_controls_20261214.js` passes: placement, smooth scrolling, no API calls, recipient/review preservation, autosave warnings, clear-all confirmation, sender/preview controls, and no mail sends.
- `node app/tests/test_fourweek_email_composer_selection_and_preview_20261214.js` passes.
- Manifest checked against a simulated local workspace with preimage SHA verification; all replacement and creation hashes matched. No Git action.

## Installation

Apply one schema-3 GitHub Transfer ZIP using the existing Curriculum Transfer - Local Only helper. Expected 5 actions, 0 failed; refresh Chrome to see the new button at the bottom controls. No Dock launcher restart or Apps Script deployment is required.
