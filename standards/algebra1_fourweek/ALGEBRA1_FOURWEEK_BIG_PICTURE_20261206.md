# Algebra 1 Four-Week Pilot — Big Picture and Non-Drift Contract

**Recorded:** 2026-12-06  
**Scope:** This particular Algebra 1 four-week pilot, not all CPM Tools courses or the future second-semester curriculum.  
**Status:** Durable record of decisions the teacher explicitly made in conversation. Implementation statuses below are observations, not claims that unfinished features are operational. This document does **not** overwrite the locked December 5 Python simulator, source question banks, original scans, student grades, or existing general philosophy.  
**Next-chat companion:** `ALGEBRA1_FOURWEEK_NEXT_CHAT_HANDOFF_20261206.md` in this directory.

## 1. The unifying philosophy

> Instruction creates opportunities to learn; assessment collects evidence; the portfolio organizes that evidence over time; and the grade communicates the best current professional judgment of what the student actually understands.

This sentence comes from `~/GitHub/memories/Curriculum_Philosophy.txt`. In the agreed pilot implementation, the **teacher-approved deterministic Python rule** will calculate the grade numerically from reviewed, eligible question evidence; the teacher controls disclosure/publishing, but does not have to approve every recalculation or plotted point.

**Hard boundaries (do not renegotiate or silently reinterpret):**

1. **Practice creates learning; practice is strictly practice.** Personalized practice, practice worksheets, student website practice, stations, task cards, classroom activities, and practice-bank content do **not** automatically or implicitly become Portfolio grade evidence. Do not propose otherwise unless the teacher explicitly asks to revisit this.
2. **Assessment collects evidence.** Approved Quick Checks, Checkpoints, Tests, and appropriate final-exam questions may supply graded evidence if actually assessed and mapped to a learning goal. Assessment format alone does not approve an unreviewed bank variant.
3. **One authoritative approved question family/variant and stable assessment identity.** Preserve original family ID, variant ID, answer, LG identity, assessment run, date, actual question content, source provenance and review/eligibility flags. Do not substitute a superficially similar question or invent an ID as if it always existed.
4. **A question bank is source content, not automatically a working Assessment Builder.** Existing builders must use the approved families and output an auditable question/assessment identity. Do not redesign builders until bank and prior Portfolio data mapping are understood.
5. **Existing approved source/CSS/renderer wins over re-creation.** Copy and fix carefully; no new bank design, generic renderer, homemade graph system, or unsolicited tool rewrite. Reuse the offline math/visual tools, existing CSS, question family schema and teacher review workflow.
6. **No destructive migration.** Original scans, prior grading artifacts, original question-bank source, teacher approvals and old course apps stay unchanged. The pilot has separate files and separate storage roots.
7. **One discussion topic at a time.** The teacher is deliberately deciding the implementation step-by-step. State the current step, inspect sources, present findings and wait for teacher direction before changing unrelated components.
8. **One ZIP per code/repository deliverable.** For Curriculum Build changes use a single GitHub Transfer ZIP under the current `curriculum_transfer/3` contract, local-only, no assistant GitHub commits/pushes/pulls. Link the same ZIP at top and bottom of the response. Never present separate component files unless requested.

## 2. Project purpose and semester scope

- A **separate** local Algebra 1 application supports the **remaining four weeks** of the current semester. It is both an operational tool and a safe pilot for ideas; the second-semester curriculum is rebuilt separately from a blank curriculum state while reusing proven **tools**.
- **Chapter 3 (Simplifying and Solving):** instruction is considered finished; continue reassessing/reporting LG 3.1, 3.2 and 3.3.
- **Chapter 4a (Linear Relationships):** redo/trim old Chapter 2. **Eight new lessons, two LGs.** Combine the old 2.2 and 2.3 directions into one second goal and reduce lengthy real-world modeling.
- **Chapter 5a (Functions):** revisit old Chapter 1. **Six new lessons, two LGs.** Original LG 1.2 becomes new LG 5a.1. New LG 5a.2 emphasizes function notation: evaluate functions from equations, tables and graphs; solve for input from tables and graphs (including nonlinear functions and multiple graphical solutions); solve `f(x)=b` **algebraically only for linear equations**.
- We expect **roughly 16 assessment opportunities** over the four weeks (not an approved day-by-day calendar). Chapter 4a and 5a lessons will be newly assembled using the copied, improved Modified Lesson Builder, not pasted directly from old CPM lessons.
- For the current marking period, **all seven LGs are intended PowerSchool grades**: 3.1, 3.2, 3.3, 4a.1, 4a.2, 5a.1, 5a.2. The marking period initially contained Chapter 3 data. A recent linear-relationships assessment may be candidate starting evidence for 4a, contingent on source/question review.

### Exact approved LG statements / IDs in pilot Assessment Plans

| Reporting goal | Current pilot record ID | Approved statement |
|---|---|---|
| LG 3.1 | `ALG1-S3.1` | I can rewrite and simplify exponential expressions using exponent properties. |
| LG 3.2 | `ALG1-S3.2` | I can multiply and simplify algebraic expressions using the distributive property and explain my reasoning. |
| LG 3.3 | `ALG1-S3.3` | I can solve and rearrange equations using equivalent steps and explain why my methods work. |
| LG 4a.1 | `ALG1-S4a.1` | I can recognize, represent, and explain linear relationships using slope and starting value. |
| LG 4a.2 | `ALG1-S4a.2` | I can determine and write equations of linear relationships using slope, points, tables, and simple situations. |
| LG 5a.1 | `ALG1-S5a.1` | I can identify and interpret functions using rules, graphs, tables, domain, and range. |
| LG 5a.2 | `ALG1-S5a.2` | I can use function notation to evaluate functions and find inputs that produce a given output using equations, tables, and graphs. |

**Numbering note:** Chapter display labels and lesson numbers are **4a** and **5a**, not the old CPM textbook Chapters 4 (Systems) and 5 (Sequences). Do not silently route new 4a questions to original Chapter 4 bank. Do not rename existing LG 3 IDs. Actual goal records are in `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` (installed via the pilot transfer).

### Chapter 4a lesson outline (approved)

| Lesson | Topic | Student I Can (current pilot wording) |
|---|---|---|
| 4a.1.1 | Recognizing Linear Relationships | I can identify constant change in tables, graphs, and equations. |
| 4a.1.2 | Finding Slope | I can calculate slope from graphs using rise over run, including negative slope. |
| 4a.1.3 | Slope from Tables and Points | I can calculate slope from ordered pairs, tables, and changes in x and y. |
| 4a.1.4 | Writing y = mx + b | I can identify slope and intercept and write equations from graphs and tables. |
| 4a.2.1 | Rates of Change | I can interpret slope as a rate and compare two linear relationships. |
| 4a.2.2 | Linear Relationships in Situations | I can write equations from simple contexts by identifying the starting value and rate. |
| 4a.2.3 | Equation from a Point and Slope | I can find y = mx + b when given one point and the slope. |
| 4a.2.4 | Equation from Two Points | I can calculate slope, determine the intercept, and write the equation. |

### Chapter 5a lesson outline (approved)

| Lesson | Topic | Student I Can (current pilot wording) |
|---|---|---|
| 5a.1.1 | Functions and Relations | I can identify inputs and outputs and determine whether a relationship is a function. |
| 5a.1.2 | Functions in Multiple Representations | I can identify and compare functions from equations, tables, mappings, and graphs. |
| 5a.1.3 | Domain and Range | I can identify domain and range using tables, graphs, and ordered pairs. |
| 5a.2.1 | Introducing Function Notation | I can interpret f(x), inputs, and outputs and evaluate functions from equations. |
| 5a.2.2 | Function Notation with Tables and Graphs | I can evaluate f(a) and solve f(x) = b from tables and graphs, including nonlinear functions. |
| 5a.2.3 | Solving Function Equations | I can solve f(x) = b algebraically for linear functions and practice with mixed representations. |

## 3. Grading and evidence — current authority and pilot-specific override

**Top authority for grading and progress decisions:**
`~/GitHub/maps_memories/standards/portfolio_grading/ALGEBRA1_GRADING_AND_LEARNING_PROGRESS_LOCKED_20261205.md`

- The December 5 **general isolated simulator** has an early/middle/late **25 / 20 / 15** question-window policy. **The teacher explicitly chose a 15-reached-question rolling window for each pilot LG during these remaining four weeks.** This is a scope-limited FOUR-WEEK decision; do not rewrite the locked general simulator or claim that its 25/20/15 policy was globally revoked. Before production migration, verify the pilot's 15-per-goal configuration with the teacher and the current code.
- Per **reached, scored, eligible question**: **G = 100, Y = 60, R = 0**. **N/unreached is excluded**, not counted as red, zero, or an assessment attempt. These are points for grade calculation; preserve any underlying original question-level feedback/rubric metadata.
- An LG is **Too Soon** until **15 reached questions** exist within the rolling calculation and the reached history spans **at least three independent assessments**. No false zero or plotted percentage before eligibility.
- Once eligible, the LG percentage is the average of the **last 15 reached question point values** (usually display one decimal). A new reached question pushes out exactly the oldest reached question, not all questions from the prior check. New evidence may raise, lower or maintain the grade. Without new reached evidence, no time decay.
- Preserve **all** underlying question history and scanned responses outside the window for audit and regrading. Distinguish raw scores, mapping to R/Y/G, and whether the evidence is approved to count. How to convert previously scored legacy work to G/Y/R requires source-backed review, **not** guesswork.
- **One reached question is the calculation unit** in the newly locked model. Older November 23 notes describing one LG color per entire Quick Check, holistic averaging, percentage-band avoidance or a nine-state transition ladder are **historical and not current instructions** for this pilot. Do not group question parts into extra votes without verified authoring/identity rules; how multipart bank tasks map to scored reached questions must be inspected rather than assumed.
- Python computes numeric scores automatically from verified data; teacher reviews and explicitly controls email, public publishing and PowerSchool exports. Do not silently convert a numeric percentage into an unapproved letter-grade cutoff. If the PowerSchool letter/number mapping is needed, surface that separately.
- Five-square/half-bar display is a **reporting presentation**, not the grade engine. The teacher said they will verify how half-bars are actually implemented. Do not automatically add half a bar for improvement or derive grades from bar fills without that verification.
- The approved **Learning Progress** report design is still a prototype unless verified as wired in the pilot: chapter-specific 0-100 graph; each LG advances one x-position only on a new scored reporting update; no elapsed-week blanks; 18 grid positions; distinct line styles; score/previous report change; teacher-reviewed disclosure. See the December 5 locked handoff for the precise paper/email/personal-page design and technical privacy requirements.

## 4. Bank architecture and quality rules — preserve provenance

Sources to reread before changing banks:
- `ALGEBRA1_BANK_CONSUMER_CONTRACT_20261122.md` (2026-11-22 V6–V11 notes, find in Google Drive mirror / `maps_memories`), and machine-readable `CPM_Tools/banks/data/ALG1_BANK_CONSUMER_CONTRACT_V1.json`.
- The installed `Algebra1_FourWeek_Tool/banks/` copy (most current pilot source), with original `CPM_Tools/banks/` available for comparison, **read-only**.
- Current Chapter 3 QA and source artifacts (verify live locations and hashes first; historical notes may be stale): `ALG1_CH03_FAMILY_SETS_V2.json`, `ALG1_CH03_ASSESSMENT_SCOPE_V3.json`, `CH03.json`, the bank QA ledgers; browser files such as `banks/algebra1/assessment.html`, `practice.html`, `bank_v2.js` / `bank_v2.css`.

**Bank roles:**
- **Assessment Bank**: chapter -> exact **section LG**; separate **core/Direct Skills**, **test-only Multiple Choice**, and optional **Extensions**. Preserve intended use and eligibility.
- **Practice Bank**: chapter -> exact **lesson**; lesson Direct Skills can produce purposeful practice and earlier-lesson spirals, **never grade evidence**.
- **Authentic CPM Review & Preview**: original textbook source problems stored separately with their original identifiers. Never mislabel new spirals as textbook Review & Preview; do not fabricate originals.
- A **family** is a meaningful task; multipart subparts are not automatically distinct tasks, and arbitrary numerical swaps are not genuinely new families. The bank contract's whole-task timing/quality convention does not by itself determine the rolling score unit; inspect the assessment schema separately.
- Variants can be fewer than twelve; do not pad with duplicates. Teacher-review candidates remain `PENDING_TEACHER_REVIEW`/ineligible until actually approved. A bank display does not confer assessment eligibility.
- Preserve offline MathJax and approved CSS; fractions, tables, graphs, and answers must actually render correctly. Verify mathematical correctness, diagram fidelity, unique MC distractors/keys, family/variant identity and no near-duplicate prompts in one assembled assessment.
- Old CPM **Chapter 4 = Systems of Equations** is **not** new **Chapter 4a = Linear Relationships**. Old Chapter 2 is a potential **content/source** for 4a; original Chapter 1 is a potential content/source for 5a. New 4a/5a banks must use the Chapter 3 bank's **schema and browser behavior**, not blindly reuse IDs, topics, or approval flags from unrelated original chapters.
- The teacher says **Chapter 3 bank needs some fixes** but has **not yet enumerated them**. Next chat should first inspect the actual current bank and ask for/discuss concrete findings one at a time. Do not invent fixes, rewrite questions, or start building 4a/5a without this review.

## 5. Physical locations and intended ownership

These are separate siblings under `~/GitHub/`, synced/mirrored into connected Google Drive. They are **not** instructions to commit private folders to GitHub online.

| Location | Ownership | Current status |
|---|---|---|
| `~/GitHub/Algebra1_FourWeek_Tool/` | Independent local app; eight copied modules, banks, CSS, math tools, config | Created; copied app starts and displays workspace in browser; Dock launcher installed. Most module workflows not individually tested. |
| `~/GitHub/Algebra1_FourWeek_Portfolio/` | Private original scans, assessment runs, question-level evidence, grading history, report/export data | Folder created; data translation/migration **not performed**. |
| `~/GitHub/Algebra1_FourWeek_Contact/` | Private rosters, student identities/IDs, contacts, seating charts, and appropriately restricted student-support data | Folder created; internal design and source import **not yet verified**. |
| `~/GitHub/algebra/` | Existing GitHub Pages website: practice builder, personal pages, Planner's `agenda/index.html`, and potentially new `simulations/` | Existing published repository. Simulations folder is a proposal, **not** built. Public repository: never publish scans/rosters/private grades by accident. Teacher syncs manually via GitHub Desktop. |
| `My Drive/~Curriculum/__MAPS_Courses/Algebra 1/` | Finished lesson resources, student PDFs, activities and teacher materials | Existing `ch_03/`, `ch_04/` observed. Need to confirm chapter-folder naming for new **4a / 5a**; do **not** overwrite old `ch_04/` or assume `ch_05/` exists. |
| `~/GitHub/maps_memories/standards/` | Canonical project decisions, grading handoff, standards, CSS references and this big-picture memory | Durable local file source, mirrored to connected Drive. |

The Planner already publishes the **student agenda** to the existing `~/GitHub/algebra/agenda/index.html`; do not build a second publisher. Confirm the copied Planner's private saved state stays independent. Application CSS and renderers are bundled within the Tool folder; `maps_memories` stores the styling rules/approved direction. Finished curriculum stays in Google Drive, not a duplicate in the app. Portfolios and rosters stay separate from code/transfers and should have restrictive access.

## 6. The eight existing copied modules (do not reinvent)

1. **Planner** — existing calendar and agenda workflow; same online publication location.
2. **Assessment Plans** — **already changed** in the pilot to display **only Ch 3, 4a, 5a** with 3+2+2 LGs; Ch 3 original data retained; 4a eight lessons and 5a six lessons, supporting skills and lessons open by default, new 4a/5a lesson descriptions in “I can” form. Source: `data/fourweek_assessment_plans.json` and `assessment_plans.js`. Teacher showed the three-chapter view; latest expanding/I-Can transfer was issued, but installation/screen after that exact transfer was not independently confirmed in conversation.
3. **Modified Lesson Builder (Pilot)** — faithful copy first; known improvements deferred.
4. **Visuals & Printables** — exact code/assets copy, **not** links back to old app.
5. **Assessments** — faithful copy first; picker simplification **deferred until after bank and Portfolio mapping**.
6. **Question Banks** — Chapter 3 copied; **next inspect and fix Ch 3**, then create 4a/5a banks with the identical schema and categories.
7. **Mastery & Evidence** — copied existing tool; integration of the newer verified Python rolling engine and retrospective evidence ingestion **not yet done**.
8. **Course Setup** — copied front-end, **requires pilot-specific reconfiguration later**.

Do not mistake a copied/opening module tile for verified end-to-end functionality. The four-week copy initially failed on an unintended JS rewrite; a repair narrowed code changes and the application subsequently launched. The teacher confirmed the Dock icon was installed. Keep the original `CPM_Tools` app intact.

## 7. Approved work order (as of end of current conversation)

1. **Question Banks FIRST**: inspect the working current **Chapter 3** Practice and Assessment banks, question IDs/variants/answers, approval flags, QA notes, and selection scopes; discuss concrete fixes with teacher, one issue at a time. Fix without drifting, then build structurally identical new **4a and 5a** banks aligned to the approved learning goals/lessons.
2. **Portfolio Data Translation SECOND**: inventory historical scans/assessments, especially recent linear relationships work and older Chapters 1/2/3; map original questions to pilot goals, preserve source IDs, review regrading and conversion into verified per-question G/Y/R data. Protect from duplicate events and invented assessment identities. Do not erase originals.
3. **Assessment Picker/Builder improvements THIRD**: only after approved banks and evidence data contract; preserve working builder and update connections/selection rather than building new Quick Checks in chat. Personal practice remains strictly practice.
4. **Operational Python scoring and Learning Progress reporting**: integrate/configure verified rolling engine and graph/report behavior only after accurate evidence flow. Testing precedes any real grade migration or publication.
5. **Other module improvements**: Planner verification, Modified Builder tuning, Course Setup reconfiguration, and the new instructional lessons follow deliberate one-item-at-a-time teacher priorities; do not launch multiple unsolicited rebuilds.

The teacher specifically corrected an earlier assistant proposal: **do not prioritize Assessment Builder changes directly after banks**; **Portfolio data translation comes first**.

## 8. Authority and explicit open questions

**For next-chat research, reopen the exact live files instead of relying on memories/assistant summaries.** Prior memories are clues, not proof of current code. For current files, search the connected Google Drive mirror first; read GitHub read-only if helpful. Preserve original files and send a verified Local Only transfer ZIP only when the teacher requests implementation.

**Precedence within this pilot:** newest explicit teacher instruction on its subject > this record of explicit four-week decisions > December 5 locked grading/progress handoff for numerical/report behavior > approved live Assessment Plans + Bank Consumer Contract for content/selection > universal Philosophy for general pedagogical principles > older experiments/proposals where inconsistent. This does not alter universal philosophy outside the pilot; unresolved contradictions require teacher verification rather than silent reconciliation.

**Not yet resolved / DO NOT ASSUME:**
- Exact Chapter 3 bank repairs requested; need live inspection first.
- Actual assessment-question / multipart-subpart event mapping for the 15-reached-question engine, and faithful conversion from legacy 0–5 or existing review judgments to G/Y/R; teacher review required.
- Portfolio historical scan and assessment identifiers, how source duplicates are detected, how much older evidence legitimately aligns with 4a/5a, and which evidence is approved to regrade.
- Production compatibility of the copied picker, native Portfolio backend, private-root data stores, and current 4a/5a goal IDs; do not claim working end-to-end before tests.
- Exact half-bar presentation/PowerSchool letter mapping; teacher said they will verify the bar system. A percent is **not** automatically converted into a letter without a separately approved mapping.
- Final curriculum Drive folder names for 4a/5a, exact 4-week calendar, final exam contents, scan/regrade import plan, student-page publication permissions.
- Appropriate protection for contact/support records and public personal pages. Never publish private evidence to GitHub Pages merely because a folder path exists.

## 8A. Locked design direction: AI's role AFTER the Course Tool is complete (2026-12-06)

**Decision, not implementation claim.** See the reusable cross-course standard: `maps_memories/standards/CURRICULUM_TOOLS_AI_ROLE_AND_CONTENT_REUSE_STANDARD_20261206.md`. This is the long-term target for the Four-Week Tool and future semester course tools. The current pilot still has unfinished connections, especially the historical Portfolio migration, assessment assembly, grading pipeline, and progress reporting. This section does **not** announce those features as operational or change the approved work order above.

**The daily application must be the workhorse; AI is a specialist, not the daily production engine.** Once the system is built and reviewed, ordinary warm-ups, lesson materials, Examples/You Try It, practice, task cards, stations, rounds, projection sets, personalized practice, approved assessments, answer keys, number swaps, and routine reporting are assembled from existing, teacher-approved content and deterministic local tools. Do not require a ChatGPT conversation or a new AI response to recreate a routine day's materials.

**Practice Builder and Personal Practice — explicit HARD source rule:** Both the existing Practice Builder and student Personal Practice experience use the **already-created, teacher-approved Practice Bank content**: authored question families, their reviewed variants, and only those permitted number/value swaps that deterministic rules can generate and validate. Their selections must respect learning goals, previously taught skills, teacher choices, and appropriate spiral/repetition rules. They must **not** call AI to invent new routine problems during a student session or routine worksheet build, and must not silently substitute an unreviewed AI-made question for an approved question. The local teacher tool may assemble/offline-generate; a student website may serve teacher-published approved material online. This is a *content-origin and AI-independence rule*, not a claim that every hosted student page works without an internet connection. **Neither Practice Builder nor Personal Practice creates Portfolio grade evidence.** Practice stays practice.

**Assessments:** Builders select identifiable approved Assessment Bank families and allowable verified variants, while recording exact assessment/question identities and provenance. A newly generated family requires teacher review before evidence eligibility; do not let AI invent unreviewed scored assessment questions behind the scenes. Assessment evidence, unlike practice, may enter Portfolio after the assessment and scoring workflow's checks.

**Scanned assessment grading is the principal expected recurring AI-assisted workflow.** AI may read students' handwritten mathematics, interpret reasoning, propose question-level G/Y/R/N judgments, and draft constructive feedback. Maintain the original scan, exact question identity, transparent uncertainty, and teacher review/override. AI does **not** independently set learning-goal numeric grades, change the R/Y/G values, invent reached evidence, choose eligibility windows, or publish grades. Reviewed eligible evidence enters the private Portfolio; **local Python** executes the teacher-approved grading policy and produces the resulting numbers. The teacher decides when grades/reports are communicated or exported. The Four-Week-specific 15-reached-question/three-assessment/G=100,Y=60,R=0,N-excluded rules remain controlled by Section 3 and the December 5 locked policy; no cross-course standard may change them implicitly.

**Portfolio-driven operations:** Once integrated, the local tool calculates and displays progress, identifies previously taught priorities for retrieval, supports Q4-style weak-skill selection, and prepares student communication/PowerSchool exports under the approved privacy and teacher-publication rules. Optional AI may interpret larger instructional patterns or suggest reteaching, but may not become a dependency for routine calculations or question selection.

**Use AI deliberately for work that really needs it:** creating *new* families/contexts/lessons/labs/simulations, improving and quality-reviewing existing content, investigating nonroutine instructional problems, interpreting handwritten assessment evidence, and designing new capabilities. Teacher approval and canonical promotion precede ordinary reuse. Do not confuse quality passing with teacher approval.

**Anti-drift test for each new feature:** (1) Can an existing approved Bank record, saved template, permitted deterministic variation, rule, or renderer do this? Then use it without AI. (2) Does this task require novel instructional judgment or understanding of a student's actual work? Then AI may assist, with human review. (3) Would AI introduce a new hidden dependency, an unreviewed question, or a private-data leak? Then redesign the boundary before shipping.

## 9. Reference source checklist

Read these exact authoritative assets (or live revisions) before relevant work:

- `~/GitHub/memories/Curriculum_Philosophy.txt` — universal learning/instruction/practice/evidence principles.
- `~/GitHub/maps_memories/standards/portfolio_grading/ALGEBRA1_GRADING_AND_LEARNING_PROGRESS_LOCKED_20261205.md` — locked December 5 math/graph policy + simulator source locations.
- `ALGEBRA1_PORTFOLIO_GRADING_PHILOSOPHY_V1_20261123.md` — *historical*, superseded where conflicting by December 5.
- `ALGEBRA1_BANK_CONSUMER_CONTRACT_20261122.md`, `CPM_Tools/banks/data/ALG1_BANK_CONSUMER_CONTRACT_V1.json` — bank roles, question approval/provenance/math/QA.
- `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json`, `Algebra1_FourWeek_Tool/assessment_plans.js` — pilot scope, current I Can statements, current UI.
- `CPM_Tools_2/pilot/rolling.py`, `CPM_Tools_2/pilot/semester.py` and tests; locked snapshot under `maps_memories/standards/portfolio_grading/source_snapshots/rolling_25_20_15_20261205_v1/` — isolated engine, not production grading.
- `Algebra1_FourWeek_Tool/banks/` and originals in `CPM_Tools/banks/` — current/question-level content and review state. Verify before editing.
- Curriculum Transfer installer/approved roots: `~/GitHub/memories/Tools/curriculum_transfer/` — package format and permitted roots.
- `maps_memories/standards/CURRICULUM_TOOLS_AI_ROLE_AND_CONTENT_REUSE_STANDARD_20261206.md` — cross-course locked direction for approved-content reuse, especially Practice Builder and Personal Practice, and the human/AI/Python division of work.

**End-of-chat resume point: INSPECT CHAPTER 3 QUESTION BANK; do not change files until findings have been discussed with the teacher.**
