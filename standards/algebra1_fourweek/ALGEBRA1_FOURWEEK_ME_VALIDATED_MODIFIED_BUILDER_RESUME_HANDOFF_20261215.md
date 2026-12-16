# Algebra 1 Four-Week - M&E operational checkpoint / Modified Lesson Builder resume handoff

**Recorded:** Tuesday, December 15, 2026 (America/Detroit).  
**Canonical installation target:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_ME_VALIDATED_MODIFIED_BUILDER_RESUME_HANDOFF_20261215.md`  
**Next workstream:** Modified Lesson Builder, Chapter 4a / 5a, including actual lesson assembly, content quality and PDF output.  
**This package:** DOCUMENTATION ONLY. It creates this new handoff; it changes no application code, bank, approval, student record, score, report, scan, PDF, or Google Drive student folder.  
**Immediate predecessor:** `ALGEBRA1_FOURWEEK_ME_STABILIZED_MODIFIED_BUILDER_NEXT_CHAT_HANDOFF_20261214.md`; the new handoff updates its Dec 14 status through Dec 15 but does not delete or overwrite it.

## 0. First instruction to the next ChatGPT conversation

Read this COMPLETE handoff from the **connected Google Drive mirror**, then read the complete Dec 14 predecessor and the ENTIRE Dec 9 16-workstream master ledger. Perform a FRESH, source-grounded review of current Curriculum Philosophy and amendments, actual Assessment Plans and approved Demonstrations of Mastery, Modified Lesson Builder design/V7 CSS, bank standards, current installed Python/JS/CSS/tests, PDF printing standards, local-only Curriculum Transfer contract, and the live Student Portfolio Visual Contract. Do not substitute old chat memories or package snapshots for the current files.

**Priority is Modified Lesson Builder.** Inspect the currently installed builder, the Dec 10 flattened-PDF protection and the Dec 15 12-question / EX-YTI / automatic overflow updates. Work from concrete current 4a/5a lesson defects or a fresh teacher screenshot and implement focused, thoroughly tested repairs. Do not initiate another M&E feature sprint, redesign the approved Quick Check selector, or change approved bank content merely because an older task list said to.

If the teacher supplies a specific defect or screenshot in the next chat, that becomes the first fix. Otherwise, begin with an installed-source and representative lesson/PDF quality audit and identify the highest-value concrete correction. This handoff itself does not authorize application changes.

## 1. Current user-observed status and near-term classroom workflow

- On December 15 the teacher **reported** that the repaired M&E REFRESH appears to work: the corresponding LOCAL Google Drive student documents look updated, and mastery grades appear adjusted after teacher score corrections. This is an important real-world success signal, **not** proof that every student, unusual scan orientation, or forthcoming four-page Quick Check has been independently verified end-to-end.
- The teacher plans to grade the **next Quick Check tonight**, and has a durable classroom objective: **grade each Quick Check the same day it is administered**. Do not assume tonight's grading is already completed or schedule a task without authorization. Preserve this as an operating objective and future M&E reliability checkpoint.
- Original source scans, frozen question IDs, teacher-reviewed numeric 0-5/N grades, approval revisions, and student-private data must remain authoritative and recoverable. Never interpret a document publication issue as permission to regrade.
- Earlier emergency iterations caused regressions. The teacher explicitly challenged reactive patching. For subsequent modifications, verify current installed code AND the Mac-compatible runtime, run end-to-end production-path tests, and distinguish synthetic pass from real-on-Mac verification.
- The teacher wants to return to **Modified Lesson Builder** now. Only revisit M&E if tonight's assessment reveals a new concrete problem.

### 1A. December 15 M&E and Quick Check work - current installed direction

1. **Quick Check PDF layout:** Automatic overflow is content-driven; two pages is preferred, NOT a hard cap. Normal questions retain **at least one-quarter page of usable question area including work space**. Large graphs/long prompts get extra pages rather than squeezing adjacent questions. All eight selected questions remain. Per-student packet boundaries and even duplex page counts are preserved. A tested real December 16 PDF was reported at 248 pages for 78 student packets, with no obvious edge clipping on inspection but some deliberately blank duplex sides. This PDF date was observed in the prior chat; do not infer a different actual administration date.
2. **Saved Quick Checks ordering:** Newest assessment date first; creation time breaks ties, and ordering happens before the list limit.
3. **PowerSchool export:** The old seven-LG catalog assertion blocked export after the catalog expanded; code now uses all imported templates rather than requiring the outdated count. One ZIP with class CSVs; currently imported LG 3.1/3.2/3.3 x 1st/3rd/6th hours = nine CSVs. Browser Save As location picker with safe fallback. Approved mastery only; blank when Too Soon or otherwise not reportable. Does NOT post grades to PowerSchool. Additional LGs require imported templates.
4. **M&E variable-page scan registration:** Use the original saved printed-page map, not assumptions that Q1-Q4 are on page 1 and Q5-Q8 on page 2. Support 2/4/more even-page packets, verify scanned-page identity against the frozen print, rotate 0/90/180/270 and order pages where confident. Never silently relabel a different student's or question's work; conflicting source mapping is a visible hold. The original scan remains unchanged.
5. **One-click REFRESH:** Teacher requests an integrated workflow: locally save/approve score changes, recalculate rolling mastery, rebuild corrected annotated PDFs and student reports, publish to the existing local Google Drive for Desktop student folders, verify completion and show failures. Keep existing Drive collision checks, hash ledgers, backups and private outputs. No independent manual Drive publishing step should be required by the intended workflow.
6. **Automatic PREPARE recovery:** Older assessments with legacy front/back annotations now have REFRESH automatically run PREPARE again from the privately archived original Return/scan, then resume the same REFRESH. No new AI Return upload should be needed when archive is present and verifiable. Never reuse a legacy completed PREPARE job as a current registered-page annotation.
7. **Python compatibility failure repaired:** A real REFRESH failed with `Annotation rebuild failed: 'int' object has no attribute 'bit_count'`. On the teacher's runtime, Python `int.bit_count()` was unavailable. The Dec 15 compatibility transfer replaced that dependency in scan-registration code and regression tested an older-Python path. Transfer log verifies successful local application at **2026-12-15 13:23:05 America/Detroit**, with replacement of `Algebra1_FourWeek_Tool/app/fourweek_scan_register.py` and `Algebra1_FourWeek_Tool/app/tests/test_fourweek_scan_registration.py`. Current mirrored `fourweek_scan_register.py` SHA-256 after that transfer was `8d94f0f6367bbf20b9c4c6e863d227998a87f1f76a19303ce036c2eabe2c57e9`.
8. After this latest compatibility fix the teacher observed local Google Drive PDFs and corrected grades appearing updated. **Accept the success report, keep tonight's real Quick Check grading as outstanding final operational validation.** Do not claim full stability yet.

**Grading/evidence locks:** Approved 0-5/N evidence is source of truth; teacher-approved zero is scored evidence, N is excluded. Rolling last **eight scored questions per LG**, with the existing minimum-evidence / independent-source gates. Approved revisions supersede earlier ones without duplication. A draft is not approved; a successful REFRESH approval must not be confused with a completed Drive update when publication fails. Six older R/Y/G assessments remain historical, not numerically converted. No mastery/difficulty/grade policy changes from lesson-builder fixes.

**Quick Check selection is LOCKED by teacher approval (Dec 14):** eight personalized questions; first exposure Q1 current LG easy/Q2 medium; need-aware Q3-Q4; Q5-Q8 uniform random older-eligible LG selection; per-LG adaptive easy/medium/hard based on teacher-approved scores; never use Practice-reserved V13-V24 for graded QC. Review exact frozen question/variant identity and avoid repeated prompts. DO NOT redesign selector while working on Modified Lesson Builder.

## 2. Modified Lesson Builder - exact live baseline as of Dec 15 mirror

**This is the next priority.** Latest verified installed source in the connected mirror is newer than the Dec 14 predecessor handoff. Re-fetch before editing (the hashes below are inspection markers, not license to assume future installation).

| Live path under `Algebra1_FourWeek_Tool/` | Snapshot SHA-256, verified Dec 15 | Notes |
|---|---|---|
| `app/modified_lesson_workflow.py` | `65f685539d9186b7bd0f1235a792f0e605e7bc73479158a30f6e1ff081241077` | Dec 15 content-first overflow and PDF pipeline |
| `app/modified_lessons_backend.py` | `5a7a68c6d7a2a34b378bfd2df45cda7c4a27abc0511f22cb711c7a5085eeaf23` | Catalog/source/bank backend |
| `modified_lessons/workflow.js` | `8b8272824ff9bc89cb6a0da16c16be3f873d8685a810f10141d0b7b9141d6986` | Dec 15 UI/lesson assembly changes |
| `modified_lessons/workflow.css` | `57c3a145edec117f8533f716816f0cb805a63dc7caee1b74440322e7424d70ab` | Live styles; not identical to archived V7 reference |
| `app/test_modified_lesson_auto_overflow.py` | `ae1aea5e39896e0940eb3473861db8dd86b745dcc14f31423b44ee310a6a71cc` | Content-first overflow static regression |
| `app/test_modified_lesson_pdf_export.py` | `5f30cf80bd2f33fcc30b21dd34d5c85baa111daa2fbf9e79849dbf16cd26a953` | Dec 10 flattened PDF regression |

**Other live sources to inspect:** `modified_lessons/index.html`, `practice-formats.css`, `notes-bank.css`, `app/test_modified_lesson_fourweek_catalog.py`, `modified_lessons/test_modified_lesson_exyti_models_20261215.js`, `modified_lessons/test_fourweek_modified_lesson_12q.js`, `app/pdf_engine.py`, `app/pdf_render_worker.py`, `app/server.py`; `banks/algebra1/components/01-tokens.css` through `04-assembler.css` (including `03-print.css`) and the original approved V7 CSS reference folder.

**Recent already-installed Modified Builder transfers (do not undo):**

- **December 10 flattened PDF repair:** Embed offline MathJax/necessary assets, render flattened and optimized PDFs via the app-managed engine (approximately 220 DPI) for student devices/Notability; validate output before reporting success; preserve editable HTML on rendering failure; student/teacher/activity PDF consistency. The earlier old-style large/unflattened PDFs had caused lag and student disruptions. Keep this protection intact.
- **December 14 12-question practice restoration:** Maintain the SINGLE 12-question selected practice set; all chosen delivery formats consume these exact selections. No silent omission of Q12 or replacement with unrelated questions.
- **December 15 EX/YTI model rendering:** The worked-example/You Try It model must render correctly and consistently in preview/printed output, with explanations, paired student attempt and teacher answer separated. Inspect latest installed test `test_modified_lesson_exyti_models_20261215.js` before altering.
- **December 15 automatic overflow + duplex:** Page counts are suggested layouts, not fixed ceilings. Content and large graphs are never cropped, omitted or shrunk to satisfy arbitrary page counts. Notes, EX/YTI, Launch, Smarty Pants, projection problems, and all 12 practice questions may continue onto extra pages; truly necessary blank final duplex sides are permitted. Digital complete PDFs are the priority; printing is optional, so do not optimize solely for physical sheets. Preserve readable graphs, sensible card grouping, and actual worksheet writing room. Existing Quick Check pagination is separate code with its own quarter-page rule.
- **Important QA distinction:** The Dec 15 auto-overflow tests check static code/content and synthetic PDF scenarios. They do NOT conclusively prove every real lesson's rendered PDF is clean in the teacher's current Mac installation. Continue actual export inspection and quality repair without reverting these protections.

**Approved component/lesson contract:**

1. Warm-ups: Q1 previously taught linear/quadratic choice as eligible; Q2 diamond/factoring; Q3 previous lesson I Can; Q4 older Portfolio-priority I Can; Q5/Q6 optional meaningful application/deeper thinking. Only taught/approved skills.
2. Learning Focus/Notes: exact I Can, vocabulary, explicit Methods & Meanings, coherent diagrams/space to write, V7-style layout.
3. EX / You Try It: visually aligned worked model and corresponding independent student problem, teacher solutions protected.
4. Launch: meaningful teacher-selected CPM investigations (often 2-3 choices) rather than filler.
5. Smarty Pants: optional current-lesson conceptual transfer/application (different from old-LG warm-up).
6. One selected 12-question practice set across delivery choices: Projection Sets, Rounds, Find Someone Who, Stations/Task Cards/Whiteboards; teacher can pick ONE mode without regenerating an unrelated set.
7. Reflection: non-mathematical confidence/process reflection, not another scored Quick Check.

**Default flow:** `Warm-up -> Learning Focus / Notes -> EX / You Try It -> Launch -> Smarty Pants -> selected practice activity -> Reflection`. Teacher can reorder/omit/edit, preserving classroom decisions.

**Curriculum:** Four-Week Chapter 3 = exponents/distributive properties/equations; Chapter 4a = linear relationships and equations; Chapter 5a = functions. Use actual current `data/fourweek_assessment_plans.json`, linked sections and approved Demonstrations of Mastery, not a generic textbook chapter guess. Student Practice families (LG x levels) and graded Assessment variants remain distinct; teacher approval and variant provenance are authoritative. Preserve district Graph Tool and graphical coordinate conventions.

**Approved V7 styling source:** `maps_memories/standards/algebra1_modified_lesson_style_20261121_v7/` with `css/01-tokens.css`, `02-lesson.css`, `03-print.css`, `04-assembler.css`, `README.md`, and diamond authoring rules. The V7 reference is a design authority; the installed CSS/JS is the current implementation. Compare both before editing, preserving typography, generous work space, MathJax and legible axes/graphs.

## 3. Next-chat first technical action and quality acceptance

1. Read all authorities in Section 4; verify latest mirror SHA and installed transfer logs before changes. No outdated ZIP overlay or guessed path.
2. Inspect how the **current** Modified Lesson Builder loads catalog, teacher selections, notes, EX/YTI, activities, practice-bank families, and previously saved drafts. Confirm the 12 selected questions survive every activity and no student-facing answer leakage occurs.
3. Audit one representative **Chapter 4a** and one **Chapter 5a** lesson from current installed source and saved teacher workflow. Inspect full student preview, teacher guide/key, activity HTML, and *actual generated flattened PDF pages* for clipping, graph scale, MathJax, writing space, blank pages/duplex markers, page order and useful pedagogical prompts. If no real teacher draft/source is accessible, state the limitation; use a synthetic specimen for coverage without calling it a real-teacher verification.
4. Compare measured PDF/HTML against approved V7 and content-first auto-overflow. Do not reintroduce fixed height clipping, silently dropped questions, 1-page caps, 12-question truncation, or huge live-vector PDF lag.
5. Identify and resolve the most specific actual defect. Discuss separately if it changes pedagogy, approved banks, lesson order or UI interaction; if an explicit correction is requested, implement that focused correction without a new open-ended approval round.
6. Run applicable Python + JS tests, simulate current Mac runtime constraints (including Python older-version compatibility), produce/open real flattened sample PDFs, and run nonregression checks for M&E, Quick Checks and local server routes where affected. Test failures must be reported, not called passing. Do not state production success until user verifies on Mac.
7. Deliver only a single schema-3 local-only GitHub Transfer ZIP with exact current SHA preconditions, safe approved root, no student data, no Git operations, and clear teacher installation directions.

**Specific user preference:** Avoid emergency patch-on-patch behavior. Prefer one deliberate integrated fix with root-cause analysis, preserving working code, exercising the same path the teacher actually uses, and checking output before packaging.

## 4. Mandatory fresh sources for next chat

**Core authorities:**
- Current `memories/Curriculum_Philosophy.txt` and ALL applicable amendments: Portfolio, Portfolio Progress, Local Tools/Mirrors, Shared Curriculum and Teacher Workspaces, Downstream Representation, Print Layout. Check latest current version and revision; do not default to older copied Philosophy.
- `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md` and relevant Four-Week curriculum/assessment/notes, builder and bank design memories.
- `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` and actual current Assessment Plans plus all four approved Demonstrations of Mastery where applicable.
- Complete `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md`, **all 16 task workstreams**, plus newer Dec 12/13 handoffs and the complete Dec 14 predecessor `ALGEBRA1_FOURWEEK_ME_STABILIZED_MODIFIED_BUILDER_NEXT_CHAT_HANDOFF_20261214.md`.
- `maps_memories/standards/algebra1_fourweek/ALGEBRA1_MODIFIED_LESSON_BUILDER_ORIGINAL_HANDOFF_20261121_ARCHIVE.md` and `MODIFIED_BUILDER_AUDIT_AND_GITHUB_DISCUSSION_20261204` for background only; historical proposals are superseded by live installation.
- Question bank and teaching contracts: `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md`, current Assessment Bank Quality standard, difficulty/Practice and bank consumer standards. Verify bank approvals and math graph tools from latest installed files.
- Approved V7 CSS in `maps_memories/standards/algebra1_modified_lesson_style_20261121_v7/` and actual installed `banks/algebra1/components/` + `modified_lessons/` CSS.
- `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt` schema `curriculum_transfer/3`, approved roots, local-only installer, exact old SHA for any replace.
- Live Student Portfolio Visual Contract: `https://chatgpt.com/space/page_05349ad9e64c8191af409c5245797487` when a Portfolio-adjacent visual/reporting decision needs reconciliation; this does not supplant Modified Builder V7 print rules.

**Installed source roots:**
- `Algebra1_FourWeek_Tool/modified_lessons/` active HTML/JS/CSS and tests.
- `Algebra1_FourWeek_Tool/app/modified_lesson_workflow.py`, `modified_lessons_backend.py`, `pdf_engine.py`, `pdf_render_worker.py`, `server.py`, Modified Lesson tests.
- `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json`, `ALG1_CH4A_FAMILY_SETS_V1.json`, `ALG1_CH5A_FAMILY_SETS_V1.json` and current approval/scope files, plus `data/fourweek_assessment_plans.json`.
- Only as necessary for regressions: `Algebra1_FourWeek_Tool/app/fourweek_quickcheck.py`, `fourweek_me_prepare.py`, `fourweek_me_refresh.py`, `fourweek_scan_register.py`, `portfolio/fourweek_me.js`, `portfolio/fourweek_quickcheck.js`, and their tests.

**Access:** Read the CONNECTED Google Drive mirror first. User's Mac runs the owner-local app; the mirror can lag immediately after installing. If source and screenshots conflict, compare local installed paths/logs and do not assume an earlier code snapshot is authoritative. No unapproved GitHub writes, pushes, pulls, commits or PRs. Curriculum Transfer destination roots are approved aliases only, not arbitrary absolute paths. Private student folders/score files never belong in transfer payloads.

## 5. Full master-task preservation - refer to December 9 original, do NOT drop items

The original complete table with qualifications is in `ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md` and MUST be read in full. The preserved 16 workstreams and their broad current ordering are:

| # | Workstream | Current priority/boundary as of Dec 15 |
|---:|---|---|
| 1 | Chapter 4a.1 Practice Bank | Built/approved after Dec 9; independent quality passes deferred; recheck actual live approvals before making claims. |
| 2 | Chapter 4a.2 Practice Bank | Built/approved after Dec 9; future three-pass quality audit. |
| 3 | Chapter 5a Assessment and Practice Bank | Built through LG 5a.2; preserve approvals, sources, archive and math QA. |
| 4 | Student Practice Builder bank integration | Separate future 1 Practice + 3 approved Assessment-family Practice-reserved V13-V24 integration, no graded QC eligibility. |
| 5 | Adaptive eight-question Quick Check | Installed selection policy LOCKED by teacher; new variable-page PDF behavior in place, monitor real grading. |
| 6 | Guided Photomath-like worked solutions | Deferred concept/quality exploration, not authorized mass rewrite. |
| 7 | Bank architecture/quality documentation | Standards exist; continue after future reviewed decisions. |
| 8 | Public hosting of generic interactive resources | Deferred; private student/curriculum boundaries remain. |
| 9 | PowerSchool semester weights, Performance Tasks, midterm/final exam policy | Deferred; separate from functioning imported-template CSV export. |
| 10 | Historical Portfolio evidence/contacts/reporting | New M&E one-click Drive publication provisionally successful Dec 15; old R/Y/G integration remains separate discussion. |
| 11 | **Modified Lesson Builder for Chapter 4a/5a** | **NEXT FIRST PRIORITY**; real source/content/print QA and focused fixes. |
| 12 | Physics grading | Separate course; status may have changed, do not drop. |
| 13 | Next Physics lesson | Separate course; preserve. |
| 14 | Algebra 1 lesson creation | Coordinate with current Modified Lesson Builder; no automatic mass generation. |
| 15 | Algebra 1 grading | Next Quick Check same-day grading goal; preserve reviewed numeric and original evidence. |
| 16 | AP Calculus notes/practice/guide | Separate course; preserve. |

Other deferred items include independent multiple-pass bank QA, older six Red/Yellow/Green assessment treatment (preserve historical scores), Student Practice Builder integration, learning ladders/student help guide, PowerSchool weighted grading discussion, and Portfolio publication audit as needed. Superseded prior 'NEXT' commands do not outrank today's explicit Modified Lesson Builder priority.

## 6. Curriculum Transfer and safety

- This is a NEW HANDOFF FILE, not an edit of the Dec 14 handoff and not a program patch. Use `root=maps_memories`, `path=standards/algebra1_fourweek/<filename>` as established by the successfully applied Dec 14 handoff transfer log. Exact local installer schema `curriculum_transfer/3`: `schema_version=3`, `package_type=curriculum_transfer`, one `create` action; no student data.
- Future source code changes: re-fetch latest installed file and SHA, use `replace` with `expected_existing_sha256`, preserve unrelated tests/source, simulate installer/safe root, deliver a SINGLE authoritative GitHub Transfer ZIP. The user manually installs and controls GitHub Desktop. Never directly commit, push, pull or sync repository code.
- All local student Drive publication remains inside the app's verified local Google Drive for Desktop paths, not in this transfer and not as connector-based student file mutation.
- Do not introduce unapproved automatic grading, score recalibration, email sending, bank approvals, or student file deletion.

## 7. Ready-to-copy opening prompt for the next chat

Read **completely** from my connected Google Drive mirror:

`maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_ME_VALIDATED_MODIFIED_BUILDER_RESUME_HANDOFF_20261215.md`

Read the full Dec 14 predecessor and the **complete** Dec 9 sixteen-workstream master task list, then perform a **fresh deep dive** into my current Curriculum Philosophy and applicable amendments, Algebra 1 Four-Week course memories and Assessment Plans/approved Demonstrations of Mastery, all approved bank and lesson standards, the V7 Modified Lesson CSS/structure/print rules, the current `curriculum_transfer/3` local-only workflow, the live Student Portfolio Visual Contract, and the **latest installed Modified Lesson Builder Python, JavaScript, CSS, bank sources, and tests** through my connected Google Drive mirror.

Our December 15 M&E fixes now **appear to work in my real app**: REFRESH rebuilt old annotations, recalculated the approved grades, and updated student documents in local Google Drive. We will validate the next Quick Check grading tonight; my continuing goal is to grade Quick Checks **the day they are given**. Preserve all M&E approvals, grading rules, student evidence and the exact approved eight-question adaptive Quick Check selection. Do not reopen that work unless a new concrete failure appears.

**NEXT TASK: Resume the Modified Lesson Builder and make focused fixes.** Audit the live Chapter 4a/5a builder and current lesson output, including the Dec 10 flattened 220-DPI PDF repair and Dec 15 restored twelve-question practice, EX/YTI rendering and content-first automatic overflow. Page counts are suggestions; no content should be cropped, lost, or shrunk to force fixed pages. Honor approved V7 design, readable graphs, student writing room, teacher-key separation and the same twelve practice questions across activity formats. If I give you a screenshot/defect, prioritize that. Otherwise identify the most important concrete live defect from the installed source and a representative rendered lesson/PDF test, then make the smallest integrated reliable correction and verify it thoroughly. Do not fall back into emergency patching or overwrite installed repairs.

Use my current Drive mirror rather than outdated ZIPs. For any repository change, deliver **ONLY ONE GitHub Transfer ZIP** under `curriculum_transfer/3`, with verified installation paths and hashes, and no GitHub writes or student data. Preserve the full earlier task ledger while putting Modified Lesson Builder first.

---

**Status on handoff issuance:** M&E publication teacher-observed as working, next same-day grading trial pending; Modified Builder QA/fixes NEXT, not yet performed in this handoff. No system or private data changes are included.
