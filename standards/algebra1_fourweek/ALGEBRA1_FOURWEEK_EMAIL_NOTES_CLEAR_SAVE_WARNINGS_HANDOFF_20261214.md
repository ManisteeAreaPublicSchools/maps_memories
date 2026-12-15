# Algebra 1 Four-Week — Optional Personal Messages: Clear All + Save Warnings

**Date:** 2026-12-14. **Status:** local-only install candidate; synthetic QA passed; teacher live smoke test pending.

## Teacher decision and meaning

The Email Progress Reports page includes a separate **Whole-Class Message** and one **Optional personal message for [student]** under each student's Learning Goal table. The existing **Save Private Notes** operation saves both message kinds **and** the selected-recipient filter together in the private local email composition draft. Notes are NOT 0–5/N mastery, grade annotations, or anything sent automatically. Empty optional messages mean no student-specific note.

Teacher requested a **Clear All Notes** button near Select All / Clear Selection / Save Private Notes; an obvious warning if message edits have not been saved; and a warning before clearing populated messages. Preserve previous delivery history and all other controls.

## Changes

1. Add **Clear All Notes** beside **Save Private Notes**. Its scope is ALL active students, including unchecked sender recipients, regardless of current selection. It clears ONLY student-specific optional personal-message text. It does not change the Whole-Class Message, recipient selections, grading, student links, approved evidence, or historical email.
2. Disable Clear All Notes if there are no populated optional personal messages. If populated, show an explicit native confirmation naming the count and full scope. Cancel leaves all values unchanged; confirm clears all currently visible textareas and draft values. The normal autosave then persists the new draft. Any previous 'I reviewed...' email attestation is invalidated on a message change or clear.
3. Add an accessible save-status line directly beneath the selection/notes controls. While edits are unsaved or a write is in progress, it displays a clear **UNSAVED CHANGES** warning and says automatic saving is running. After confirmed private save it reads **Saved privately** with the count of optional messages. If the local API save fails, it displays **SAVE FAILED** and tells the teacher to click Save Private Notes. A `beforeunload` guard warns when reloading/closing the browser if edits are unsaved, a save is in flight, or a save has failed; fully saved notes do not trigger the warning.
4. Preserve existing debounced auto-save and queued writes, with explicit pending-write tracking so a success notice is not shown while the save is in progress. Reentering the email view does not overwrite an unsaved draft when a local save fails. Explicit Save Private Notes continues to save the combined private draft.
5. Teacher reviewed content changes reset the export attestation; student selection and guardian/staff changes retain previous existing safeguards. Keep all three sender/preview actions side by side on desktop.

## Source/checksum authority

Read latest installed mirrored files through connected Google Drive **after** the December 14 single-action-row transfer, with the following exact SHA-256 preimages. A mismatch must fail closed and be rebased against the teacher's actual installed file; do not force-apply.

- `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js`: `79f6f379cf0115cdb75590a0a2657245f1085e30f82e8005b149bc994cd82b0e`
- `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.css`: `6f8a82b71a99a37ca4272ca10e0d768f47d9bcea1b9f6a958c665e338446897b`
- `Algebra1_FourWeek_Tool/app/tests/test_email_sender_controls_20261214.js`: `4af1dccc457df07f9efcd6f23d7d427984fd72e1e464201fa98ec23b0f12a510`

## Transfer

Schema `curriculum_transfer/3` with approved roots `algebra1_fourweek_tool` and `maps_memories`. Replace only the existing JS, CSS, and UI regression test. Create this handoff as a standards memory. Do not change Python, Google Apps Script sender, assessment banks, current mastery, attendance, student roster, or Drive links; no Git writes.

## QA

- `node --check` for modified JS and test files.
- Synthetic regression for Clear All Notes cancel/confirm, full-class scope including unselected students, preservation of whole-class message and selection, absence of automatic mail operations, unsaved warning, browser beforeunload, save failure/retry, reviewed attestation reset, and all existing recipient/preview functionality.
- Existing preview/selection regression suite is retained and passes unchanged.
- Isolated local-only transfer dry run against the exact installed preimage hashes; verified post-apply hashes and zero Git actions.

## Teacher smoke test

1. Apply via **Apply Curriculum Transfers - Local Only.command**. Expect 4 actions, post-apply PASS, 0 failed, no Git activity. Reload the page in Chrome.
2. Verify **Clear All Notes** alongside Save Private Notes. Add one optional personal message; the warning appears before autosave, then changes to saved. Save Private Notes works too.
3. With existing optional notes, click **Clear All Notes**, then **Cancel** first to verify no change. Only confirm if you actually want **every** optional student message erased—this is real draft data. Testing destructive confirmation may be accomplished safely by cancelling.
4. With unsaved changes, closing/reloading the tab displays browser warning; after save it does not. Do not send messages or regenerate the already-delivered 78-student batch for testing.
