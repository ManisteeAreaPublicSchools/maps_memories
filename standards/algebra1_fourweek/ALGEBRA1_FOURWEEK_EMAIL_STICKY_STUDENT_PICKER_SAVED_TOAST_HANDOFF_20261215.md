# Algebra 1 Four-Week: email sticky student picker + transient saved notification

Date: December 15, 2026
Status: Teacher-installable, not deployed until the teacher applies this ZIP.

## Teacher request and interpretation
Keep the **Jump to student** control pinned at the top of the right-side student progress pane while scrolling through 78 students. The Whole-Class Message editor stays in the separate left-side controls. Remove the redundant left-pane "Prepare Algebra 1 Emails" heading. Replace the prominent persistent green saved banner with a small transient green saved notification that disappears after 3 seconds.

## UX details
- The student jump picker is moved (not duplicated) into a sticky right-pane toolbar next to Student Progress and Show inactive goals. The toolbar remains visible during independent scrolling; jump targets have a scroll-margin so student headings are not obscured.
- Keep the Whole-Class Message input available in the left panel. The student selector continues to be the preview selection source; no change to draft/export logic, row selection, or BCC safeguards.
- After a successful private save or on initial load, a lightweight green toast appears for 3 seconds, displaying the count of stored optional personal messages, then disappears. The old permanent green banner is hidden.
- **UNSAVED CHANGES** remains visibly persistent during pending writes; **SAVE FAILED** remains visibly persistent until successful retry. Browser-close guard still runs. These are never converted to short-lived success toasts.
- The small status line no longer repeats "Saved privately" indefinitely. No change to verified recipients, notes, grading/mastery, report data, old messages, or Apps Script.

## Files
Schema-3 local-only Curriculum Transfer: 3 exact SHA-guarded replacements, 2 creations. Expected total **5 actions**.

Replaces:
- Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js
- Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.css
- Algebra1_FourWeek_Tool/app/tests/test_email_sender_controls_20261214.js

Creates:
- Algebra1_FourWeek_Tool/app/tests/test_email_sticky_jump_toast_20261215.js
- maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_EMAIL_STICKY_STUDENT_PICKER_SAVED_TOAST_HANDOFF_20261215.md

## QA
- Node syntax check: passed.
- Existing three JS UI test suites: passed after updating obsolete saved-inline-banner assertion to the new transient toast behavior.
- Dedicated sticky/toast safety contract test: passed.
- Headless Chromium with synthetic-only records at 1680×900, 1365×768, and 960×760: sticky toolbar position remains constant during right-pane scroll; successful saved toast disappears after 3 seconds; editing shows unsaved warning and save returns to transient toast; no runtime exceptions.
- Actual schema-3 local installer isolated simulation: PASS with all 5 actions and exact installed bytes (see build validation).
- No student data shipped, no email sent, no Git action executed.

## Teacher smoke test
Install via Apply Curriculum Transfers - Local Only. Refresh Chrome using Command + Shift + R. Open Email Progress Reports and scroll the right student list; the jump selector should stay at the top. Whole-Class Message is in the left pane; the redundant "Prepare" heading is removed. Type a harmless draft edit, confirm UN SAVED CHANGES warning (spelled **UNSAVED CHANGES** in UI) remains while pending, then the green saved toast appears and disappears on its own. Avoid generating/sending previously delivered student emails.
