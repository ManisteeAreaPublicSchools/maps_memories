# Algebra 1 Four-Week — Email Split Workspace and Mastery Summary

Date: December 15, 2026
Status: Teacher-installable, synthetic and viewport QA passed; not installed or used for live delivery yet.

## Teacher-approved scope
- Rename the Portfolio's Current Mastery navigation and title to **Mastery Summary**. Preserve the existing Python mastery calculation, evidence history, and all scoring semantics.
- Make Email Progress Reports a dedicated two-pane workspace, like Review & Refresh: controls (class message, jump-to-student, selected recipients, clear all notes, automatic-save status, guardian/support BCC confirmations, teacher review, Generate Email Sender JSON, Open Google Email Sender, and Preview) on the left. Right pane independently scrolls through student progress cards. The left pane scrolls independently on short viewports, never clips controls. On narrow displays the layout stacks safely.
- Show seven active Four-Week goals initially; optional checkbox reveals historical inactive Chapter 1/2 goals. Each card shows LG, the *number of questions reached* from approved evidence, **Now**, and **Recent progress**, plus a separate **Latest report** note reflecting the existing latest-assessment / baseline comparison. These are different measures and must not be conflated.
- Place student optional personal message as a collapsible row under the same blue table heading within that student's card. Saved nonempty messages open by default. Keep automatic saving, unsaved/failure warnings, selection safeguards, and clear-all confirmation.
- The future email HTML and text body reflect the seven active goals, question count, mastery, and recent progress. Previous emails/records are not resent or modified. JSON export remains an explicit action; opening this page never sends mail. Existing Google Email Sender URL and package protocol remain unchanged.
- No bank, score, historical evidence, or teacher approval edits. No new student/private data is carried in this transfer.

## Data semantics
- Items reached and recent trend are derived from the same approved Python numeric report data and reportable-assessment ordering as Mastery Summary (including the 0–5/N exclusion and first-eight/rolling-eight policy). No independent JS scoring engine is added.
- Recent progress compares the last two reportable assessments; the existing Latest report field reflects the latest-assessment/baseline report change. Both labels remain visible when applicable.

## Files and safe install
Curriculum Transfer schema 3, local only, seven exact-SHA guarded replacements and two creates. Expected 9 actions, 0 failed.

Replace:
- Algebra1_FourWeek_Tool/portfolio/index.html
- Algebra1_FourWeek_Tool/portfolio/portfolio.js
- Algebra1_FourWeek_Tool/portfolio/fourweek_me.js
- Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js
- Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.css
- Algebra1_FourWeek_Tool/app/fourweek_email_compose.py
- Algebra1_FourWeek_Tool/app/test_fourweek_email_compose.py

Create:
- Algebra1_FourWeek_Tool/app/tests/test_email_split_workspace_20261215.js
- maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_EMAIL_SPLIT_WORKSPACE_MASTERY_SUMMARY_HANDOFF_20261215.md

## QA
- JavaScript syntax and three UI suites passed, including split layout, seven/historical toggle, autosave, privacy, all/clear selection, preview link behavior, zero-sends on page opening, and recipient review safeguards.
- Five targeted Python model and email content tests passed, including comparison against actual Mastery Summary computation and preview/private export.
- Synthetic headless Chrome visual QA passed at 1680x900, 1365x768, 960x760. Desktop document itself does not scroll; left and right panes independently scroll.
- Teacher smoke check: install with Apply Curriculum Transfers - Local Only, click the existing Algebra 1 Dock icon once (backend Python changed), then hard-refresh Portfolio. Verify Mastery Summary and dedicated Email Progress Reports left/right layout, seven active goals, item counts, recent vs latest distinction, expandable notes, and preview. Do not load or send a previously sent historical package.

## December 15 transfer-path correction
The original package failed safe preflight because the existing Python test is installed at
`Algebra1_FourWeek_Tool/app/test_fourweek_email_compose.py`, not at `app/tests/`.
This replacement transfer corrects that one path (including its payload location) and retains
the same byte-verified Python test contents, the same other seven payloads, and all nine actions.
No application files were applied by the failed attempt. This package was re-tested
against the real app-folder path without inventing a file inside `app/tests`.
