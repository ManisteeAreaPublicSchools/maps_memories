# Algebra 1 Four-Week — December 11 test, private email editor and Help Guide

Date: 2026-12-14. This handoff documents changes in the accompanying Curriculum Transfer (schema 3). Do **not** treat transfer preparation as evidence of installation, approval, grade import, PDF publication, or email delivery.

## Settled teacher decisions

- All active students on ONE scrollable email-composition page. A dropdown jumps/scrolls to a student; there is no Next Student pager.
- The class-wide message is edited once at the top. Every student has the exact, two-column, current **LG | NOW | CHANGE** summary, with shaded name/period/date header, then an optional individual note UNDER the table on the teacher editing page. Notes save privately without changing student evidence.
- The final email has **student name → individual note first when present → class-wide message without headings → permanent existing private Google Drive folder link → same two-column LG table → Practice Builder link**. No PDF attachment. Do not display the editor-only names "Whole-Class Message" or "Personal Message" in the sent body.
- The M&E approved-score records and existing report `fourweek_progress_report._goal_table_values` remain authoritative. Email does not recalculate grades or translate R/Y/G. Distinguish not active, Too Soon, first score, up, down, same, and not reassessed.
- Private folders and permissions stay in the teacher's existing Drive. Teacher verifies and supplies stable folder URLs; do not invent IDs or modify sharing automatically. Teacher must also supply a verified accessible HTTPS Practice Builder URL. Never use a teacher-local `127.0.0.1` URL in an email.
- Preserve old transport-only ZIP sender as a separate legacy path; the new Four-Week email exports **`cpm-portfolio-email-batch/2`** JSON and the existing Google Apps Script project gets an ADDITIVE JSON-only sender interface. Teacher-only test, recipient review, no silent sending, preflight digest, explicit typed live-send confirmation, send-log duplicate protection, student `To` and verified guardians/support `BCC` remain mandatory.
- The approved three-page Progress Portfolio remains unchanged by this transfer. Legacy November 20 student papers remain unpublished.

## Implemented code

- `Algebra1_FourWeek_Tool/app/fourweek_email_compose.py`: current native mastery values and verified contact rows; read-only live grade model; all-student private message/link drafts with revision guard; safe HTML and text preview; fail-closed JSON export for selected students only.
- `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js` and `.css`: continuous student editor, shaded LG tables, dropdown jump, per-student notes/links and selection, class note, private autosave, preview, and JSON export; TEST Help Guide action.
- `Algebra1_FourWeek_Tool/app/fourweek_help_guide.py`: teacher-initiated Documents TEST-only practice HTML and teacher keys. Read the **32 most recent approved M&E question positions**, average numeric 0–5 scores per LG excluding N and held, select the lowest four goals (or fewer), with stable LG ties; select five distinct teacher-approved *Practice-only* families per goal with answers/solutions from installed banks; include short hint and ASK prompt. Teacher-only key files are outside student test folders. No fictional diagnostic statements.
- `Algebra1_FourWeek_Tool/app/server.py`: only narrow local API routes for email-model/preview/save/export and teacher-confirmed TEST Practice generation.
- `maps_memories/Tools/portfolio_email_delivery/Code.gs` and `Index.html`: additive JSON-only Google Sender section, with the existing PDF ZIP sender preserved in a collapsible legacy section.

## Current test-only limitation: Help Guide, practice and PDF

The first verified practice deliverable is printable **HTML with locally staged MathJax**, not a finalized or automatically appended two-page Practice PDF. The Python three-page Progress Portfolio and standalone/duplex report generators are unchanged. Pages 4–5 of the original `Algebra1_Portfolio_v13_QuickChecks_And_LG_Snapshot_Page3_Mockup.pdf` are a **design historical sample**, with superseded worked examples; do NOT copy its fictional examples as student assignments. Test the printable HTML and inspect the real approved-bank problems and answer keys, and only then print approved Practice pages to PDF (or later implement the finalized two-page PDF renderer). Do not label practice automatically complete or published.

The test writer saves to the existing **`~/Documents/Algebra1_Portfolio_Refresh_TEST/`**. Within that root:

- `<Last_First_StudentID>/practice/Algebra1_Personalized_Help_Guide_TEST.html`: student-only printable HTML. Its MathJax script is referenced from `TEST/_shared/tex-mml-svg.js`. A standalone HTML copy **without** the shared asset may render math incorrectly. Prefer teacher-reviewed print/save-as-PDF for any eventual student-folder copy.
- `_TEACHER_KEYS_PRIVATE/<StudentID>_Help_Guide_TEACHER_KEY_PRIVATE.html`: **NEVER** copy to any student folder; answer/solution disclosure risk.
- `HELP_GUIDE_TEST_MANIFEST_PRIVATE.json` and `_shared/`: technical manifest/assets, not student deliverables. Never bulk copy the complete TEST directory.
- The existing annotation/report TEST staging remains independent of this new practice generator. Nothing in this transfer grades December 11 by itself.

## December 11 dry run — safe sequence

1. Install via Curriculum Transfer alias **`algebra1_fourweek_tool`** and **`maps_memories`**, verify transfer success and restart the Four-Week Tool server.
2. Grade December 11 authentic Quick Check from its scan/AI Request and original source mapping, review 0–5/N question scores, confirm teacher approval in the existing M&E process. N is for blank/missing; unreadable attempted work is for teacher review, not automatic N. The test must not fabricate a graded December 11 session.
3. Run **Review and Refresh** for the approved December 11 assessment in **TEST mode**. Inspect student assignment identity, annotated paper, and three-page Progress Portfolio; verify report eligibility and exact scores. No live Drive writes.
4. In **Email Progress Reports**, inspect all active LG tables, enter one class message and optional student notes; verify every student folder's permanent sharing URL and recipient access and the HTTPS Practice Builder URL. `Generate Email Sender JSON` refuses unsafe links or missing verified identity; no email is sent by export.
5. Click **Build Help Guides · Documents TEST only**. Inspect student MathJax HTML practice, priority selections, and separately stored teacher keys for selected students. Actual printed practice pages may need manual Print to PDF and further page-layout approval.
6. BEFORE any copying, match each generated student folder by **stable student ID, official name, class period, and assessment date**, ensure annotated output is approved, PDF opens, and all intended materials are student-facing only. Manually copy *only vetted student PDFs* and selected approved practice PDFs (if any) into that student's **existing** Google Drive Desktop–synced folder. Do **not** copy/rename the whole TEST tree, teacher keys, source scans containing other students, manifests, or send JSON. Do not overwrite unrelated files or change sharing. **November 20 work must not be published.** If a mismatch occurs, stop that student's copy.
7. Verify the copied files are visible only to authorized student/guardian/support recipients and that each stable folder URL works. Then, in the separately deployed Google Sender (same project, updated Code.gs/Index.html), upload teacher's current Four-Week JSON, review exact To/BCC rows, send **test to teacher**, verify HTML and links, and only later explicitly approve live delivery. No automatic sends/Google Drive writes here.

## Validation status

- New Python module syntax and JS/Code.gs script syntax verified.
- New synthetic Python tests: 8 passed (grade/status authority, exact email order, JSON, N/held, URL and optimistic-lock guards, bank source filters).
- Synthetic actual Documents TEST generation for two students: verified student practice HTML and segregated private answer keys and local MathJax relative URLs.
- Synthetic browser check: all student cards simultaneously, jump dropdown, note editor, saved drafts, folder confirmation, preview passed.
- Google Apps Script transport synthetic mock: invalid identity and content blocked, hash verified, teacher-only test, explicit simulated live send with BCC, and duplicate-send guard passed. **No real email was sent.**
- Other existing current-report tests: 18/21 passed in local sandbox, three stale tests use older mocked report renderer APIs; **no changes to report renderer in this transfer**. Do not claim 21/21 or use the failure as a reason to alter grading/report design.
- Final live Mac install, December 11 source evidence, student Drive permissions, and Apps Script version update are NOT testable in the synthetic sandbox and remain teacher-verified.

## Next after teacher test

Fix any issue found in authentic December 11 assessment processing, finalize actual two-page Practice Guide PDF rendering, verify permissioned Google Drive publication, compare approved email body with actual student table, and authorize real sends only after teacher preview. No Git commit/push/sync performed by assistant.
