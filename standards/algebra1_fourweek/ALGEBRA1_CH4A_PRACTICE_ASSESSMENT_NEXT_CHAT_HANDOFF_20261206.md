# NEXT CHAT HANDOFF — Algebra 1 Four-Week Chapter 4a Practice + Assessment Banks

**Prepared:** 2026-12-06  
**Action authorized for NEXT chat:** Build usable, substantive **Practice and Assessment banks for Chapter 4a (Linear Relationships)**, using the existing Four-Week Tool and Chapter 3 bank design. Produce one verified Curriculum Transfer (GitHub Transfer) Local Only ZIP. Do not stop after an outline, or start unrelated tools.  
**This artifact is a handoff, not a completed Chapter 4a bank.** The prior Chapter 3 quality rounds do not constitute teacher approval of all its draft questions.

## 0. MANDATORY FIRST READS, IN ORDER

1. Read **THIS ENTIRE HANDOFF** (including this action order, exact 4a plan, integration warning, and QA conditions).
2. Read **LIVE** `memories/Curriculum_Philosophy.txt` — current universal learning/assessment/practice philosophy, source/authority hierarchy, transfer constraints.
3. Read **LIVE** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md` — exact four-week pilot decisions and scope.
4. Read `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md` — three-pass **existing-bank quality review** standard; learn its expectations, but do not confuse them with the separate FIVE-PASS new-bank construction recipe.
5. Read `memories/_question_structure/recipes/ALG1_CHAPTER_BANK_BUILD_RECIPE.md` for the approved *construction procedure*. **WARNING:** That old recipe uses the words “Chapter 4” to mean the original CPM **systems of equations** chapter. The upcoming chapter is *NEW* **4a: Linear Relationships**, a different scope with TWO learning goals. Apply reusable creation principles, not its obsolete chapter-specific topics, IDs, source order, or exact family quota.
6. Read current `ALGEBRA1_BANK_CONSUMER_CONTRACT_20261122.md`, `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt`, and `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json`. Read the live installed Four-Week Tool bank JSON, renderer JS/CSS, and current bank QA records before modifying anything. Find them via the connected Google Drive mirror (and GitHub read-only when useful).

**Authority rule:** Current explicit teacher instruction > pinned live official sources and this handoff's summary > previous assistant outputs. Historical snippets and prior ZIPs are not proof of installation. Read and verify hashes of the CURRENT mirror before creating a replacement transfer. Do not ask for uploads already available there.

## 1. WHAT HAS JUST HAPPENED — THE CORRECT STARTING STATE

- The teacher asked to finish Chapter 3 before starting 4a. The Four-Week Chapter 3 Practice + Assessment source was expanded to include explicit monomial distribution `a(bx+c)`, `ax(bx+c)`, and `ax^n(bx^m+c)` types and error analysis, as appropriate, with 12 parallel numerical swaps per authored family. Earlier original bank content and selected section scopes were preserved.
- The teacher established a **three-pass chapter-wide quality review** covering Warm-Ups/spirals, Launch, Notes, EX/YTI, Practice, Assessment/MC/Extensions, Smarty Pants, and authentic CPM Review & Preview. That **quality pass** workflow is distinct from the old **five-pass new-bank construction** recipe.
- Chapter 3 quality passes **1, 2, and 3 have been produced as separate transfers**. Reported Pass 1: 294 families / 3,528 authored variants, changes to 86 variants plus one EX/YTI and one Launch. Reported Pass 2: 2,249 worked-solution improvements, 20 exact repeated questions repaired, MC 312/312 verified, 2,736 variants independently verified; **792 special-format variants still not fully math-certified**. Reported Pass 3: 322 solution fields de-duplicated, 342 adjacent repeated equations removed, one Warm-Up `1x` notation fix, MathJax compiler tests over ~11,685 distinct expressions and sampled browser/print CSS smoke checks; **not** full Mac install / physical printing or every card's visual certification.
- **Installation status caution (snapshot 2026-12-06 ~20:20 ET):** The connected Drive mirror's `banks/data/ALG1_CH03_FAMILY_SETS_V2.json` SHA was `45c9ac202a7585005e384a25cee5a692b6a3c1dbdc7f58b60ba9e5ace4adf3ae` (the PASS 2 replacement SHA). Pass 3 ZIP's replacement bank SHA is `dbe36ced98bcb61b2b6c6df941a835d8acf644a8248ce06fcf0f903267d45f2c` and its bank JS/CSS also change. **Do not assume Pass 3 was installed**; recheck live mirror before touching those files. Do not redo Chapter 3's three passes when the current task is 4a.
- Approved CURRENT goal scope for 4a comes from `fourweek_assessment_plans.json` and the Big Picture, not original Chapter 2 or 4 textbooks.

## 2. CHAPTER IDENTITY — ABSOLUTE NON-DRIFT RULE

**4a = teacher-authored FOUR-WEEK “Linear Relationships” chapter; NOT original CPM Chapter 4 (Systems).** It revisits and condenses useful material from original **CPM Chapter 2**. There are **8 new lessons** and **2 reporting LGs**. Keep `4a` as a string chapter identifier and original lesson IDs `4a.x.x`. Never silently convert to integer 4, map to original `CH04.json`, copy old Chapter 4 assessment IDs, or relabel original Chapter 2 publisher content as new 4a originals.

The teacher intentionally reduced lengthy real-world modeling and combined the previous 2.2/2.3 learning directions into one section goal. Use simple meaningful situations, multiple representations of linear relationships, and clear slope/equation reasoning; avoid systems-of-equations content and overlong stories.

### Exact teacher-approved section Learning Goals and supporting skills

**ALG1-S4a.1 — Section 4a.1**  
> I can recognize, represent, and explain linear relationships using slope and starting value.

- `ALG1-S4a.1-SK01` — Read ordered pairs, tables, and graphs.
- `ALG1-S4a.1-SK02` — Recognize constant additive change.
- `ALG1-S4a.1-SK03` — Calculate slope using vertical and horizontal changes.
- `ALG1-S4a.1-SK04` — Interpret the sign and meaning of slope.
- `ALG1-S4a.1-SK05` — Connect slope and starting value to a linear graph and equation.

**ALG1-S4a.2 — Section 4a.2**  
> I can determine and write equations of linear relationships using slope, points, tables, and simple situations.

- `ALG1-S4a.2-SK01` — Interpret rates of change and starting values in simple situations.
- `ALG1-S4a.2-SK02` — Write a linear equation from a rate and a starting value.
- `ALG1-S4a.2-SK03` — Write a linear equation from a slope and a point.
- `ALG1-S4a.2-SK04` — Write a linear equation from two given points.
- `ALG1-S4a.2-SK05` — Verify that points satisfy a linear equation and explain its meaning.

### Exact approved eight lesson titles and student I Can statements

| Lesson | Title | Student I Can |
|---|---|---|
| `4a.1.1` | Recognizing Linear Relationships | I can identify constant change in tables, graphs, and equations. |
| `4a.1.2` | Finding Slope | I can calculate slope from graphs using rise over run, including negative slope. |
| `4a.1.3` | Slope from Tables and Points | I can calculate slope from ordered pairs, tables, and changes in x and y. |
| `4a.1.4` | Writing y = mx + b | I can identify slope and intercept and write equations from graphs and tables. |
| `4a.2.1` | Rates of Change | I can interpret slope as a rate and compare two linear relationships. |
| `4a.2.2` | Linear Relationships in Situations | I can write equations from simple contexts by identifying the starting value and rate. |
| `4a.2.3` | Equation from a Point and Slope | I can find y = mx + b when given one point and the slope. |
| `4a.2.4` | Equation from Two Points | I can calculate slope, determine the intercept, and write the equation. |

**Source note:** First four lessons adapt original CPM 2.1.1–2.1.4 ideas; last four adapt original CPM 2.2.1–2.2.3 and 2.3.1–2.3.2 ideas. They are NEW teacher-authored 4a lesson identities and no published CPM 4a lesson number exists. The installed 4a Plan is the curriculum authority.

## 3. REQUESTED DELIVERABLE — BUILD BOTH BANKS, WORKING IN THE APP

**BUILD the actual Chapter 4a Practice Bank and Assessment Bank**, fully populated with useful source questions, answers, solutions and parallel variants, rather than a diagram/proposal or placeholder catalog. Do so for **all eight lessons / both reporting goals**. The teacher may request later separate 4a Quality Pass 1/2/3 reviews; do not delay the initial bank on that basis, and perform all required QA before delivering the initial build.

**Practice** is organized by **4a lesson** (eight lesson views) and creates learning, not evidence/grades. Include a genuinely diverse set of meaningful Direct Skills task families, spanning graphs/tables/points/equations/simple contexts and matched difficulty. Include appropriate challenge/transfer families only when the work genuinely differs in reasoning. A brief one-operation slope calculation can be grouped as a purposeful multipart task; a full graph-to-equation or two-point problem can stand alone. Allow teacher-selected earlier-lesson Direct Skills as intentional spirals. Authentic CPM Review & Preview is separate, source-faithful and never fabricated or relabeled as "4a publisher problems"; do not block the new practice bank waiting on nonexistent 4a CPM source. Original Chapter 2 questions may be consulted/linked with original provenance where legally/technically appropriate.

**Assessment** is selected by the exact **SECTION/REPORTING LG**, NOT by individual lesson: core tasks for `ALG1-S4a.1` and `ALG1-S4a.2`, separate test-only **Multiple Choice** and optional **Extensions**. Short core assessment tasks should offer independent evidence of the target skill; typically about two minutes where appropriate, meaningful rather than a ten-second fragment. MC has four distinct choices, one correctly keyed answer, and plausible misconception distractors; extensions demonstrate reasoning, transfer, inverse work, or representation interpretation rather than larger arithmetic. Do not release new draft assessments automatically to Quick Check / Checkpoint / Test / Portfolio merely because the bank displays them.

**Family/variant philosophy:** The Chapter 3 bank has many substantive families with 12 comparable numerical variants each. Take it as a proven schema and UX reference, NOT a 12-family maximum. Aim for an ample, varied pool (the existing practice/assessment bank contracts can guide counts), but DO NOT pad with duplicated structures or weak numeric swaps to hit a quota. Twelve swaps per family are useful where they remain distinct and parallel; fewer sound versions are better than forced repeats. One family's V01–V12 should be approximately comparable in difficulty; versions are not an automatic L1–L12 ladder. Retain question-level IDs and provenance; all new teacher-authored families/variants remain `PENDING_TEACHER_REVIEW` and `assessment_eligible=false` until explicitly approved.

**Representational quality:** Correct and readable coordinate graphs with labeled axes, plotted lines and scales; meaningful tables; points as `(x,y)`; positive/negative/zero slope; distinguish undefined slope for a vertical line when instructionally relevant; starting value / y-intercept; slope from rise/run, differences, points and tables; equations `y=mx+b` from (m,b), graph, table, rate+start, slope+point, two points. Fractional slopes must use correct stacked MathJax fractions. Avoid contradictory data, `1x`, `x^1`, messy `+ -` notation, fake graphs or graphs whose answer is based on a different line. Verify each graph/answer pair, including reverse-slope cases, independently from prompt data. Follow approved visual/graph tool (`memories/Tools/graph_tool.py`) where the existing project uses it.

**Solutions:** Give concise final answers AND genuinely worked teacher solutions using actual problem values, steps, tables or graphs as needed. Do not write "use the slope formula" or "apply the rule" as the whole solution. Include relevant units for contextual quantities. Preserve exact question and answer alignment when changing variants.

## 4. CRITICAL IMPLEMENTATION DISCOVERY — THE CURRENT BROWSER DOES NOT HANDLE STRING "4a"

Inspect **live** `Algebra1_FourWeek_Tool/banks/bank_v2.js`, `banks/bank_v2.css`, `banks/practice.html`, `banks/assessment.html`, shared question renderer, and `banks/data/` before implementing. The last inspected bank JS (SHA `7c4376391de06a873cc76d1bc7fd52ba5a278f3e9bf802758079c28e35c07641`, PRE-Pass-3) does **`Number(q.get('chapter')||3)`** and lists numeric chapters only. Its `chapter===3` branch reads Chapter 3 authoring/scope JSON; other branches use numeric original `CH04.json`/curated sources. A new `ALG1_CH4A...json` alone will NOT appear in this interface. The generic/older bank_portal.js also uses numeric chapter routing.

Therefore build the **smallest safe string-chapter-aware adaptation** to the actual current Practice/Assessment renderer, selectors, goal rows, source links, section scopes, caches and history URL (`?chapter=4a`) needed to serve 4a *without breaking* existing 3, 1–4, original 4 or current source tags. Resolve teacher-approved `4a` lesson and goal IDs from `data/fourweek_assessment_plans.json`, because old `ALG1_LESSON_GOALS_V1.json` is an original CPM numeric-lesson index and does not provide new 4a identities. Ensure offline server path whitelist serves any new JSON and preexisting vendor assets. Do not duplicate an entire app/browser if the existing one can be safely extended.

Likely new content files (final paths depend on live contracts and loader investigation):
- `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_FAMILY_SETS_V1.json` (new authored Practice + Assessment families/versions)
- `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_ASSESSMENT_SCOPE_V1.json` (selected exact goal-to-family IDs, MC/extension eligibility by type)
- A new QA ledger under `Algebra1_FourWeek_Tool/banks/algebra1/`.

Maintain current `ALG1_CH03_FAMILY_SETS_V2.json` and `ALG1_CH03_ASSESSMENT_SCOPE_V3.json` untouched, preserve original `CH02.json` and `CH04.json`, other existing course apps, teacher review history, ID stability, CSS tokens and bundled offline MathJax. Do not silently replace the chapter 3 banks with a new renderer.

## 5. REQUIRED BUILD WORKFLOW AND EXIT QA

1. **Resolve live sources first**: Big Picture, Philosophy, exact pilot plan and source hashes, bank consumer contract, bank V2 browser, Ch3 authored family/scope schemas, archived original Chapter 2 material, Question Structure/craft guide where useful. Consult actual relevant Resources examples for task variety without copying publisher text. Use Google Drive mirror before asking the teacher to re-upload anything.
2. **Pre-authoring coverage matrix** for eight lessons × 2 section goals + 10 approved supporting skills. Plan Direct Skills, Assessment core, MC, Extensions separately and ensure the planned practice representation patterns genuinely differ.
3. **Build both populated bank pools**, with valid unique IDs, comparable variants and real math answer/solutions. No filler categories, no fabricated publisher Review & Preview. For graphs, use approved graph/figure tool and verify scales, labels and values. Source-fidelity check for any original problem use.
4. **Wire actual UI routing** for `4a` as a string and selected section scope. Confirm selectors, URL, variant swaps, answers, and full offline MathJax support actually work for both new banks and existing Chapter 3. Protect any grade/Portfolio and assessment-builder boundaries.
5. **Independent QA from displayed question**, not answer-generation script: algebraic/numeric equivalence, slope and intercept, all tables/graphs, no divide-by-zero or accidental vertical-line ambiguity, MC exactly one keyed choice, parallel difficulty, duplicate prompts, missed units, format anomalies. Check TeX balance and real browser MathJax/print if environment permits; state the exact limits if not. Record per-family and total counts, verified failures/repairs, unavailable sources and pending teacher review. Keep private/student data out of payload.
6. **Package exactly ONE verified schema-3 Curriculum Transfer (GitHub Transfer) LOCAL ONLY ZIP**, using current `approved_roots.json`, verified `expected_existing_sha256` for every REPLACE, CREATE for new files, no unrelated files or separate component deliverables. The ZIP is the single authoritative output; put its link at TOP and BOTTOM of the reply. No GitHub writes/commits/pushes/pulls/sync, no Drive writes, and no extra student data. Teacher installs with existing launcher and GitHub Desktop.
7. **STOP after 4a Practice + Assessment build** and share concrete results and any honest limitations. Do NOT initiate 5a, Portfolio translation, Assessment Builder redesign, or all-three quality passes in this task unless teacher separately requests them.

**Later agreed project sequence:** (1) 4a banks (this task), then 5a banks; (2) translate/regrade original Portfolio evidence to approved per-question pilot LGs; (3) only then adjust Assessment Picker/Builder; (4) integrate deterministic grading and reporting. Do not reopen settled Practice≠Portfolio boundary or grading rules as part of authoring banks.

## 6. LIVE SOURCE LOOKUP GUIDE (Google Drive mirror IDs as of 2026-12-06)

| Artifact | Pilot-local logical location | Connected Drive file ID |
|---|---|---|
| Universal Philosophy | `memories/Curriculum_Philosophy.txt` | `1hHB_7l7_k8bDuZd28jYdrwaaNTisfprT` |
| Four-Week Big Picture | `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md` | `1bhSbatdxQ3Wew5obhbYAy-7rjADtfyCu` |
| Pilot assessment plan | `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` | `1axZj-oO8X2IJsU8J3xU7zPfM4ac5EdRS` |
| Three-pass quality standard | `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md` | `1p2nz8y1QnuQ2Bi2KHCfhUlSun-T20Otg` |
| Bank Consumer Contract | `ALGEBRA1_BANK_CONSUMER_CONTRACT_20261122.md` (locate live) | `1l1hMWHbDKscV76_iwTGRxQCKdT8H9MT_` |
| Five-pass creation recipe (original Chapter 4 example only) | `memories/_question_structure/recipes/ALG1_CHAPTER_BANK_BUILD_RECIPE.md` | `12-44ycnGXZw9xSAyTFPwHvGB2DtMmbvM` |
| Chapter 3 authored bank | `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json` | `1zVs-eBRfBl76FwuOe8O-RrcZcZBiFujW` |
| Chapter 3 selected assessment scope | `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_ASSESSMENT_SCOPE_V3.json` | `1mEZB_JdsWJJg1EmoEz7AHsHIAvMXABv3` |
| Original Chapter 2 canonical source | `Algebra1_FourWeek_Tool/banks/data/CH02.json` | `1o8-R5YMtzO7M52xWbboCuL0lGc0W30eK` |
| Original Chapter 4 systems source — DO NOT ROUTE 4a HERE | `Algebra1_FourWeek_Tool/banks/data/CH04.json` | `1Mg25RGgrwaeLFR_mw0qmMDUe7ISTP6aU` |
| Bank renderer | `Algebra1_FourWeek_Tool/banks/bank_v2.js` | `1OrBOeXkU9qZjm5mMVQKAyaHGuepuVFsD` |
| Bank stylesheet | `Algebra1_FourWeek_Tool/banks/bank_v2.css` | `16TwNynNxDyljsQ56SHOmEvEaEpaqLQME` |
| Current Transfer Contract | `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt` (resolve live) | `1mR-o6pvikvHZWYZBajwVEun0Ttm1xNeY` |

These IDs are **search aids**, not a license to rely on old content. Resolve current modified times, SHA-256 and matching parent/root before changes. Original source file is NOT necessarily the pilot-authoring schema. Do not edit the original CPM question corpus when authoring new Four-Week banks.

## 7. COPY-READY MESSAGE FOR NEW CHAT

> Read the attached Chapter 4a Practice + Assessment handoff completely. Then find and read the LIVE `memories/Curriculum_Philosophy.txt` and `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md` in my connected Google Drive mirror. Also read the current three-pass quality standard, the bank-building recipe (procedure only; its old Chapter 4 means Systems), current 4a assessment plan, Chapter 3 bank and consumer contract. Then **build the full Chapter 4a (Linear Relationships) Practice Bank for all eight 4a lessons and the Assessment Bank for exact LGs `ALG1-S4a.1` and `ALG1-S4a.2`**, with meaningful and varied families, checked parallel forms, complete solutions and actual working `?chapter=4a` bank navigation. Preserve Chapter 3, all original CPM files, teacher review status and offline MathJax/CSS. Return ONE verified Curriculum Transfer — Local Only / GitHub Transfer ZIP with its download link at the top and bottom. Do not stop at a plan or start 5a yet.

---
**End. The next action is Chapter 4a bank BUILD, not another Chapter 3 audit or a discussion of this handoff.**
