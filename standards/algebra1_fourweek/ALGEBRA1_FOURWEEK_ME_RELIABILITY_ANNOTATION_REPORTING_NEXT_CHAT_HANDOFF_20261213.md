# Algebra 1 Four-Week — Mastery & Evidence repair, annotation, private Portfolio and weekly reporting: NEXT CHAT HANDOFF

**Captured:** Sunday, December 13, 2026, America/Detroit.  
**Current next phase:** Return to **Mastery & Evidence (M&E)** after the Four-Week bank and public Student Practice Builder work.  
**Companion prompt:** `ALGEBRA1_FOURWEEK_ME_RELIABILITY_ANNOTATION_REPORTING_NEW_CHAT_PROMPT_20261213.md`.  
**Delivery:** DOCUMENTATION ONLY; no application code, approved grade, bank record, student identity, private scanned paper, printed source map, Google Drive permission, email or live public site was altered by this handoff. Future repo code changes require one tested `curriculum_transfer/3` GitHub Transfer ZIP; teacher alone installs and uses GitHub Desktop.  
**Supersession:** Teacher's newest December 13 requests and the live Student Portfolio Visual Contract override older notes on priorities, designs, 0–5/N status and report layout. Older documents retain historical context and tasks but are NOT automatic permission to change settled workflows.

## 0. Read this completely before any M&E implementation

At the **start of the next chat**, perform a fresh, complete deep dive rather than only skimming this handoff:

1. Read current `memories/Curriculum_Philosophy.txt` (observed v3.19 on Dec 13) and all applicable amendments, notably Portfolio, Portfolio Progress, shared Print/Layout, Local Tools/Mirrors, shared curriculum/teacher workspaces and downstream representation. Distinguish universal philosophy from Four-Week course-specific policy.
2. Read the current `maps_memories` Algebra 1 Four-Week Big Picture, exact Assessment Plans and Demonstrations of Mastery, current bank/consumer/quality standards, the COMPLETE prior 16-workstream master task list in `ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md`, the Dec 12 banks/M&E/Portfolio handoff, and the Dec 13 Practice-Bank/Builder/M&E master handoff. Carry forward the short reminder sequence in §13 without substituting for the full ledger.
3. Read the Dec 10 scan grading reliability handoff, numeric teacher calibration handoff, numeric AI Request handoff, source-link/scan-match regressions, current 0–5/N contract, and any newer M&E transfer logs. The older numeric *pilot-only* status was superseded in later installed code/screens; verify the ACTUAL live numeric → mastery and Quick Check difficulty behavior before proposing changes. Never silently revert functioning numeric integration to a pilot.
4. Re-read the **full LIVE Student Portfolio Visual Contract**, not merely early PDF mockups: `https://chatgpt.com/space/page_05349ad9e64c8191af409c5245797487`. In particular, December 12 updates after v13 supersede v13 Help Guide samples. Read the approved `Algebra1_Portfolio_v13_QuickChecks_And_LG_Snapshot_Page3_Mockup.pdf`, which the teacher explicitly confirmed on Dec 13 is the correct visual-reference PDF.
5. Inspect exact CURRENT installed source and SHA-256 via the connected **Google Drive for Desktop mirror** before coding. Local Four-Week application is NOT necessarily the same repository as the public `tnezki/algebra` Practice Builder; never assume yesterday's downloaded file or a delivered ZIP was installed. Review the current Curriculum Transfer contract and approved-root registry. **Do not automatically write to GitHub or Drive.**
6. Trace the private original Quick Check generation → printed run/source map → saved PDF → scan detection → self-contained AI Request ZIP → numeric AI Return → teacher-approved score/revision → Python last-eight mastery → report/annotation/private delivery path, including fallback for legacy records. Inspect the rendered pages in Chrome and original PDFs/scan artifacts privately when available, but NEVER place them in repository/transfer ZIP.

**Authoritative sources and useful verified Drive file identities (point-in-time only):**

- `Algebra1_FourWeek_Tool/app/fourweek_quickcheck.py` — Drive ID `18ua_jjaQnGZ76ggbrxbQqvhbJ16Mr2Sl` (Dec 13 fetch SHA-256 `2cc5bee158e6b4c1486630b19099748fd8344f1e3aa41811ef5171dd8ba72a4c`).
- `.../app/fourweek_me.py` — Drive ID `1EgqWDSBUVV-UUnPNzl2H9I276Q_snO1P` (SHA `7cb8f35347d21310f19eb483761b4a170df9f4c18db452620c269e3454fa00da`).
- `.../app/fourweek_me_mastery.py` — Drive ID `19wblOhYaczoyH8rOrs9NUiZMtcVI_NTu` (SHA `529a5f6cd13e1cebfa9f17aaedb685f42ef212cee8bb359809aee528d533e646`).
- `.../app/fourweek_me_numeric.py` — Drive ID `16Gs1Hq04W2b3-9Ik35EVUDxBbd7lznD3` (SHA `c8f7a224e635434c23344b6296a8e31c23a97e31fd740b27d43efc698127d148`).
- `.../app/fourweek_me_numeric_return.py` — Drive ID `1otcekjQFDO3xlpTMckMEIM798i-6PrkG` (SHA `40f6a9ab4b3d19d9cd38344a8ecaccdc7b2eeb6085cad8f4ad1dc2e4a1f7e5f6`).
- `.../app/fourweek_me_reporting.py` — Drive ID `1zg0py_YGrj8X2cvJ_TxoCfTyYZJatURg` (SHA `1fe561ee09fe5ab796b6b171aba79f1a364a0079a943bab3fc35b192ef6f6223`).
- `.../app/fourweek_scan_match.py` — Drive ID `1vNqdRg0NKNxD4-mU7nXQldiMCV8yRkKQ` (SHA `e11d58f7b08013bd15eb92942b6161d800bd84544c61b83c7fc18878dd1032c7`).
- `.../app/server.py` — Drive ID `1FCG1PAWProUrjmqaCJZrYWIm7XB9bSFk` (Dec 13 modified; reverify SHA before editing).
- Also inspect `.../portfolio/fourweek_me.js`, `fourweek_me.css`, `index.html`, relevant Quick Check renderer and source-link tests, and all private folders/source maps through locally authorized inspection only. The Python source file `fourweek_me.py` was verified to define `assessment_title(...)`; this is actual code, not a guessed contract.
- `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt` (Drive ID `1mR-o6pvikvHZWYZBajwVEun0Ttm1xNeY`) requires schema 3, SHA-guarded replacements, no private student data or Git actions.
- `Tools/portfolio_email_delivery/PORTFOLIO_EMAIL_DELIVERY_CONTRACT.json` (Drive ID `11QI-cg0mBfVg-CflgtoXp42hdB9RLvf6`) is an EXISTING legacy/private sender contract; inspect whether its current transport-only Apps Script can be safely adapted to this new Four-Week report, do not presume old CPM data routes are the Four-Week authority.

## 1. Exact December 13 screenshots — user-reviewed starting point

Six screenshots accompany the conversation. They are **reference-only**; screenshots can contain private student data and are NOT packaged into this repository handoff.

**Screenshot 1 — Quick Check Builder / Saved Quick Checks.** The main learning-goal dropdown and `Assemble Quick Check` page are broadly approved. `Saved Quick Checks` showed existing title examples `Quickcheck_Algebra_Dec_8`, `Quickcheck_Algebra_Dec_11`, `Quickcheck_Algebra_Dec_10`, `Quickcheck_Algebra_Dec_7`, each with Edit / PDF / Scan / Delete. Teacher: the naming contract is now Python-owned; make historical names consistent. Dec 11 is STILL TO BE GRADED, and should become a **real workflow regression test** using the now-improved M&E scan and grading flow.

**Screenshot 2 — Reviewed Assessments chooser.** New numeric 0–5/N entries: `Quickcheck_Algebra_Dec_10` (69 students / 552 questions), `Quickcheck_Algebra_Dec_7` (71 / 568), `Quick Check Dec 9_new2` (69 / 552). Several older **G/Y/R** entries display essentially blank names, e.g. a leading dot before `G/Y/R` and a question count. Repair display labels for teacher navigation while preserving ALL underlying assessment IDs, dates, scoring schemas, approvals, revisions, original scans and source-map lineage. Never infer a date/title from question counts or filenames alone.

**Screenshot 3 — Scan Evidence.** UI already looks acceptable. It offers `Scan & Grade` (AI recommends question-level grades), `Transcribe Teacher Grading` (preserve teacher marks, no regrade), `Transcribe Observation Checklist` (unmarked cells are not attempts); assessment type/date, automatically derived title and `Select the saved Quick Check you're scanning`. User asks to **VERIFY the self-contained AI Request actually carries all necessary information**, not redesign this whole page. Verify selected saved run, exact frozen individualized printed questions, IDs/solutions, original scan and corrected 0–5/N rubric + AI return contract. Test each relevant mode and error/fallback path, not just UI labels.

**Screenshot 4 — Teacher 0–5 Scoring Pilot.** The independent teacher numeric workspace shows awkward compressed/wrapping text near `Import 0–5/N AI Return ZIP`; sidebar order is visually cluttered. Teacher suspects this pilot page belongs at the END of the left navigation, perhaps inside a **new Diagnostics section after Reporting**. Determine whether it is still a pilot, active, duplicative or necessary as a comparison/QA tool; preserve its data and independent blind scoring functions. Recommend a modest navigation/layout cleanup before implementation; do not discard old teacher scores or AI comparisons.

**Screenshot 5 — Reviewed Assessments detailed view.** User says **this page needs work**. Example shows approved 0–5/N Dec 10 assessment with 69 students, 552 questions, 469 scored and 83 N; first student section, 8 question tiles, `Optional: Check 11 AI flags`, `Find or correct any grade`, review and revision controls. Improve readability, wayfinding, helpful teacher actions, evidence/annotation links, and historical 0–5 vs G/Y/R labeling after inspecting current behavior. Avoid changing mathematical grading decisions or automating corrections merely because a teacher UI is being improved.

**Screenshot 6 — Left nav / Current Mastery / Weekly Portfolio Grid & Checklists.** Teacher says **both need work**. Review these two pages as independent but connected M&E/Portfolio surfaces, including their actual content, purpose, duplication with the newly approved v13 progress report, stale `Python rolling scores · Too Soon` messaging, navigation prominence and clarity, actual 0–5/N data and last-eight chart/projection. Do NOT delete/rewrite them before diagnosis or mix up the final progress PDF with an obsolete weekly grid.

The ambiguous pronoun `these 2` is here interpreted from the last screenshot as **Current Mastery** and **Weekly Portfolio Grid & Checklists**; confirm from user if those turn out not to be the intended two. Screenshots 1/2 may also expose separate defects in the reviewed dropdown and saved-run labels. Preserve all observations in teacher review.

## 2. Confirmed Python Quick Check naming rule; safe historical label repair

The *current installed* `app/fourweek_me.py` contains:

```
def assessment_title(assessment_date, kind='Quickcheck'):
    ...
    return f'{kind}_Algebra_{day.strftime("%b")}_{day.day}'
```

- Canonical new **Quick Check visible title**: `Quickcheck_Algebra_Dec_11` for December 11 (month abbreviation and unpadded day; follow code exactly). Other assessment kind is `Assignment` using the same pattern.
- `app/fourweek_quickcheck.py` calls `ME.assessment_title(assessment_date,'Quickcheck')` for preview, saved-run label, editable unprinted drafts and downloadable PDF name. **Date owns visible label; the underlying saved run ID owns identity.** Same-day checks may share the visible title while keeping separate IDs; the user is not asking to merge them.
- `fourweek_me.build_request` sources the selected finalized run and printed date rather than accepting conflicting teacher input; filename/date alone must never prove the saved source identity.
- **Next task:** inventory ALL saved Quick Checks and Reviewed Assessments; identify each real assessment date, type, permanent ID, linked print run, review schema and collision status; propose/apply safe display-only normalization/retroactive title rendering. Avoid modifying immutable printed runs, frozen paper PDFs, approved score records or revision history. For old legacy records with unknown date, keep a neutral `Unknown date / Legacy G/Y/R · [safe short ID]` state, not a fabricated standardized title.
- When the canonical title is repeated on one day, show additional distinguishing safe metadata (time or abbreviated stable run ID) **for display only**, maintaining filename/lookup uniqueness. Ensure the saved QC list and Reviewed Assessments filter use matching human-readable conventions without conflating independent runs.

## 3. Dec 11 grading as end-to-end controlled validation, not a guessed grade

The teacher explicitly still needs to grade the **December 11 Quick Check**, using the new M&E tool/workflow **as a test**. After confirming its saved finalized run and private scan are actually present and correctly matched:

1. Verify the source map `PRINTED_QUICKCHECK_SOURCE.json`, saved frozen paper (if present), printable question/answer/solution, version IDs, student/page/run fingerprints, normalized assessment date and exact printed eight questions per student.
2. Build **one self-contained `Scan & Grade` AI Request** with proper mode, correct run, original evidence scan, printed source/context, teacher 0–5/N process rubric, six anonymized calibration anchors, uncertainty guidance and versioned return JSON schema. Verify every required member and its hash/identity contract. Do not assume an upload filename, class count, or guessed variant proves source identity.
3. Independently process the request in the teacher-selected grading chat(s), return the score proposal, check transcription/MathJax/answer accuracy and uncertain flags against visible work, then enter the existing **teacher review / approval / correction** workflow. DO NOT auto-grade or approve on building the request.
4. Verify that *approved* scores are stored once, revisions do not double count, the existing Python mastery and Quick Check difficulty reflect the actually installed numeric policy, and printed source maps remain intact. Compare AI and teacher results for calibration as requested; no wholesale recalibration.
5. Keep Dec 11 private PDFs, raw scans, personal identifiers and numeric returns OUT of every code transfer. No need to expose student names in this general handoff.

**Rubric, locked:** 0/1/2/3/4/5/N; skill/process matters over tiny arithmetic mistakes; a 5 can tolerate a minor arithmetic slip if target reasoning is demonstrated; 0 = irrelevant/no verified target understanding, **N = blank or missing**, NOT automatically any difficult-to-read attempt. Visible attempted but uncertain/transcribed work is flagged and only verifiable evidence is scored. Teacher can round genuinely borderline 2/3 up when evidence warrants. AI suggests; teacher approves. Preserve previously reviewed score revisions. Check current numeric engine; do not reintroduce older G/Y/R as the grading policy for new work.

## 4. Specific verification of scan/AI Request correctness

For every mode from screenshot 3, trace `Scan Evidence UI → API → fourweek_me.build_request → archive members → returned ZIP → review → approval` and test:

- Self-contained request includes `REQUEST.json`, `grading_context.json`, `PRINTED_QUICKCHECK_SOURCE.json`, exact original `evidence/` files, `PRINTED_QUICKCHECK_PAPER.pdf` where saved/allowed, `READ_ME_AI_INSTRUCTIONS.txt`, versioned numeric return schema, anonymized process-scoring examples and rigorous handwritten-transcription instructions. **Actual filenames/members must be read from installed code, not presumed from this historic list.**
- Source mapping rejects mismatched QR/run/student/question/date identity, survives renamed scans and duplex order, flags unknown/legacy scans for teacher rather than guessing, prevents incorrect run/date association and maintains exact answer/solution links.
- For `Scan & Grade`, AI proposal is held until teacher review. For transcribe teacher grading, preserve marks and do not regrade. For observation checklist, blanks/unmarked are not assessed attempts. Test unknown/malformed return files and the legacy G/Y/R path without silent conversions.
- Source mapping, original printed PDF, scans, signatures and original teacher-approved assessments remain privately preserved and recoverable. Regression tests should include actual simulated/source-linked packets but **no students' private data** in repo tests.

## 5. Reviewed Assessments page and Score corrections

Treat screenshot 5 as a teacher UX and reliability audit, not a new scoring-policy request. Prioritize useful at-a-glance assessment summary, name/date/assessment ID, scored-vs-N totals, approval and revision state, link to exact frozen question and scan, readable individual navigation, clear corrections/AI flags, comparison of score vs older state, targeted filters and stable scrolling. Teacher may change an approved score; preserve audit trail and rolling evidence integrity. Historical G/Y/R and numeric records remain displayed with explicit scale and provenance, never silently combined or relabeled into 0–5. Recheck the current UI before deciding exact changes.

## 6. Current Mastery, Weekly Portfolio Grid and Diagnostics navigation

- **Current Mastery:** Verify Python's actual current last-eight-per-LG scoring on real approved numeric questions, exclusion of N, distinct-assessment thresholds, recent-vs-rolling distinctions, change arrows and honest `Too Soon` states. Source-controlled verified rules take precedence over old handoffs; do not change algorithm just for display.
- **Weekly Portfolio Grid & Checklists:** Compare its real purpose and output against v13 private progress PDF, the separate Monday reflection, and existing checklists. Recommend keep/refine/move/retire only after checking any active teacher dependencies; no content/data destruction or unapproved replacement.
- **Diagnostics:** Consider a sidebar section *after Reporting*, containing `Teacher 0–5 Scoring Pilot`, comparisons/uncertainty/scan-request diagnostics and optional support controls. Ensure normal assessment/teacher review stays prominent. The former pilot's function may now be QA only; confirm before changing its labels/routes.
- Fix the obvious UI formatting issue in the Pilot's numeric AI ZIP import area (squashed vertical text), without removing past independent teacher sessions.

## 7. Annotated scan artifacts — NEW HIGH-PRIORITY required workflow

The teacher requests an **automatic, reliable method to annotate scanned student work and save the results into each student's private Google Drive folder**. This is NOT just an HTML annotation overlay; it requires durable student-facing PDF artifacts that can be reopened via the progress report, safely regenerated after grade corrections and audited.

**First design/verify:** source of truth = original double-sided, multi-student ADF scan (keep immutable) + frozen personalized printed run/source map + verified page/student/question IDs + **teacher-approved** 0–5/N grade and optional approved feedback. Produce legible per-student annotated pages/PDFs in the correct page order, retaining original work; place score/feedback markers without hiding math or changing the original scan. Preserve scan legibility and original timestamps, page provenance, and link/file checksums. Scan recognition uncertainty or missing page blocks automatic publication and requests teacher review. Corrections create a new derived artifact/revision while preserving the original. No AI-created student diagnosis after grades are approved.

**Retroactive batch:** specifically annotate the **THREE already reviewed numeric Quick Checks** visible in screenshot 2: Dec 7, Dec 9 (`Quick Check Dec 9_new2`), and Dec 10. Their counts on the screen are reference points, not a promise that all source PDFs/pages are linked correctly. Verify exact private originals and frozen source maps; no invented annotations, no guessed page-student mapping; dry-run counts and teacher visual approval before publishing. These must have working per-student private VIEW links in the final Portfolio.

## 8. Student Drive folders and permission safeguards

Teacher previously used local `memories/Tools/maps_student_pages/Initialize MAPS Student Folders.command` against `My Drive/~Curriculum/__MAPS_Student_Pages`. On Dec 11 they reported **78 active students**, two existing folders and 76 created; this is historical teacher-reported state, NOT current verification or permission approval. Separate local viewer-permission scripts/repair transfer logs exist dated Dec 12. Re-open actual installed scripts, current Drive folder hierarchy, recipient/contact roster and permission audit before acting.

- One private student folder and private PDF/report/annotated-work lifecycle with deterministic current file naming and stable links. Define where the three retroactive scans, ongoing scan annotations, progress PDF and Help Guide live. Local Google Drive for Desktop sync is the publication transport, not public GitHub and not automatically native Google Docs.
- Student, verified guardian(s), and authorized special-education/support staff need appropriate **reader** rights where approved. Perform a read-only audit/dry-run of existing permissions, unknowns, duplicates and stale contacts before any grants/removals. Securely segregate student folders; never use open public links. No unapproved automatic sharing or bulk publishing.
- Private student identities/emails/accommodations/grades/scans never enter generic code/ZIPs. Separate source access and secret/configuration handling from portable system code.

## 9. Approved progress report visual contract and the Help Guide

Teacher reconfirmed on Dec 13 that `Algebra1_Portfolio_v13_QuickChecks_And_LG_Snapshot_Page3_Mockup.pdf` is the approved **visual-reference PDF**. It is NOT a live report generator and contains illustrative data. Later approved December 12 revisions from live Page override old sample Help Guide practice cards.

- Produce a **Python-generated, version-styled, static private PDF** to student Google Drive synced folder; no native Google Doc. Refresh when teacher-approved evidence changes (teacher previously considered daily/about four times weekly), not from unreviewed AI text.
- Three compact chapter progress pages. Page 1 Chapters 1 + 2; page 2 Chapter 3 + 4a; page 3 Chapter 5a plus the two-column **LEARNING GOALS LG/NOW/CHANGE** table and last eight **returned annotated Quick Checks**, with `VIEW LAST 30 >` and separate centered text links `GO TO LEARNING LADDERS >` and `GO TO PRACTICE BUILDER >`. Exactly copy the live visual contract's colors, endpoint symbols, week grid and percent label placement. New report must reflect actual data and available chapters, never fictional values.
- Recent eight VIEW links are a **report convenience list** unrelated to the last-eight-per-LG mastery arithmetic. Old PDF mockup links are not active; build verified private destinations only when source files exist. Monday reflection is a SEPARATE generic sheet, NOT embedded in report.
- **Help Guide, settled selection:** last **32 most recent teacher-approved question records**; average numeric scores 0–5 for each LG, excluding N; rank ascending (weakest), up to four LGs, tie-break by stable LG identifier, no minimum number of scored questions. This is diagnostic prioritization only; it does NOT change the last-eight mastery rule. For each priority LG, use about **5–8 approved bank-derived practice problems** with concise hints, worked examples and `ASK:` wording according to final visual contract. Do not resurrect the outdated four-assessment or v13 sample-card rule.
- Future Photomath-style interactive worked examples are generic curriculum assets separate from private scores; no private student data should be on GitHub Pages. The teacher wants eventually to connect them without redundant student-bank detours.

## 10. Sunday email — approved exact sequence and Google Apps Script review

The teacher says the Sunday email was already agreed. DO NOT restart its content decision. From the current live Portfolio visual contract, the required message sequence is:

1. **Whole-class teacher message**.
2. Optional **personal teacher message** to that student.
3. **Private link to the complete progress-report PDF**.
4. The **identical COMPLETE two-column LEARNING GOALS table from the PDF's page 3**, same LG/NOW/CHANGE values, current percentages, arrow/amounts and `— not reassessed` (not falsely `→ same`). Share one Python-calculated data/render component for the PDF and email.
5. **Practice Builder link**.

Review the existing Google Apps Script sender and `Tools/portfolio_email_delivery/PORTFOLIO_EMAIL_DELIVERY_CONTRACT.json` before choosing any updates. The inspected older contract specifies transport only (sender does not own grades or compute scores), explicit teacher preview, test-to-teacher, identity verification, recipient controls, BCC for guardians/support staff, persistent send-log and duplicate-send guard, and **NO AUTOMATIC SEND**. Preserve those safeguards while determining whether the Four-Week *private report-link* workflow requires a revised sender package/schema; do not assume a historical attachment-based CPM email contract is automatically compatible. Validate recipient privacy, per-student link permissions, HTML table rendering and weekday/date logic.

Prepare draft/preview and teacher-only test before **any** live send. Never send any class or student email or alter guardian/special-ed permissions without a separate, explicit user instruction and local confirmation.

## 11. Prioritization / next-chat sequence — small steps and teacher review

1. **First new-chat action (diagnostic, no edits):** Read authorities and latest installed code, inspect safe current records and screenshots, map the actual UI/routes, state which of the six screenshot items are defects vs layout proposals, verify old/new scoring state, and present a precise SHORT prioritized plan. Confirm the date-based naming contract and assess the safest historical label display method. Stop for teacher discussion of the first issue if substantive choices remain.
2. **First likely implementation after user approves:** fix Quick Check/Reviewed assessment visible naming and tested run IDs without modifying evidence; then verify `Scan Evidence` AI Request completeness and use Dec 11 as end-to-end controlled test.
3. Review and improve Reviewed Assessments UI; Current Mastery and Weekly Portfolio Grid/Checklists; optionally move pilot/diagnostics nav last and correct narrow layout problem. Keep changes limited/reversible with source-hash checks.
4. Design/test annotation pipeline on private local scans, get teacher visual approval, retroactively annotate the three graded numeric sets, and link verified per-student artifacts. Only then publish to correct private folders after permissions/audit.
5. Build approved v13-derived static report + Help Guide and test real-data chart/table/scan links and accessible private URLs; include history/revision/too-soon cases.
6. Wire the already-agreed Sunday email with safe Google Apps Script transport, teacher preview and separate explicit LIVE SEND action. Do not auto-send.
7. Preserve other deferred task-list items and future PowerSchool weights, performance tasks (~10% exploratory only), exams and Photomath project; do NOT alter PowerSchool calculation in this phase without explicit separate decision.

**Stop after a bounded, teacher-reviewed implementation change.** No need to rebuild M&E from scratch. Do not pile all stages into one unreviewable transfer. Each authorized code modification gets **one** tested `curriculum_transfer/3` ZIP (link at top and bottom), source preconditions, regression tests and clear installation notes. This document-only handoff is one ZIP with exactly these two Markdown records.

## 12. Nonnegotiable preservation and QA

- Preserve teacher-approved 0–5/N scores, six calibration anchors, original scans, frozen personalized printed source maps, exact source PDF and question IDs/solutions, digital hashes, corrections/revisions, and legacy G/Y/R history. Avoid accidental duplicate evidence and avoid silent N-to-zero or unverified numeric-to-legacy translation.
- Python-owned deterministic calculation and **rolling last eight eligible question attempts per LG**, excluding N, with actual current distinct-assessment/too-soon rules. Verify actual numeric compatibility and difficulty selector as installed; never reinstate obsolete rolling 15 or old pilot-only assumptions.
- Official Assessment `variants` V01–V12 remain independent evidence pool, student Practice Builder uses only reserved V13–V24 for derived practice, and Practice is NOT graded evidence. The student Builder's compact LG + level UI, per-choice four questions (1 Practice, 3 distinct Assessment reserve), New Version/New Family, verified SVGs, public auto-publishing, and adaptive 1-or-2-per-page printing were recently delivered. Verify whether final transfers actually installed rather than assuming they did.
- When scan pages cannot be matched confidently, quarantine/flag for teacher review rather than assigning the wrong student's grade or scan to an email. No generated artifact may expose another student's name, score or work. Preserve 600-dpi duplex/ADF scanning and historically saved scans.
- Tests should cover source-match conflicts and fallbacks, date/title collision, score persistence and revision de-duplication, 0–5/N request/return contracts, numeric mastery last-eight projection, annotations aligned to actual page IDs, private folder routing/reader rights, same-table PDF/email parity, preview and safe send guards. Use synthetic test data only in committed code; private real-student QA remains on teacher machine.

## 13. Short project reminder list (NOT the complete 16-workstream ledger)

1. **Finish Four-Week banks** — content built and teacher-approved; Chapter 3 review passes done; additional Chapter 4a/5a passes/QA as teacher requests. Do not treat all review phases as complete without checking.
2. **Student Practice Builder** — approved compact selection + 1 Practice/3 Assessment reserve + New Version/New Family + auto-publishing + adaptive print; delivered changes pending installation confirmation if needed.
3. **Finish M&E** — CURRENT FIRST PRIORITY: naming, self-contained AI Request correctness, Dec 11 grading test, review/last-eight/numeric UI, annotation.
4. **Photomath-style guided interactive examples** — after M&E, generic curriculum code/assets; do not confuse with private grading decisions.
5. **Private Student Portfolio / Help Guide / Sunday email** — progress visual reference v13 plus later refinements, annotations, student folder permissions, and explicitly authorized weekly delivery. The annotation/folder prerequisites may begin during the M&E reliability phase; full report/email implementation remains separately reviewed.

The original complete 16-workstream master register remains in `ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md` and its Dec 13 updated copy. Do not lose deferred Physics, AP Calculus, PowerSchool, lesson-PDF and contact tasks.

**END OF NEXT-CHAT HANDOFF — all code and private data unchanged.**
