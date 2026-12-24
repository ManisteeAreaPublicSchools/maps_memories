# ALGEBRA 1 — SPRING 2027 TEACHER TOOL / NEW ASSESSMENT PLAN
## Detailed Master Handoff — December 23, 2026

**Project:** NEW BUILD  
**Status:** Handoff and architecture-planning source; not an application patch and not a completed question bank.  
**Prepared after:** Teacher approval of next-year Chapters 1–4, final correction to spring Chapter 5–8 sequencing, and the LG 4.2 outcome-controlled family clarification.  
**Next-chat prompt:** `ALGEBRA1_SPRING2027_TEACHER_TOOL_NEXT_CHAT_PROMPT_20261223.md` (same transfer package).  
**Canonical new Assessment Plan:** https://docs.google.com/document/d/1gap2fXyCIo7_dcAjbElXcD0QbLtvmFh9gDgjNBUAq3M/edit

## 1. Executive direction and status

The teacher is building a **fresh, separate Algebra 1 Teacher Tool for the spring semester of 2027**, grounded in the mathematical Assessment Plan developed for the future 2027–28 curriculum. The intention is to reuse proven Python/question generators, bank design, mathematical QA, V7 Modified Lesson Builder style, Quick Check printing/scanning/AI grading, Student Practice Builder, Portfolio safeguards, and PDF technology, while creating a cleaner and easier-to-maintain tool. The teacher explicitly wants mathematical content and assessment architecture settled **before** coding.

This work is separate from the still-active current-semester Four-Week tool, existing student records, January 2027 semester examinations, and the later full-year 2027–28 Teacher Tool. The spring tool should be maintainable and reuse some contracts, but must not silently change the live current-semester applications or grades.

**Approved curriculum boundary:** The teacher has approved the new Assessment Plan's **nych1–nych4 (11 Learning Goals)**. This is approval of the LG structure, supporting skills and proposed practice/assessment family blueprint, and accepted generation constraints, **not proof** that all future bank variants are authored, approved as individual question records, or mathematically QA-validated. **nych5–nych9 remain under review**, even though some of them are scheduled for spring teaching.

**New document state verified 2026-12-23:** 9 next-year chapters, 20 LGs, with a Chapter-and-Section overview and a detailed supporting-skills/Practice/Level 1/Level 2/Challenge section. The live document always supersedes this summary on exact wording and newer teacher changes. Older December 23 register/handoffs may cite an obsolete **18-LG** version and former chapter ordering: do not resurrect those obsolete assumptions.

## 2. Sources and authority to read anew

- **Live master Assessment Plan / nine-chapter working Doc:** https://docs.google.com/document/d/1gap2fXyCIo7_dcAjbElXcD0QbLtvmFh9gDgjNBUAq3M/edit ; read completely, not just overview; preserve the latest teacher edits.
- **Current universal Curriculum Philosophy v3.19:** `memories/Curriculum_Philosophy.txt` and all applicable amendments (connected Drive mirror / canonical source).
- **Existing decision register:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_CURRICULUM_AND_TOOL_DECISIONS_REGISTER_20261223.md`.
- **Current-semester closeout handoff:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_SEMESTER_FINISH_NEXT_CHAT_HANDOFF_20261223.md`.
- **Interactive EX/YTI authoring method:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_INTERACTIVE_EX_YTI_AUTHORING_STANDARD_20261223.md`.
- **Complete December 9 workstream list** and newer handoffs; status and priorities in earlier documents may be stale.
- **Existing Framework, actual Four-Week Assessment Plans and Demonstrations of Mastery, approved bank/variant contracts and teacher review states**, inspected from latest installed source.
- **Modified Lesson Builder** actual Python/JS/CSS, V7 print and asset conventions, current Student Practice Builder, Graph Tool, bank generator/tests, and actual Quick Check/evidence/grading/Portfolio renderer implementations.
- **Student Portfolio Visual Contract** if Portfolio/report layouts are touched: https://chatgpt.com/space/page_05349ad9e64c8191af409c5245797487
- **Curriculum Transfer contract:** `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt`, `memories/Tools/curriculum_transfer/approved_roots.json`, current `curriculum_transfer/3` installer. GitHub canonical for repository-backed sources; connected Google Drive mirrors current local apps (not every tool is in GitHub). Verify pinned current sources.

**Authority distinction:** Current explicit teacher decisions and the live nine-chapter Doc override obsolete curriculum descriptions in earlier records. Existing approved Four-Week bank questions, student evidence, and calculations remain authoritative **for that existing application**. A fresh spring application must establish explicit crosswalks rather than inheriting numerical identities blindly.

## 3. Corrected and teacher-confirmed SPRING 2027 teaching crosswalk

The teacher will use `nychN` to mean *next year's* chapter number, whereas `Chapter N` (without prefix in the spring tool) means the **spring 2027 student-facing number**.

| Spring 2027 display chapter | Next-year source | Topic | Status |
|---|---|---|---|
| Chapter 5 | **nych1** | Functions | Source chapter assessed-plan approved |
| Chapter 6 | **nych4** | Systems of Equations | Source chapter assessed-plan approved |
| Chapter 7 | **nych5** | Sequences as a Bridge to Growth Models | Sequence approved; detailed source chapter still reviewable |
| Chapter 8 | **nych7** | Quadratic Functions | Sequence approved; detailed source chapter still reviewable |
| Later spring chapters | To finalize with teacher | Remaining topics | Not yet mapped |
| **END of spring sequence** | **nych6** | **Exponential Functions** | Explicitly moved to end; exact spring display number TBD |

This corrects the prior ambiguous statement that assigned Chapter 6 twice. **Do not return to that ambiguity.** Do not assume that nych8 and nych9 automatically follow directly after spring Chapter 8 or that every next-year chapter will be taught as a separate spring chapter. Spring sequence after Chapter 8 must be decided with the teacher.

Next-year original nych2 linear and nych3 expressions/equations skills have already been addressed earlier this school year; they remain important as recurring practice/assessment sources and warm-up fluency, but are not newly placed in the confirmed spring Chapter 5–8 teaching sequence.

**Identity design requirement:** Distinguish (1) canonical mathematical LG identity, (2) next-year source chapter identity, (3) spring display chapter number, (4) spring lesson identity, (5) family and variant IDs. A teacher-visible spring Chapter 5 version of nych1.2 should not require duplicating an independent mathematical bank. Recommend a stable crosswalk/presentation layer, then obtain approval before encoding identifiers or folder paths. The current pilot uses Chapter 4a for linear relationships; **do not confuse current 4a with nych4 systems**.

## 4. The full nine-chapter, 20-LG next-year master framework

These are the **current** exact overview identities. Detailed supporting skills and families belong to the live document.

| Next-year chapter | LG IDs and names | Review status |
|---|---|---|
| **nych1 — Functions** | 1.1 Understanding and Interpreting Functions; 1.2 Evaluating Functions and Finding Inputs | Teacher approved |
| **nych2 — Linear Relationships** | 2.1 Finding and Interpreting Slope and Starting Value; 2.2 Graphing Linear Equations; 2.3 Writing Linear Equations | Teacher approved |
| **nych3 — Expressions and Equations** | 3.1 Simplifying Exponential Expressions; 3.2 Multiplying and Simplifying Expressions; 3.3 Solving Linear Equations; 3.4 Rearranging Literal Equations | Teacher approved |
| **nych4 — Systems of Equations** | 4.1 Modeling Situations with Systems; 4.2 Solving and Interpreting Systems | Teacher approved |
| **nych5 — Sequences as a Bridge to Growth Models** | 5.1 Recognizing Additive and Multiplicative Growth | Under review |
| **nych6 — Exponential Functions** | 6.1 Interpreting Exponential Relationships; 6.2 Writing and Using Exponential Models | Under review; moved to end of spring sequence |
| **nych7 — Quadratic Functions** | 7.1 Factoring Quadratic Expressions; 7.2 Graphing and Interpreting Quadratics | Under review |
| **nych8 — Solving Quadratics and Inequalities** | 8.1 Solving Quadratic Equations; 8.2 Solving and Interpreting Linear Inequalities; 8.3 Graphing Inequalities and Constraints | Under review |
| **nych9 — Data, Statistics, and Modeling** | 9.1 Interpreting Data and Using Models | Under review; intended to be briefest chapter |

Stats is intentionally last in the nine-chapter next-year curriculum. Any lower **PowerSchool contribution** of statistics is handled by teacher PowerSchool settings, not by changing internal mastery calculations. Do not conflate source chapter, student display chapter, or grade weighting.

## 5. Assessment Plan is the content and evidence authority

A Learning Goal is independently assessable and has an explicit "I can" statement. Parent supporting skills have nested practice families; Level 1 and Level 2 have corresponding *assessment evidence* family lists; Challenge is separate and future grading/Level 3 treatment is not authorized merely by its presence.

A **family** is a fixed structure of what students receive and must do: representation, requested action, solving method when specified, and calibrated difficulty. A **variant** changes allowed numerical/graphical/contextual parameters while preserving that structure and its mathematical correctness. Methods and representations requiring different fixed student actions should have separate families (e.g., function notation from a rule vs table vs coordinate graph). For scenario-modeling families, different stories may share a family when the underlying mathematical structure and cognitive demand remain the same (see nych4.1).

**Potential future optional sub-family** is deliberately not being built. The teacher proposed eventual graph subtypes (discrete points, linear, quadratic) but explicitly directed: no sub-family records now because they hinder manual curriculum audit. Architect the new tool's data/rules so a later sub-family axis can be added without breaking bank IDs, Python generators, UI selections, or existing variants. Do not demand a populated sub-family column from day one.

**Extensibility:** Adding a new family, variant, story template, and bank item should be an ordinary versioned/teacher-reviewed workflow, not a codebase rebuild. Preserve stable IDs/provenance, source eligibility, checksums or content fingerprints as appropriate, teacher review, mathematical QA, print/diagram QA, and historical bank records. Do not silently promote Practice/Warm-Up to Assessment eligibility.

**Bank status:** Even though the blueprint for 11 LGs is teacher-approved, the actual new spring questions/variants require construction, independent math validation, teacher review and eligibility assignment before deployment. Reuse already-approved existing content only when its actual exact family/variant, purpose and rights/eligibility support it; do not assume names alone confer approval.

## 6. Important mathematical and authoring decisions for approved nych1–nych4

### nych1: Functions
- Keep function/relation, domain/range, evaluating function notation and finding inputs separate by representation and structure as in the live Doc.
- Specific example: `Evaluate f(a) from an Equation`, `Evaluate f(a) from an Input–Output Table`, `Evaluate f(a) from a Coordinate Graph` are separate question families.
- Future graph subtypes may be sub-families, but no such sub-families now.

### nych2: Linear Relationships
- LG 2.1: slope from ordered pairs vs unit-step table vs non-unit-step table vs graph. Reading starting value from a table with `x=0` differs from calculating it from a table without `x=0`.
- LG 2.2: keep `y=mx+b` slope-intercept, `y=m(x-h)+k` **graphing form**, conventional `y-y_1=m(x-x_1)` **point-slope**, standard form by intercepts or rearrangement, horizontal and vertical cases distinct. Standard form by intercepts: at least one coefficient has magnitude greater than 1. Multiple representations/methods must not be casually merged.
- **LG 2.2 will also supply graphing warm-ups**, drawing from same mathematical bank while preserving distinct practice vs assessment eligibility. Exact warm-up workflow is deferred for a later teacher discussion.
- LG 2.3: `Write an Equation from Given Slope and y-Intercept` is **different** from `Write an Equation from a Direct Situation (rate and starting amount stated in words)`; both must remain. The context task requires students to identify those values, not just substitute presented slope/intercept. More indirect contexts have higher reasoning demand.

### nych3: Expressions and Equations
- LG 3.1 exponent-properties: **Level 1** one variable symbol/no numerical coefficients; **Level 2** two variables/integer coefficients/at most two exponent-property operations; **Challenge** three variables/coefficient(s)/at least three operations. The live document contains distinct property-matched family lists. *Math QA note:* power-of-product/quotient with one variable and no coefficient may produce degenerate cases; flag for teacher review before implementing an exception, do not silently modify approved boundary.
- LG 3.2: preserve monomial-by-binomial/trinomial and binomial-by-binomial, distributive expansion and **generic rectangle** as distinct methods, with a clarified double-distribution-plus-combine-like-terms structure. Challenge includes larger products if teacher accepts.
- LG 3.3 expanded equation-solving templates; teacher wants these to seed new **solving warm-ups**. Treat structural algebraic forms as separate families, not vague "multistep" names. **`ax+b=c` practice only; `a-bx=c` eligible Level 1; `b(cx+d)+a=e` Level 1; `b(cx+d)+ax=e` upper Level 1; `a+b(cx+d)=ex` Level 2; `a+b(cx+d)=e(fx+g)+h` provisional Challenge pending actual-example difficulty review.** Preserve no-solution, infinitely many solutions and checks as explicitly specified in the live Doc; do not migrate their exact classification decisions from the DIFFERENT LG 4.2 systems rule.
- LG 3.4 is an independent literal-equation rearrangement LG.

### nych4: Systems of Equations
- LG 4.1 models situations: teacher approved **different context/story templates within one family** when the underlying two-equation structure, student action and difficulty remain consistent. If the mathematical relationship changes materially, create a different family. For example, total-item-plus-total-revenue ticket sales and equivalent concessions can share the same two-equation pattern. This applies to Practice and Assessment; keep story variability mathematically auditable.
- LG 4.2: the teacher explicitly corrected an assistant misunderstanding. There must be THREE **separate** outcome-controlled families for identifying solution count: exactly one solution; no solution; infinitely many solutions. **Each question presents ONE system of two equations and uses the SAME student-facing prompt, "Determine the number of solutions to the system. Explain your reasoning."** The answer-type family label is **internal**, never visible to students. These are **not** three systems combined into one task. The three families are separately eligible for Practice and Level 1 Assessment.
- Every regular `Solve a System` question (graphing, substitution, equal-values, elimination, scaled elimination, rearrangement; all levels) MUST have exactly **one unique solution**. Never generate no-solution/infinite-solution items as ordinary solving tasks. Classifier families alone control those outcomes.
- Geometric labels: intersecting lines=one solution; distinct parallel lines=no solution; coincident/identical lines=infinitely many. The former incorrect "parallel lines with one solution" wording was corrected.

## 7. Warm-ups, practice and recurring retrieval: preserve the idea, defer design

Teacher has additional warm-up ideas and explicitly said to **stay focused first on the Assessment Plan and architecture**. Two future shared-bank sources: nych2 LG 2.2 graphing and nych3 LG 3.3 solving. Avoid duplicating identical math generators into isolated warm-up-only banks if reuse of an approved family is safe. Nevertheless maintain separate permissions/variant pools to prevent answer exposure or grading contamination.

Current closeout lesson routine may use four Warm Ups, Q1 equation solving, Q2 diamond/factoring, Q3 linear graphing, Q4 equation writing; the previous current-semester Custom Mode uses a different three-selected-LG Q3/Q4 selection convention. They are CONTEXT-SPECIFIC; do not impose either unchanged on spring tool without teacher approval. Warm-up variants are practice/retrieval, not automatic Portfolio evidence.

Recurring previously taught LGs in spring instruction/Quick Checks should be supported where approved. The particular balance of current vs past LGs, frequency, individualization, and Level 1/2 evidence selection remains an architecture/design discussion, not an automatic permission to rewrite old grading logic.

## 8. Technology/design intent for fresh spring Teacher Tool

**Reuse proven pieces where sound:** Python family generators and validation, deterministic approved bank assembly, bank review and teacher approval, current practice interfaces, V7 CSS tokens/layout/print standards, Graph Tool and approved visual generators, self-contained printable PDF generation, automatic overflow instead of clipping, duplex/even-page handling, Notability-compatible flattening, Quick Check QR/ID/scanning workflow, AI-assisted grading with teacher review, annotated PDFs, and Portfolio safeguards. Preserve source/variant IDs and source provenance.

**Simplify Modified Lesson Builder:** Consider teacher selection by LG and method/representation; link approved practice/assessment families and corresponding EX/YTI pairs; optional Notes, meaningful vocabulary, 15–20-minute Explore/Launch, projection questions, worksheets, task cards, stations, rounds, reflections, separate teacher solutions. The teacher wants reusable components, not redundant per-lesson banks or forced output of every asset. Reuse the same approved selected question set across alternative student activity delivery surfaces when appropriate.

**EX/YTI approved display direction:** Present an assessment-style question with no revealed work; action prompt first, `Show Work` progressively reveals only the current action, then next action; current-equation alignment ('bump steps up one line'); distinct separate distribution/combination steps; progressive graph marks and slopes, generic rectangles, initial given graph when reading, blank graph when constructing; teacher QA for mathematical correctness and clean independent `You Try It`. Do not misinterpret staged educational display as license to invent unapproved Assessment Bank items.

**Potential top-level UX areas to discuss, not yet approved:** Curriculum/LGs, Bank Review & Management, Lesson Builder, Quick Check Builder, Student Practice, Grading/Teacher Review, Portfolio/Reports, Saved Resources. Favor uncluttered workflow and focused controls; don't blindly copy the old UI.

**Folder structure needs discussion BEFORE files are created:** separate canonical framework/Assessment Plan definitions, spring crosswalk, stable banks/variants, optional future subfamily rules, generation and deterministic QA, lesson renderers/components, printed assessment artifacts, student/teacher lesson outputs, graph/assets, private runtime/Portfolio data, docs/contracts, tests. Use the current approved `maps_memories` and other root aliases; no undeclared path. Design with safe source/data boundary and next-year reuse in mind.

**Minimum viable scope:** After architecture is agreed, prioritize the spring chapter crosswalk and starter LGs; safe bank addition/review; a usable lesson/Quick Check creation path; correct student/teacher printing; private grading pathway only when the teacher is ready; controlled pilot with representative real approved questions and regression tests. Do not attempt every future optional feature at once.

## 9. Mastery, grading, PowerSchool, evidence and privacy boundaries

The live current-semester Four-Week system owns its own existing eight reporting LGs, current 0–5/N grading, teacher corrections, eligible-evidence rolling logic, private scans/rosters and Portfolio. The January 14–15 2027 exams use six current-semester Chapter 3/4a LGs and have an upward-only grade effect; do not silently substitute the new 20-LG plan or exam rules. The teacher handles current-semester closeout as an independent active workstream.

Future proposed Level 1/Level 2 weighting/rollup calculations, Challenge-as-Level-3, performance-task weights, and PowerSchool mappings are **NOT automatically authorized** for the fresh spring tool. Teacher must review exact assessment/rollup/personalization rules before implementation. Practice and warm-up questions do not automatically become assessed mastery evidence. Existing student records and approved teacher corrections must not be overwritten or exposed.

Teacher controls category/weight contributions in PowerSchool; in particular the brief nych9 statistics course contribution is a PowerSchool planning matter, **not a change to internal LG mastery calculation**.

Student data, private identities, rosters, scans, grades, annotated papers and accommodations never belong in a public GitHub repository or a Curriculum Transfer ZIP. Protect teacher review gates, authenticity of scans/annotations and last-known-good behavior in any reused system.

## 10. File transfer, implementation and safe workflow

This preservation package uses `curriculum_transfer/3`: root `maps_memories`, destination `standards/algebra1_fourweek/`. It creates two NEW markdown files and does not change existing app code, assessment banks, current lessons, student data, or Google Doc.

When future code/file changes are explicitly approved, return **ONE** schema-3 GitHub/Curriculum Transfer ZIP as the sole artifact, top and bottom download link in the response. Never separately offer components for Curriculum Build repository work. Do not commit, push, pull, branch or synchronize repositories; teacher installs locally through the Curriculum Transfer app/launcher, inspects in GitHub Desktop, and decides sync. The approved-root seed from the actual contract is authoritative; do not guess destinations. `CREATE` fails on preexisting file; `REPLACE` needs an exact current SHA-256.

## 11. First tasks in NEXT conversation (discussion stage)

1. Read the live complete 20-LG Assessment Plan and verify approved nych1–nych4; do not reopen approved work absent reason.
2. Confirm spring mapping: **Ch5=nych1, Ch6=nych4, Ch7=nych5, Ch8=nych7, nych6 moves to END**; remaining spring chapters unresolved.
3. Inspect current installed/mirrored applications, assets, V7 CSS, banking and printing code; review relevant quality/transfer contracts.
4. Recommend a stable schema separating canonical LG/family identity from semester display numbering, with no forced populated sub-families.
5. Propose a clean folder and module structure and a simple teacher-facing app layout, comparing what to reuse vs simplify.
6. Prioritize a minimal functioning spring teacher workflow. Present architecture for teacher approval BEFORE coding; don't build speculative blank bank generators or migrate old student records.
7. Later: finalize warm-up architecture with the teacher's additional ideas; continue auditing next-year nych5–nych9, author bank samples, math/visual QA, and rollup decisions, in a deliberately agreed sequence.

## 12. Open and decided tracker

**DECIDED:** 20-LG current next-year assessment framework; nych1–4 approved; separate spring tool; spring Chapter 5–8 crosswalk; nych6 to end; fixed structure families; future optional subfamily support/no subfamily entries now; story-template variation for nych4.1; three identical-prompt outcome-controlled nych4.2 classification families; regular solve-system items always one solution; later reuse of nych2.2 and nych3.3 for warm-ups; preserve privacy and local-only transfer.

**OPEN:** exact spring chapter mapping beyond Chapter 8; treatment of nych8/nych9/nych6 in later spring chapters; extent of prior-LG recurring assessment; stable schema/IDs; architecture/UI; initial MVP; all unreviewed nych5–9 family audits; actual new bank variants and teacher approvals; optional future subfamilies; precise warm-up selection; future L1/L2 evidence aggregation; Challenge grading policy; any new Portfolio integration or student record migration.

**No question is required before beginning next-chat architecture discussion.**
