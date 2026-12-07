# Algebra 1 Four-Week Tool - Chapter 4a Instructional Component Banks - NEXT CHAT HANDOFF

**Prepared:** 2026-12-06 (America/Detroit)
**Project:** Textbook Extraction / Curriculum Build, Algebra 1 Four-Week Tool
**Current objective:** Finish the first usable draft of FOUR remaining Chapter 4a instructional banks: (1) Launch / Explore, (2) EX / YTI, (3) Learning Focus / Notes, and (4) Smarty Pants.
**Status of this document:** Handoff only. No bank or application files are modified by this transfer.
**Most recent teacher decision:** These four instructional banks are expected to be easy to review and modify when the teacher assembles each lesson. Their first pass must be correct, purposeful, complete enough to use, and editable, but does NOT require repeated polish/three-pass quality cycles before the teacher can begin making lessons. The Assessment Bank carries a HIGHER initial quality bar and must remain strong and reliable from the outset.

## 0. Read this before doing anything else

In the fresh chat, the assistant should:

1. Read this entire handoff and the current live `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md`.
2. Read the new general operating standard `maps_memories/standards/CURRICULUM_TOOLS_AI_ROLE_AND_CONTENT_REUSE_STANDARD_20261206.md`, if the previous documentation transfer is installed, and `memories/Curriculum_Philosophy.txt`.
3. Inspect the CURRENT mirrored `Algebra1_FourWeek_Tool` files, particularly the actual Chapter 3 Launch, EX/YTI, Notes and Smarty Pants bank sources, their JS/CSS/print behavior, chapter selectors, teacher-review status, and exact source schemas. Also inspect the current `data/fourweek_assessment_plans.json` and Chapter 4a Practice/Assessment bank. The connected Google Drive mirror is the first source lookup, NOT a reason to request redundant uploads.
4. Use the four existing Chapter 3 component bank systems as implementation patterns. Add new **Chapter 4a records** and only the minimal routing/data-loader changes required to make them selectable and reviewable. Do not create duplicate bank frameworks or a new visual style.
5. Build all four requested Chapter 4a instructional banks in the fresh chat. Deliver **ONE verified GitHub/Curriculum Transfer ZIP** for that build, not separate component files. Avoid extraneous changes to the rest of the application.

This handoff supersedes the old November handoffs' "NEXT ACTION" instructions wherever they described work that was already done. Those old documents remain useful for understanding the bank designs and styles, not as a command to rebuild Chapter 3.

## 1. The teacher's exact new priority - HARD

> "actually finish the launch, ex/yti, learning focus, and smarty pants bank. but lets do in a fresh chat so we don't max out. these banks can be modified easily as I build each lesson. My plan is to check them and modify before I make a lesson, so these don't need to perfect on the first run, whereas the assessment bank should be pretty solid to start with."

Interpretation:

- Build a **usable first pass for all eight Chapter 4a lessons** in each of the four named instructional banks, with enough teacher-selectable content to begin daily lesson assembly.
- They must be **mathematically correct and pedagogically appropriate**. "Editable later" is NOT permission for incorrect answers, missing diagrams, unusable HTML, broken links, implausible contexts, or careless placeholder cards.
- Do NOT spend this next chat on repeated quality passes attempting publication-level perfection on every instructional card. After the banks are functional, stop and let the teacher review/adjust components as they actually build lessons; targeted quality passes can happen later.
- The **Assessment Bank is different**: it collects evidence, so stable question identity, complete solutions, correct keys, valid difficulty/representations and strong initial QA are essential. Do not water down its standard or substitute an unreviewed instructional card as graded evidence.
- Teacher changes to selected lesson components should be possible without rewriting a canonical source or silently changing previously delivered student work. Inspect how the Modified Lesson Builder currently handles choosing and editing bank content. Do not claim it works unless tested; if a needed edit feature is missing, identify the narrow fix as a separate follow-up after the bank content build, unless it is a blocker to reviewability.

## 2. Current Four-Week pilot scope - do not drift

The separate local application is `~/GitHub/Algebra1_FourWeek_Tool/`, mirrored to connected Google Drive. The application has separate sibling private data roots `Algebra1_FourWeek_Portfolio` and `Algebra1_FourWeek_Contact`. The Four-Week chapter map includes finished-for-instruction Chapter 3, newly authored **Chapter 4a = Linear Relationships** and later **Chapter 5a = Functions**.

**DO NOT confuse the new teacher-authored Chapter 4a with original CPM Chapter 4 (Systems).** The original CPM Chapter 2 can inform 4a instructional ideas, but original textbook questions, titles, and provenance must not be mislabeled or copied verbatim. Chapter 5a is outside this handoff's build scope.

Approved Chapter 4a learning goals:

- `ALG1-S4a.1`: "I can recognize, represent, and explain linear relationships using slope and starting value."
- `ALG1-S4a.2`: "I can determine and write equations of linear relationships using slope, points, tables, and simple situations."

Approved lesson map and lesson-level I Cans (read exact current source before using them in data):

| Lesson | Topic | Lesson I Can |
|---|---|---|
| 4a.1.1 | Recognizing Linear Relationships | I can identify constant change in tables, graphs, and equations. |
| 4a.1.2 | Finding Slope | I can calculate slope from graphs using rise over run, including negative slope. |
| 4a.1.3 | Slope from Tables and Points | I can calculate slope from ordered pairs, tables, and changes in x and y. |
| 4a.1.4 | Writing y = mx + b | I can identify slope and intercept and write equations from graphs and tables. |
| 4a.2.1 | Rates of Change | I can interpret slope as a rate and compare two linear relationships. |
| 4a.2.2 | Linear Relationships in Situations | I can write equations from simple contexts by identifying the starting value and rate. |
| 4a.2.3 | Equation from a Point and Slope | I can find y = mx + b when given one point and the slope. |
| 4a.2.4 | Equation from Two Points | I can calculate slope, determine the intercept, and write the equation. |

Supporting skills for 4a have already been expanded across the Practice/Assessment bank. Do not invent a competing skill map; read it from the current `fourweek_assessment_plans.json` and 4a family records.

## 3. Current bank progress as of handoff - distinguish delivered from installed

The assistant has already produced the following **GitHub Transfer ZIPs** during this conversation. These are delivered artifacts, not proof the teacher applied every transfer or that the live Mac version was retested after installation:

1. `Algebra1_FourWeek_Ch4a_Linear_Relationships_Practice_Assessment_20261206_GITHUB_TRANSFER.zip`: first Chapter 4a Practice/Assessment family bank, eight lesson scopes and two assessment LGs; navigation support for string label `4a` added separately from original CPM numeric 4.
2. `Algebra1_FourWeek_Ch4a_Skill_Coverage_Expanded_20261206_GITHUB_TRANSFER.zip`: 52 new family designs added to the initial 136; **188 total families x 12 numbered versions = 2,256 variants**. Expanded coverage of all ten 4a supporting skills; 108 Practice, 40 Assessment Core, 24 MC and 16 Extension families. New material remains pending teacher review; existing questions/IDs preserved.
3. `Algebra1_FourWeek_Ch4a_Warmup_Spirals_Extensions_20261206_GITHUB_TRANSFER.zip`: eight 4a lessons with **16 spiral families** (128 numbered instances) and **64 matching Q5/Q6 extension choices** (512 numbered instances); Q1 and Q2 untouched. Review page prepared, local Mac installation not independently checked.
4. `Curriculum_Tools_AI_Role_Content_Reuse_20261206_GITHUB_TRANSFER.zip`: updates the Four-Week Big Picture and creates a general AI/local content-reuse standard. Installation not independently confirmed.

Chapter 3 Practice and Assessment work previously received three chapter-wide QA passes and instructional component banks were developed separately. Do not overwrite or "reset" that existing work while adding Chapter 4a.

**Next work is specifically the four remaining Chapter 4a instructional component banks**. Do not expand the Practice/Assessment bank again, do not undertake a warm-up quality pass, do not start Chapter 5a, do not migrate Portfolio grades, and do not rework the Assessment Picker in this build.

## 4. Existing Chapter 3 component architecture to reuse

Read the **live** current Four-Week copy before deciding exact paths/schema. Verified Drive mirror tree on 2026-12-06 showed these existing locations:

- `Algebra1_FourWeek_Tool/banks/algebra1/launches/`: `chapter3.json`, `index.html`, `app.js`, `launch.css`, QA records. Chapter 3 precedent: **three distinct pre-example discovery Launch options per lesson**, roughly 15-20 minutes each, teacher guide hidden from student print. Not three numeric clones. Selection is ONE option, not all three appended.
- `Algebra1_FourWeek_Tool/banks/algebra1/ex_yti/`: `chapter3.json`, `index.html`, `app.js`, QA records. Chapter 3 precedent: **three alternative worked-example / You Try It pair choices per lesson**. Each selected pair should independently teach/practice the full essential lesson-level I Can (not divide the required skill among three choices). Answer and solution materials must remain visible to teacher, hidden from student print.
- `Algebra1_FourWeek_Tool/banks/algebra1/notes/` and related shared resources: Learning Focus/Notes content and current bank/editor/rendering should be LOCATED AND VERIFIED from live current files; do not infer that a Chapter 3 Notes JSON sits next to the Notes QA JSON simply because the directory exists. Chapter 3 Notes work and the approved V7 style are the design reference. The Learning Focus should show the exact I Can, essential concepts, important vocabulary/definitions, meaningful mathematical examples and representations, without becoming a script or duplicate of EX/YTI.
- `Algebra1_FourWeek_Tool/banks/algebra1/smarty_pants/`: `chapter3.json`, `index.html`, `app.js`, `smarty.css`, QA records. Chapter 3 precedent: **three distinct optional enrichment challenges per lesson**, chosen individually AFTER instruction, involving mathematical decisions, comparison, reverse engineering, error analysis, or constraints rather than merely difficult computation. Teacher notes and answers not printed with student task.
- Shared V7 styles: `Algebra1_FourWeek_Tool/banks/algebra1/components/01-tokens.css`, `02-lesson.css`, `03-print.css`, `component-bank.css` and question-content renderer. Offline MathJax remains installed at `/builder/assets/vendor/tex-mml-svg.js`.
- Review/navigation: `banks/section.html` plus each existing native bank UI, without adding a new front end or changing the established student-facing styles.

**Concrete first-pass content target:** For the eight Chapter 4a lessons, follow the existing Chapter 3 THREE-choice selection patterns for Launch (24 independent options), EX/YTI (24 matched pairs), and Smarty Pants (24 optional challenges); add a lesson-aligned Learning Focus/Notes record for each of the eight lessons. These are **design targets from existing conventions**, not a quota to pad with weak filler. Preserve each bank's actual data schema, stable IDs, draft review status, and teacher-guide content. Never present a one-option-per-lesson placeholder as "finished" without a reason and teacher notice.

## 5. What each bank is for, and the quality floor

### A. Launch / Explore - pre-example discovery

- Students should have something mathematically meaningful to explore BEFORE formal notes or worked examples. Use distinct approaches where worthwhile: visual pattern investigation, constructing/annotating tables or graphs, comparing claims, small collaborative prompts, deriving slope or intercept ideas from evidence, and testing a tentative rule.
- Appropriate for 15-20 minutes; do not turn Launch into a stack of direct-skill calculations or an end-of-lesson Smarty Pants challenge.
- Give concise student directions, necessary data/figures, a teacher-facing mathematical endpoint and a bridge to Notes/EX-YTI. Show an honest inquiry step; do not reveal the core discovery in the prompt.
- Use existing authentic CPM lesson tasks as inspiration with clear provenance and NEW wording, never paste purchased content wholesale.

### B. Examples / You Try It (EX/YTI) - matched instruction

- Provide one clear, WORKED teacher example and a genuinely parallel student You Try It using fresh but comparable values. Lesson's exact I Can should be satisfied by ANY selectable pair.
- Use real tables/graphs in lesson topics that demand representation. For slope, negative gradients and non-unit x steps must be treated correctly. For `y=mx+b`, separate rate from y-intercept; for point/slope and two points, compute b only AFTER finding the correct slope.
- Worked mathematical steps, check and answer are available for teacher but not prefilled on student You Try It.
- Keep each matched pair approachable and classroom-sized, rather than an assessment-length multipart task unless essential.

### C. Learning Focus / Notes - teaching the idea

- Lead with exact lesson-level "I can" and the specific conceptual job. Provide a small coherent instructional path: definitions, how/why, meaningful representations, common misconception, and room for thinking/annotation as appropriate to V7 style.
- Examples should support understanding but should not simply duplicate EX/YTI solutions. Prefer the concise, reusable chapter/lesson structure already approved in the current Notes Bank.
- Vocabulary: constant rate of change, rise/run, slope, y-intercept/initial value, ordered pair, linear model, slope-intercept form as introduced by the correct lesson; no premature or unnecessary later skills.

### D. Smarty Pants - optional post-instruction challenge

- Challenges are for deeper thinking, not a routine assessment or automatic every-student assignment. Keep mathematical reasoning relevant to the current I Can.
- Use genuinely different challenge moves: critique a claim and demonstrate a counterexample; rebuild an equation from limited data; invent and justify a family of lines; compare apparently equivalent representations; evaluate a model's domain/realistic meaning. Do not require advanced future-course techniques.
- Make the mathematical conditions explicit, and provide a verified teacher explanation/solution; one selected task should stand alone on student paper.

### Shared non-negotiable quality floor

- All eight lesson scopes and both learning goals correct; no new 4a lesson appears under original CPM Chapter 4.
- Every formula, plotted graph, table, coordinate, answer and solution correct. Proper typeset MathJax, readable axes and labels, compatible print and teacher/student separation.
- Stable unique source IDs; no unrelated Chapter 3 records or teacher approvals overwritten. New options remain pending teacher review, not silently "approved".
- Full teacher-facing answers/notes; no fake solutions for open-ended tasks - provide conditions, examples, counterexamples and/or criteria.
- One pass of automated structural/math checking PLUS focused browser/print smoke tests and quick content scan. Do not falsely claim full manual mathematical certification or physical print QA if not performed.
- Do not spend time on three extra exhaustive polish passes before teacher inspects the real lesson flow; teacher plans to modify/revise as lessons are built.

## 6. Lesson-by-lesson content seeds (not a mandatory script)

| Lesson | Useful Launch investigation | Main EX/YTI and Learning Focus job | Potential Smarty Pants direction |
|---|---|---|---|
| 4a.1.1 | Compare equal-step and varying-step tables/graphs | Decide whether change is constant | Build two different representations and justify whether both can be linear |
| 4a.1.2 | Compare rise/run across two graph segments | Read signed slope from an actual graph | Critique a wrong-signed rise/run calculation |
| 4a.1.3 | Explore table steps where x changes by 2 or 3 | Find slope from two points or non-unit table intervals | Construct different point pairs sharing a slope |
| 4a.1.4 | Match table, graph and `y=mx+b` claims | Determine m and b, write an equation | Rebuild a graph/equation after a condition changes |
| 4a.2.1 | Compare rates in two familiar contexts | Interpret slope units and compare rates | Decide when rate comparison is misleading without units/initial values |
| 4a.2.2 | Compare starting fee and per-unit cost | Write simple linear situation equations | Diagnose a model that confuses starting cost with rate |
| 4a.2.3 | Predict how b changes for fixed slope through given points | Substitute point and slope to solve for b | Construct and distinguish a small family of candidate lines |
| 4a.2.4 | Explore how two points constrain one line | Find slope, then b, then equation | Test a claimed equation against both points and construct a counterexample |

These seeds are illustrative. The live Framework/Assessment Plan remains the learning authority, and the teacher may change the selected lesson component before teaching.

## 7. Existing AI operating philosophy - preserve this decision

The desired finished application operates largely OFFLINE and deterministically for routine tasks:

- **Practice Builder and Personal Practice both pull from already-created, teacher-approved question banks**, with verified parameter swaps and recorded source identity. Neither should ask AI to improvise daily practice or convert practice into Portfolio evidence.
- Reusable banks drive warm-ups, lesson assembly, projected sets, stations, worksheets, task cards, and routine assessments. The local tool handles formatting, variation, selection, stable snapshots and prepared reports.
- AI helps develop new material, improve existing banks, build unusual activities/simulations, and interpret scanned handwritten assessments with teacher review. Python, not AI, applies the teacher-approved numerical grading rules to verified question evidence.
- Teacher remains in control of selecting/revising instructional content and releasing grades/reports. Do not create an unnecessary AI dependency for routine content assembly.

For this pilot, practice is NEVER automatic Portfolio grade evidence. The four new instructional banks are also NOT Assessment Banks.

## 8. Preserve neighboring architecture and the work order

- **Do not change** existing Chapter 3 banks, original CPM source, Chapter 4a Practice/Assessment bank or approved review statuses just to author these four banks.
- **Do not change** Chapter 4a warm-up Q1/Q2 or its new Q3/Q4/Q5/Q6 material. Quality passes on warm-ups and the 4a practice bank were expressly deferred.
- **Do not begin** Chapter 5a work or the second-semester rebuild here.
- **Do not jump** to the Assessment Picker: historical Portfolio translation/mapping is the next large system task after the bank stage; Assessment Picker repairs follow that evidence mapping. Grade engine and reports remain later, tested work.
- Preserve private student records: no roster, student name, grades, scan, Portfolio or Contact data in a Curriculum Transfer ZIP. Existing `Algebra1_FourWeek_Portfolio/` and `Algebra1_FourWeek_Contact/` remain separate.
- The existing finished lesson storage remains in Drive `~Curriculum/__MAPS_Courses/Algebra 1/`; do not fabricate new Drive chapter folders or overwrite original `ch_04/`.

## 9. Build and transfer mechanics

- Find the **CURRENT** live source through connected Google Drive mirror before editing, not just through the historical ZIP. Verify hashes; if uninstalled or partially installed, rebase changes on the actual current app rather than assuming the last package succeeded.
- Use `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt`, schema `curriculum_transfer / 3`, with `TRANSFER_MANIFEST.json` and `payload/<approved-root-alias>/<relative-path>`. The `algebra1_fourweek_tool` alias is approved for `Algebra1_FourWeek_Tool/`; `maps_memories` alias is approved for this handoff.
- File REPLACEs need exact expected source SHA256; CREATEs must not collide. Preserve identical bytes on untouched files. Only the required app bank data/navigation/code/CSS and targeted QA records belong in the next build transfer.
- Deliver ONE transfer ZIP, install locally via `_curriculum_transfers/downloads/` and the Curriculum Transfer helper. Never commit/push/pull/change GitHub remotely. The user syncs with GitHub Desktop.
- The final answer for the next build MUST link the same single GitHub Transfer ZIP at the TOP and BOTTOM, with explanation between. Do not additionally deliver individual `.json`, `.md`, `.js`, `.css`, images, or directories unless explicitly requested.

## 10. Current authority / source lookup index

Primary sources (reopen live; this is a lookup list, not substitute for files):

- `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md` (latest approved pilot decisions; check prior AI-role documentation transfer)
- `maps_memories/standards/CURRICULUM_TOOLS_AI_ROLE_AND_CONTENT_REUSE_STANDARD_20261206.md` (new AI/offline and existing approved practice content rules)
- `memories/Curriculum_Philosophy.txt`
- `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` (goals, I Cans, exact eight lesson keys and supporting skills)
- `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_FAMILY_SETS_V1.json` and `ALG1_CH4A_ASSESSMENT_SCOPE_V1.json` (current 4a Practice/Assessment content; verify latest 188-family revision)
- `Algebra1_FourWeek_Tool/banks/algebra1/warmups/spiral_families.json` (4a spiral/extension records after prior transfer)
- `Algebra1_FourWeek_Tool/banks/algebra1/launches/chapter3.json`, `app.js`, `index.html`, `launch.css`
- `Algebra1_FourWeek_Tool/banks/algebra1/ex_yti/chapter3.json`, `app.js`, `index.html`
- `Algebra1_FourWeek_Tool/banks/algebra1/smarty_pants/chapter3.json`, `app.js`, `index.html`, `smarty.css`
- `Algebra1_FourWeek_Tool/banks/algebra1/notes/` plus current Notes source/rendering/teacher review components; find exact data location rather than guessing
- `Algebra1_FourWeek_Tool/banks/algebra1/components/` approved V7 styles and shared question renderer
- `maps_memories/standards/algebra1_modified_lesson_style_20261121_v7/css/` when available
- `ALGEBRA1_CH03_LAUNCH_COMPONENT_BANK_20261122.md`, `ALGEBRA1_COMPONENT_BANK_SHELL_EXYTI_CH03_20261122.md`, `ALGEBRA1_CH03_SMARTY_PANTS_COMPONENT_BANK_20261122.md` (historical design details, but current app source wins)
- `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt` and the actual local `_curriculum_transfers/approved_roots.json`

Remember: The teacher wants all four banks usable FIRST, then will inspect and modify the cards as each Chapter 4a lesson is built. **Do not stall on speculative extra quality cycles.**

## 11. Ready-to-paste new chat request

Read `maps_memories/standards/algebra1_fourweek/ALGEBRA1_CH4A_FOUR_REMAINING_COMPONENT_BANKS_NEXT_CHAT_HANDOFF_20261206.md` and its Big Picture companion, then inspect the current Chapter 3 component-bank implementation in the Google Drive mirror. Our Chapter 4a Practice/Assessment and Warm-Up banks were built and delivered; now finish the remaining Chapter 4a Launch, EX/YTI, Learning Focus/Notes and Smarty Pants banks for all eight lessons. Use the existing bank architecture and approved V7 layout. Prioritize complete, correct, teacher-reviewable first drafts; I will review and modify individual components when I assemble each lesson, so do not spend this build on repeated perfection passes. The Assessment Bank requires stronger QA and should not be changed now. Preserve Chapter 3, Warm-Ups, existing IDs/review statuses and the offline-first rule that Practice Builder and Personal Practice only use already-approved content. Make the four banks functional in the Four-Week Tool and return exactly ONE tested GitHub Transfer ZIP. Do not start Chapter 5a or Portfolio work.
