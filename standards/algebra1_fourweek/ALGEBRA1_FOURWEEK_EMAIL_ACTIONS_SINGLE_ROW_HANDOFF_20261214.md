# Algebra 1 Four-Week Email Progress Reports — single action row

Date: 2026-12-14. Status: local-only UI transfer. No live send is triggered by this update.

## Teacher request and change

Keep these three existing controls **on one horizontal row** in the Email Progress Reports sticky footer: (1) Generate Email Sender JSON, (2) Open Google Email Sender, (3) Preview Selected Student Email. Avoid the previous flex-wrap where each action fell onto its own line. Preserve selection counts, private notes, confirmed recipients, BCC options, email content, generated JSON, external sender link, and preview behavior.

## Implementation

- One semantic `fw-compose-action-row` groups the three unchanged controls and gives them equal-width CSS grid columns on desktop screens. The long button labels can wrap *within* their buttons rather than moving the buttons onto new rows. On narrow/mobile screen widths (<=760px), the three controls stack for legibility.
- The existing live, accessible `fwComposeExportFeedback` remains associated with Generate Email Sender JSON by `aria-describedby`, but moves **below** the action row, so validation text cannot push the other two buttons down.
- No business logic or event handlers were altered. No Python, grading, rosters, addresses, assessment banks, approvals, or Apps Script were touched.
- Prior experimental Help Guide entry remains absent from the Email Progress Reports interface; the backend is preserved. The exact teacher-supplied HTTPS Google Email Sender deployment URL remains unchanged.

## Source/checksum authority

Live Google Drive mirror inspected after the preceding button-placement transfer:

- `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js`: SHA-256 `2388d124546c4f6b6e72762fb9f245922633332b69197a2ac88487fb936a6b80`.
- `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.css`: SHA-256 `d28bb4468a5c9a2f969e3e90e76f63893b128ffbfb70d428a324bca4ea5b9afb`.
- `Algebra1_FourWeek_Tool/app/tests/test_email_sender_controls_20261214.js`: SHA-256 `d642e41b71d7104333029dd5333e5903fb66ca8b6c65f8df60308bcf3c676ad4`.

Transfer uses schema `curriculum_transfer/3`, exact expected hashes for replacements, and approved `algebra1_fourweek_tool` / `maps_memories` roots. Mismatch must fail closed and be rebased; do not force-apply.

## Verification

`node --check` passes for revised JavaScript and tests. The complete synthetic Email Sender controls regression suite passes, confirming all three controls exist within one action row in the correct order, the feedback is outside and below, desktop CSS has three columns, and narrow-window fallback is defined. The existing preview/selection regression suite also passes. Transfer simulation uses the actual local-only installer with identical preimage files and verifies post-apply hashes. No emails were sent.

### Teacher smoke test

1. Apply this ZIP through `Apply Curriculum Transfers - Local Only.command`. Expect 4 actions, `Post-apply verification: PASS`, 0 failed, no Git activity.
2. Refresh Algebra 1 Portfolio > Email Progress Reports in Chrome. At a normal desktop window width, the three controls should appear in one horizontal row in the order requested.
3. Confirm the recipient-review guidance is directly below the row. Open Google Email Sender to check the new tab only; do not send another historical 78-student batch. Preview Selected Student Email should still work as before.

No additional file deliveries beyond this single transfer are required.
