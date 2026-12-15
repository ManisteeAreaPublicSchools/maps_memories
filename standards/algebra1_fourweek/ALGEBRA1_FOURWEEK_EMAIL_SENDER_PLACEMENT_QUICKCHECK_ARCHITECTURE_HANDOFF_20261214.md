# Algebra 1 Four-Week — Email Sender Button Placement & Quick Check Architecture

Date: 2026-12-14. Status: Curriculum Transfer Local Only candidate; live teacher verification pending.

## Teacher feedback & targeted decision

The teacher confirmed successful delivery of one new email through the deployed Apps Script sender (version 3.7). The previous interface amendment placed **Open Google Email Sender** beside an unrelated experimental **Build Practice Help Guides · TEST only** control, well above the actual export control. That was the wrong placement. The teacher expects the link beside **Generate Email Sender JSON**, in the same action area as recipient validation. The teacher also asked whether using Python for feature requests is excessive and how Quick Check question selection is implemented.

## Changes

1. In the final, authoritative December 14 email-composer override in `portfolio/fourweek_me_reporting.js`, remove only the *email-page* Help Guides button, its explanation, and its click handler. Retain `app/fourweek_help_guide.py`, its server route, approved banks, and all existing test files unchanged. The Help Guides experiment is unrelated to sending progress reports and need not clutter that page.
2. Move the existing exact teacher-provided Google Apps Script sender hyperlink into the **same** `fw-compose-export-group` as **Generate Email Sender JSON** and the adjacent recipient-feedback message. Preserve external `target="_blank"` and `rel="noopener noreferrer"`. Clicking it simply opens the sender; no JSON upload, mail send, or clipboard action occurs.
3. Keep the zero-selection validation text immediately following the JSON button. Preserve `Clear Selection`, private notes autosave, `I reviewed` attestation reset on selection/BCC edits, previews, and generation behavior.
4. No backend, grading, mastery, Quick Check selection policy, assessments, student contacts, or Google Apps Script files change.

## Quick Check Builder architectural assessment (inspection only)

Source inspected: `Algebra1_FourWeek_Tool/app/fourweek_quickcheck.py` and `Algebra1_FourWeek_Tool/portfolio/fourweek_quickcheck.js` (current Drive mirror). The teacher-selected LG has first-class-exposure Q1 Easy and Q2 Medium; Q3-Q4 address numeric evidence needs. On subsequent Quick Checks Q1-Q4 prioritize evidence needs; Q5-Q8 independently sample previously taught eligible LGs uniformly. Difficulty tiers use approved scored question history, with `N` and unapproved results excluded; source and repeated family/variant controls are implemented in Python. JavaScript handles teacher controls, review, and download. Python is justified for data validation, deterministic selection, and server-side state; simple UI placement and feedback are JavaScript-only. No need to add Python for interface-only tasks.

## Source identity, verification, and safety

The live mirrored `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js` was fetched from Drive ID `16WBfCQhNjnP1dPwfp0tdvnPId7NysJK2`, modified 2026-12-14T23:02:12Z. Its original SHA-256 is `4406a85e9157b6d9dd2abc806630e7821889351d7fed59990781771881769edd`. Install only when this exact installed source matches. This transfer uses `curriculum_transfer/3` with approved roots `algebra1_fourweek_tool` and `maps_memories`. No Git actions permitted. The original browser source continues to be mirrored; all unrelated code is preserved.

## Payload

- REPLACE: `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js`
- REPLACE: `Algebra1_FourWeek_Tool/app/tests/test_email_sender_controls_20261214.js` (updates existing synthetic browser assertions to the relocated Sender button)
- REPLACE: `Algebra1_FourWeek_Tool/app/tests/test_fourweek_email_composer_selection_and_preview_20261214.js` (adds the `dataset` property required by the already-shipped inline-feedback code, leaving the preview/selection checks intact)
- CREATE: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_EMAIL_SENDER_PLACEMENT_QUICKCHECK_ARCHITECTURE_HANDOFF_20261214.md`

## Teacher verification

1. Install by **Apply Curriculum Transfers - Local Only.command**. Expect **4 actions, 0 failures**, with post-apply verification PASS and no Git writes.
2. Refresh Portfolio > Email Progress Reports; scroll to bottom of the 78 student cards. Confirm **Open Google Email Sender** now appears beside **Generate Email Sender JSON**, with inline selection/review message nearby. The Help Guides control is absent from the email page.
3. The new button should open the existing CPM Tools Email Sender v3.7 in a new tab. It should not send or upload anything by itself.
4. With no students selected, JSON generation remains blocked visibly; no historical 78-student message resend. One-student email delivery was already tested separately and is not re-run by these synthetic tests.

## Automated QA

- Full replacement JavaScript passes `node --check`.
- Existing sender-control test updated to enforce link adjacency and absence of Help Guide control on Email Progress Reports, and passes with synthetic students.
- Previous clear-selection/preview-link regression test updated to support the existing DOM dataset semantics and passes without changing its verification logic.
- Native Curriculum Transfer Local Only helper applied all four actions into an isolated temporary workspace and verified all checksums. This did not interact with student accounts, production state, the live server, or Git.
