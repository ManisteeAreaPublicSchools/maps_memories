# Algebra 1 Four-Week Pilot — Mastery & Evidence / Personalized Quick Check Builder

**New-chat handoff | December 7, 2026 (evening, Eastern)**

**Status:** Operational pilot with several newly built/tested M&E and reporting features. The NEXT task is to **add the personalized, eight-question Quick Check Builder to Mastery & Evidence**. This handoff is the up-to-date continuation of the December 6 Four-Week Big Picture and Next Chat Handoff; their *old implementation status* and *old work-order stop point* are historical, not the current next step. Preserve those documents; do not rewrite them merely to make them match this handoff.

## 1. START HERE — exact next task

Build the **Quick Check Builder inside the existing Algebra 1 Four-Week Mastery & Evidence experience**, not a separate website, generic Assessment Builder replacement, new question bank, or chat-generated PDF.

**Locked eight-problem setup:**

- **Exactly EIGHT personalized assessment questions per student per Quick Check.** Eight is the total number of questions on each student's Quick Check; it is **not** the number of questions for each learning goal.
- Reuse the **personalization/need-selection approach already used by Personal Practice**, where the student's current reviewed evidence guides appropriate learning-goal/skill selection. Reuse architecture and deterministic selection mechanics, **not Practice Bank questions**: because this Quick Check is an **ASSESSMENT**, actual question content and variants come **ONLY from the already-installed Assessment Banks**.
- Installed bank content is considered **TEACHER APPROVED FOR USE**. This is a hard, explicit teacher rule recorded December 7 in `memories/Curriculum_Philosophy.txt`; do not reintroduce approval gates because old metadata says `draft` or `PENDING_TEACHER_REVIEW`. Use bank categories appropriately: routine Quick Checks select assessment-suitable core/direct-skill families; test-only MC and extensions must not be mixed in without the teacher's intended selection.
- Each selected question must retain **source chapter, exact learning-goal ID, bank family ID, variant ID, unique printed question ID, original prompt/representation, correct answer, and worked solution** in an auditable, private per-student assessment source map. The scan/AI return must be able to match each student's personalized question to exactly what was printed. Do not make up IDs, answers, questions, or unapproved number versions.
- Quick Checks ARE possible graded Portfolio evidence, **only after a student completes the assessment, it is scanned, reviewed, and approved**. Generating a Quick Check does not change a grade. Personal Practice/Practice Builder remain strictly ungraded practice, even if they share targeting logic.
- Preserve existing personalized print/scan conventions: use authoritative private Contact rosters/IDs and preferred printable names; classes 1st, 3rd, and 6th Hour; duplex scan-friendly individual packets; obvious student and page identification; teacher review/solution access; established alternating light-gray/white student packet headers where used; no mandatory bubble sheets. Do not invent a new print design or rebuild the scanner pipeline; inspect the current installed generator/renderer first.

**NOT LOCKED:** The teacher has **not** fixed the exact eight-slot distribution among 1, 2, or 3 learning goals, the ratio of near-threshold versus weak-skill targets, or the final number of physical pages per student in this newly proposed eight-item format. Do NOT silently invent a fixed `4+4`, `3+3+2`, `2+2+2+2`, or all-goals allocation and call it an agreed rule. Inspect the current Personal Practice selectors and installed assessment builder to propose the smallest sensible default if required; discuss only this missing design decision when it becomes essential. Everything else below is settled.

**Critical distinction:** The new Quick Check contains **8 questions TOTAL per student**. Separately, Python shows an **initial mastery grade once a single LG has 8 reached, scored questions in its approved history**. These two different "eights" MUST NOT be conflated.

## 2. Exact current curriculum and banks

The only pilot chapters are **3**, **4a**, and **5a** (not original CPM Chapters 4/5), with **seven current learning goals**:

| Display LG | Data ID | Approved statement |
|---|---|---|
| 3.1 | `ALG1-S3.1` | I can rewrite and simplify exponential expressions using exponent properties. |
| 3.2 | `ALG1-S3.2` | I can multiply and simplify algebraic expressions using the distributive property and explain my reasoning. |
| 3.3 | `ALG1-S3.3` | I can solve and rearrange equations using equivalent steps and explain why my methods work. |
| 4a.1 | `ALG1-S4a.1` | I can recognize, represent, and explain linear relationships using slope and starting value. |
| 4a.2 | `ALG1-S4a.2` | I can determine and write equations of linear relationships using slope, points, tables, and simple situations. |
| 5a.1 | `ALG1-S5a.1` | I can identify and interpret functions using rules, graphs, tables, domain, and range. |
| 5a.2 | `ALG1-S5a.2` | I can use function notation to evaluate functions and find inputs that produce a given output using equations, tables, and graphs. |

Current installed chapter family sets are `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json`, `ALG1_CH4A_FAMILY_SETS_V1.json`, and `ALG1_CH5A_FAMILY_SETS_V1.json`, plus relevant Assessment Scope files, bank routing/consumer contract, and the current portal. **Inspect schema and current install before coding.** Installed family/variant content is the teacher-approved input; do not invent new assessment families when a family is present. Preserve the whole-task/score-unit distinction when multipart items exist.

Chapter 3 instruction is finished but its LGs are still assessed; 4a is linear relationships (8 lessons, 2 LGs), 5a is functions (6 lessons, 2 LGs). Do not let a generic chapter-number parser substitute original CPM Chapter 4 for 4a or Chapter 5 for 5a.

## 3. Current Four-Week storage and source locations

These are **sibling local folders under `~/GitHub/`**, mirrored to connected Google Drive. **Assistant may read the connected mirror or GitHub read-only; never commit/push or write to GitHub automatically.** The teacher installs local GitHub Transfers and syncs manually with GitHub Desktop.

- `Algebra1_FourWeek_Tool/` — local Four-Week app and bank consumers.
  - `app/server.py` — HTTP integration/endpoints (inspect current).
  - `app/fourweek_me.py` — request/return/teacher review/approved revisions.
  - `app/fourweek_me_mastery.py` — deterministic current grading policy.
  - `app/fourweek_me_reporting.py` — Learning Progress, email model, letter/bars and sender/PST exports.
  - `app/fourweek_public_pages.py` — current public personal-page refresh.
  - `app/test_fourweek_me.py`, `test_fourweek_me_reporting.py`, `test_fourweek_public_pages.py`, `test_fourweek_powerschool_export.py` — preserve regression coverage.
  - `portfolio/fourweek_me.js`, `fourweek_me_reporting.js`, `fourweek_me.css`, `fourweek_me_reporting.css`, `portfolio.js` — actual M&E and reporting UI; `portfolio/index.html` is the entry.
  - `banks/data/` and installed bank UI/CSS — source questions/variants, bank routing, MathJax and diagrams.
  - `data/fourweek_assessment_plans.json` — the seven goals and their supporting skills.
  - Inspect the installed Personal Practice selection/renderer and the existing Assessments/Quick Check builder before reusing them; do not assume an old `CPM_Tools` relative path exists unchanged in the Four-Week copy.
- `Algebra1_FourWeek_Portfolio/` — PRIVATE current scans, AI request/returns, reviewed revisions, and mastery evidence. **Do not reset, translate, duplicate, or replace approved data as part of the Quick Check Builder.**
- `Algebra1_FourWeek_Contact/` — PRIVATE authoritative student identifiers, printed names/preferences, rosters, contacts. Current student population is **78**: 1st Hour **25**, 3rd Hour **23**, 6th Hour **30**. Do not put any private data into the handoff or public repo.
- `algebra/` — publicly synchronized GitHub Pages content (`student_practice_builder/`, personalized pages, agenda). **Do not build the new teacher Quick Check as a public website.** Page regeneration is an explicit teacher action followed by teacher GitHub Desktop sync.
- `maps_memories/standards/algebra1_fourweek/` — this handoff and the original Four-Week Big Picture.
- `memories/Curriculum_Philosophy.txt` — canonical installed-bank approval, learning/evidence boundary and transfer philosophy.
- `maps_memories/standards/portfolio_grading/ALGEBRA1_GRADING_AND_LEARNING_PROGRESS_LOCKED_20261205.md` — general historical grading/progress design. It predates the newer **pilot-specific** rules listed next.

## 4. M&E: what is now built and should be preserved

**Six private approved records** were observed in the current Four-Week `Mastery_Evidence/assessments/` mirror on December 7. Four are the teacher's recent Quick Checks on **Dec 1, 2, 3, and 4** (observed intake student counts 68, 73, 68, 63 respectively); two are from November. The teacher explicitly REJECTED an automatic bulk historical-evidence migration. Instead, they personally ran saved scanned PDFs through the **new tool** as test cases, corrected/reviewed, and approved the results. Never propose a migration as the next step. On resumption, trust the latest *live* private store, not these snapshot counts.

Current flow:

1. **Scan Evidence**: upload scanned PDFs; AI Request ZIP built with scan-specific instructions; save-dialog destination rather than forcing Downloads. Assessment label/date can be optional.
2. **Review AI Return**: load self-contained AI Return ZIP (not dependent on a retained request file); automatically associate students/scans/question identities; use the full student-by-student, question-tile view to review R/Y/G/N, transcription and solution; flag real ambiguities, **not simply a blank student response**; skip whole-return rejection merely because HTML is empty.
3. **Reviewed Evidence**: same editable review-style view, including corrections of previously approved ratings/solutions/LG mappings; corrections create a NEW REVISION of the SAME assessment, not a second evidence attempt; prior revision privately recoverable. The user previously reset test data and re-imported the returns; do not offer a new reset without being asked.
4. **Approved per-question record**: store exact `question_id`, `ryg` (`R`, `Y`, `G`, or `N`), `transcription_html`, and `solution_html`; supporting provenance includes student identity, assessment/run ID, question catalog/LG mapping, source PDF/pages, scan fingerprint and review revision. Use existing schema rather than introducing parallel formats. AI proposes ratings/transcriptions/solutions only; teacher overrides; **Python alone recalculates grades after approval**.
5. **Blank response rule**: if a question was reached but the student did not answer, teacher-reviewed **R** counts as **0** even when transcription is blank; true **N/unreached** is excluded. Unresolved/uncertain is excluded rather than automatically Red. Do not require nonempty HTML to count an otherwise approved reached R/Y/G question.
6. **Current Mastery**: recalculate from approved evidence automatically on opening (no class filter, search, or manual recalculation button in the simplified version). Report grouped by classes and students.

**Current pilot Python mastery contract (implemented and verified in `app/fourweek_me_mastery.py`):**

- One reached, eligible, **teacher-approved scored question per LG** is the unit; approved revision replaces earlier revision; one question counts once.
- `G = 100`, `Y = 60`, `R = 0`; `N` and unresolved ignored.
- `0–7` scored items for an LG: **Too Soon**.
- `8–14` scored items: **Initial grade**, averaging the available reached/scored history. This initial grade does NOT require 3 assessments.
- `15+` reached/scored items but fewer than 3 independent assessments: **Initial grade** using the latest 15.
- `15+` reached/scored items AND at least 3 independent assessment runs: **Established rolling grade**, latest 15 per goal.
- Current percentage and supporting counts come from Python. No grade updates from mere practice, scans without review, or time decay.
- Reporting letter-grade conversion uses **I (Incomplete) below 50% instead of F**; other cutoffs should be read from current code rather than reverse engineered. Do not alter thresholds during the Quick Check Builder task.

**Reporting/email recently built and user-tested:** two-sided Chapter Learning Progress handouts (original five-box/half-box bar style, letter grades and supporting I Cans); editable familiar email class grid; auto-saved/explicitly saved Weekly Class Message; student-name identification inside email; recipient match from existing full private Contact directory (78/78 student IDs); optional guardians/support staff; private Google Sender export with a separate manual send process; a 6-file PowerSchool PST CSV ZIP for LG 3.1 and 3.2 across the three classes; **Refresh Current Student Pages (Local)** now moved to the top of Email Progress Reports; GitHub Desktop sync is manual. This is a working pilot, not a guarantee that every real-world mail send has been verified. Preserve all of it and do not refactor during the Quick Check build.

**Public/student page fixes recently applied:** new Four-Week Chapter 3/4a/5a Practice Bank pools, not the old Chapter 3 pool; bank variants only; refreshed personalized evidence links; MathJax delimiter correction; omit misleading student-facing `Review pending` badges; when a question prompt is absent in older returns, show a safe source-backed `Given` only if explicitly supported by saved solution rather than inventing the original printed prompt; student names do not go into publicly rendered pages. Existing public pages require the teacher's manual refresh and GitHub Desktop sync; do not mutate their content as a hidden side effect of building assessments.

## 5. Implementation direction — deliver a minimal but real Quick Check Builder

**Start by inspecting real code, do not ask for uploads already in the local mirror.** Verify current `server.py`, M&E UI, installed bank schema/selection scopes, existing Assessment Builder print/scan architecture, and the current Personal Practice personalization engine. Copy the existing CSS, MathJax/figure rendering and scan packet format. Build in the current M&E app rather than creating another app/module.

The first working draft should support:

1. Teacher specifies/selects chapter / eligible learning goals, class scope, assessment date/label and (when required) the one outstanding rule for allocation among 8 slots; sensible initial behavior must not silently invent teacher-approved quotas.
2. Python uses approved student evidence and the pre-existing personalization decision logic to find useful reassessment targets; it selects **exactly eight** bank-authored assessment questions/variants **for each selected student**. Preserve mathematical diversity and no trivially duplicated questions for the same student. Do not use an LLM to generate/number-swap questions during routine builds.
3. Build private, stable assessment run IDs and per-student question manifests with exact bank family/variant, LG ID, prompt, answer, worked solution, and printed question order; teacher can inspect/correct selection before finalizing. All questions must be traceable through the scan/AI-return workflow, including personalized question order.
4. Print/PDF must be US Letter, readable, scan-friendly, personalized, and aligned with established duplex/alternating-header conventions. Use existing local PDF renderer, graph tool, generic rectangles where needed and installed CSS, not hand-drawn replacements. Verify fonts/MathJax and visuals by rendering pages; no fake/guessed diagrams. Teacher answer key/solutions available privately.
5. The final assessment is NOT automatically approved evidence. Connect the generated assessment's source map to **Scan Evidence -> AI Return -> teacher review -> approved question-level evidence -> Python mastery -> reporting**. Repeated imports/corrections cannot double-count an assessment. Source runs should persist even if a teacher makes a separate later Quick Check; makeup/new event gets distinct run identity.
6. Teacher test path: build for **one student**, examine exact question/LG mix and print, then build for **one class**, then verify all 78 students; dry-run deterministic selection and scan mapping before touching any live evidence. Provide a single GitHub Transfer ZIP with complete working patch and tests, not a loose generator or files.

**Recommended first next-chat action:** inspect source, present a short description of the current candidate selection flow, clarify *only if necessary* the eight-question allocation rule (if missing from the installed implementation), then complete a teacher-testable first draft. Do not spend time repeating answered questions or diving into unrelated Portfolio reconstruction.

## 6. Non-drift rules established in conversation (these override stale notes)

- **INSTALLED BANK = TEACHER APPROVED**. The December 6 Big Picture contains older boilerplate saying an installed bank family might still need approval; the teacher explicitly overruled that for the current Four-Week Tool on December 7. Don't repeat the old status caveat. Do not change actual bank content or data provenance while implementing the builder.
- Practice is NEVER assessment evidence. Practice Bank is not Assessment Bank. Personalization *logic* can be reused; content must be sourced from the correct role-specific bank.
- Teacher has explicitly rejected a proposed historical-import project. Do not reintroduce it: the teacher will reprocess scans with the live tool as needed.
- Existing approved records should never be wiped because of a new build, and a corrected review is a replacement revision, not an additional assessment.
- Existing stored source questions and numerical variants are preferred. Do not invent new everyday problems, arbitrary coefficients, wrong diagrams or homemade math renderers. Correct content and faithful visuals matter more than a superficial claim that QA passed.
- Respect original question IDs, correct answers, problem/worked-solution HTML and correct LG labels. Maintain printable preferred names privately.
- Avoid unrequested UI explanation walls, redundant fields, labels and giant review lists. The teacher prefers the compact, familiar student-by-student review with question tiles and direct edits.
- One work focus at a time, with minimal redundant questions. The user wants a **working builder next**, not another whole-system architecture redesign.
- Source access: mirror is accessible via connected Google Drive; GitHub may be inspected read-only; never auto-write/commit/push/pull/sync. App/Portfolio/Contact local sibling folders and private data must not be put into public `algebra/` or a public handoff ZIP.
- Any repo/code changes delivered as **one tested Local Only GitHub Transfer ZIP** using current `github_transfer / 3` where applicable, with only the ZIP linked at very TOP and BOTTOM. No separate artifacts/components unless explicitly requested. Teacher applies via `Apply Curriculum Transfers — Local Only` and manages GitHub Desktop.

## 7. References and source precedence

1. **This December 7 handoff** for latest implementation status, current builder next step, current pilot grading and installed-bank approval rule.
2. **Current live installed Four-Week source files and tests**, fetched from mirrored local tree; inspect them rather than assuming prior sample copies are latest.
3. `memories/Curriculum_Philosophy.txt` for installed-bank approval and learning/evidence philosophy.
4. `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md` and `ALGEBRA1_FOURWEEK_NEXT_CHAT_HANDOFF_20261206.md` for original curriculum/scope/history. Their dated *implementation status, original next step, historical migration work order, and older approval boilerplate are superseded here*.
5. `maps_memories/standards/portfolio_grading/ALGEBRA1_GRADING_AND_LEARNING_PROGRESS_LOCKED_20261205.md` for original general grading architecture, with this pilot's later 8-item Initial and 15-item Established overrides taking precedence.
6. Installed `banks/data/ALG1_BANK_CONSUMER_CONTRACT_V1.json` and Chapter 3/4a/5a family sets and Assessment Scope files for field names, family/variant structure, correct role and source provenance. The old consumer contract's `PENDING_TEACHER_REVIEW` boilerplate must not override the explicit installed-bank rule.
7. Existing teacher personalization code, scan packet/assessment rendering, report exports, and actual regression tests. Read these before writing replacements.

## 8. Copy-and-paste next-chat prompt

> Read `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_ME_QUICKCHECK_NEXT_CHAT_HANDOFF_20261207.md` fully, then inspect the CURRENT mirrored Four-Week Tool M&E, Personal Practice selection logic, installed Assessment Bank, and existing assessment/duplex renderer. Continue the M&E build by adding a **personalized eight-question Quick Check Builder inside M&E**. Exactly 8 questions TOTAL per student, evidence-driven personalization reused from Personal Practice, but assessment questions and variants must come ONLY from the installed teacher-approved Assessment Banks. Each student needs a stable source map so the existing scan -> AI Return -> teacher review -> Python mastery workflow recognizes their exact questions. Preserve initial mastery after 8 scored items per LG and rolling 15, all existing reviewed evidence, reporting, emails, private contacts and public-page rules. Do NOT reintroduce historical migration or extra bank approval gates. If the eight-slot LG allocation is not specified in the installed code, discuss that one decision only; otherwise build the teacher-testable first draft and return a single verified Local Only GitHub Transfer ZIP. No GitHub writes or unrelated rebuilds.

**END — December 7 M&E / Quick Check Builder handoff.**
