# Algebra 1 Four-Week — Email Composer: Auto-save Only, No Manual Save Button

Date: December 14, 2026. Scope: Email Progress Reports interface only.

## Teacher request
Remove the redundant **Save Private Notes** button from the selection/action row now that optional personal messages are automatically saved. Keep Clear All Notes, Select All, Clear Selection, success and unsaved warnings, and automatic saving intact.

## Changes
- Remove only the Save Private Notes button and its now-orphaned click handler from the live December 14 composer override in `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js`.
- Existing 800ms debounced private autosave and queued writes are unchanged. Automatic saving still stores whole-class message, per-student optional messages and selected-student inclusion flags in the private local draft.
- Update save feedback to say automatic saving occurs, without referring to the removed button. A save failure remains visibly marked as **SAVE FAILED** and retains changes in memory; making another edit schedules a retry. Preview and JSON generation still require a successful save before proceeding. Browser close/reload warnings continue while edits remain unsaved or a save is pending/failed.
- Clear All Notes retains the teacher-confirmed all-student scope (including recipients unchecked for export); it clears optional personal messages only, never class message, selections, grades or previously sent emails.
- Update both synthetic JS regression suites to verify autosave behavior rather than calling the removed button. No external email, Apps Script, Python, grading, student roster, or private data changes.

## Source verification
Mirrored Google Drive source checked after the prior Clear All Notes/Warnings transfer. Exact preimages:
- portfolio/fourweek_me_reporting.js SHA256: 6f019d7e642b446d83b5b2afbdd847e13b6c32c2648590d166257001b70b9a10
- app/tests/test_email_sender_controls_20261214.js SHA256: 21cf1a165b9dfeb2f8745563e315014d54e15b8982a6af0fa9ac22892dc30bc4
- app/tests/test_fourweek_email_composer_selection_and_preview_20261214.js SHA256: 7f411072f602bdd86130ab1a539289455ddaa450f7a9214edb8b1fc8d0eff2b2

Transfer schema is `curriculum_transfer/3`, with strict REPLACE preimage hashes and approved `algebra1_fourweek_tool` / `maps_memories` roots. SHA mismatch must fail closed and be rebased. Apply locally only; no Git actions.

## QA and teacher smoke test
`node --check` passes for all three revised JS files. Both synthetic suites pass: auto-save writes after notes/selection change, persistence of class note/selection, safe all-notes clear cancel/confirm, save error warning and next-edit retry, browser leave warning, preview link isolation, and no send calls.
After local-only installation, refresh Email Progress Reports. Confirm there is no Save Private Notes button and that changes produce the unsaved state before moving to Saved privately without manual action. Test Clear All Notes **Cancel**, not Confirm, to preserve real notes. No new JSON export or live send is needed for this UI test.
