# Algebra 1 - Semester Closeout: Six-Step Plan and LG 4a.3-First Handoff

**Created:** December 22, 2026 (America/Detroit)  
**Status:** PLANNING / HANDOFF ONLY. Start the next chat with **Step 1: audit and complete LG 4a.3 integration**.  
**Target repo path:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_SEMESTER_CLOSEOUT_LG4A3_FIRST_HANDOFF_20261222.md`  
**Companion copy/paste prompt:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_SEMESTER_CLOSEOUT_LG4A3_FIRST_NEW_CHAT_PROMPT_20261222.md`  
**Authority:** The teacher's December 22, 2026 closeout instructions govern the order of work. This is NOT a change to the installed application, assessment bank, approved evidence, report, grade, or curriculum framework.

## 0. Read first: what we are doing and what we are NOT doing

The teacher wants to **finish the current semester's final two weeks first**, then **build a fresh, separate tool for second semester**, and **later build next year's tool from scratch**. Do not mix those three phases, initiate the next-year redesign, or implement the December 21 future grading proposal in the current semester.

The current phase is intentionally practical. Complete the existing Four-Week tool safely, produce a focused set of lessons and exams, and finish grading and reporting. Preserve the existing tools and student evidence rather than undertaking an unnecessary architectural rewrite.

**Immediate next action: STEP 1 ONLY:** audit the latest installed `Algebra1_FourWeek_Tool` from the connected Google Drive mirror, identify and complete LG `ALG1-S4a.3` integration where genuinely missing, and verify the complete affected workflow with regression testing. Do not begin Steps 2-6 or unrelated deferred workstreams simply because they appear in older handoffs. The requested deliverable for *this* transaction is documentation only; no Step 1 implementation has occurred.

## 1. Explicit six-step completion plan - preserve this sequence

1. **Audit and complete LG 4a.3 integration.** Verify current banks, lesson mapping, Quick Checks, student practice, reports, and PowerSchool. Also inspect Assessment Plan/DMs, eligibility and review, M&E and portfolios, with nonregression protections.
2. **Make the small Practice Builder adjustment.** Test it using actual approved questions before the first Monday. The precise adjustment has not yet been specified by the teacher; do not invent requirements. When Step 2 begins, resolve the requested change and preserve all existing Practice-vs-Assessment safeguards.
3. **Make focused Modified Lesson Builder improvements.** Test representative point-slope, graphing/slope-intercept form, standard-form, and literal-equation pages; preserve approved V7 CSS, layouts, district Graph Tool rendering, automatic overflow, duplex/flattened PDF protections, answer separation, and current lesson/worksheet/activity functions.
4. **Build the five remaining lessons.** Reuse the approved Modified Lesson Builder lesson style and architecture, with high-quality student work space, projection and solutions, and focused supporting activities. These are Week 1 Tuesday-Friday (four lessons) and Week 2 Tuesday (one lesson).
5. **Build the exam review and Thursday/Friday exams.** Design review and both exam days from a shared blueprint covering the applicable LGs/levels, not merely the most recently taught topics. Respect approved assessment eligibility, independent responses, and established M&E evidence rules; confirm if/how exam questions will count as grade evidence before changing grade calculations.
6. **Perform the end-of-semester workflow check.** Verify final Quick Check grading, missing/insufficient evidence, teacher review, annotated PDFs, student portfolios, reporting, Google Drive publication, PowerSchool and exam processing before grades close. Confirm current working behavior; do not overwrite student data, invalidate approvals, or make automatic external postings.

**Dependency:** Step 1 before Step 2; Practice Builder modification before Monday use; builder repairs before lesson production; final exams and review before the end-to-end closeout. Keep individual code transfers small, tested, and independent where feasible.

## 2. Locked instructional schedule - final two weeks (day labels, NOT assigned calendar dates)

These are two instructional weeks remaining in the *current semester*; do not infer their absolute dates or assume the district calendar without confirmation. Do not push the next-year curriculum into this schedule.

| Week | Day | Classroom plan | Primary lesson / LG note |
|---|---|---|---|
| 1 | Monday | Warm-up; correct past Quick Checks; use Practice Builder for focused preparation | Existing LGs, personalized needs; Practice Builder needs a slight modification. |
| 1 | Tuesday | Warm-up; Quick Check; Learning Focus | Graph a line using **point-slope form** - graphing LG 4a.3. |
| 1 | Wednesday | Warm-up; Quick Check; Learning Focus | Graph a line using **graphing form** (teacher's exact label; confirm whether this refers to `y=mx+b`/slope-intercept form when authoring) - LG 4a.3. |
| 1 | Thursday | Warm-up; Quick Check; Learning Focus | Graph a line using **standard form** - LG 4a.3. |
| 1 | Friday | Warm-up; Quick Check; Learning Focus | **Write equations** using graphs, point-slope and graphing form, including **noninteger y-intercepts**; primarily writing-equations LG 4a.2; assess graphing LG 4a.3 only where students independently graph. |
| 2 | Monday | Warm-up; correct past Quick Checks; Practice Builder preparation | Personalized practice on existing LGs. |
| 2 | Tuesday | Warm-up; Quick Check; Learning Focus | **Solving literal equations** - LG 3.3. |
| 2 | Wednesday | Warm-up; **Exam Review** | Cumulative focus, based on the joint exam blueprint. |
| 2 | Thursday | **Exam** | First scheduled exam day. |
| 2 | Friday | **Exam** | Second scheduled exam day. |

**Total planned Quick Checks:** five (Week 1 Tue-Fri; Week 2 Tue). Do not add Quick Checks to Mondays, Wednesday review, or exam days without a teacher decision.

The teacher prefers a reliable routine, same-day Quick Check grading, daily warm-ups and correction opportunities. The final schedule does not imply a new automatic marking rule, mandatory new Quick Check selection algorithm, or automatic practice-to-grade transfer.

## 3. Step 1 - LG 4a.3 authority and audit scope

**Exact current pilot goal ID:** `ALG1-S4a.3`  
**Approved statement (from December 12 source handoff, verify against current installed Assessment Plan):**  
> I can accurately graph linear equations in multiple forms using slope, intercepts, and points.

**Chapter:** pilot `4a - Linear Relationships`, NOT original CPM publisher Chapter 4 (systems of equations).

**Four approved Demonstrations of Mastery (verify against installed plan):**

- `ALG1-S4a.3-DM01` - Graph equations in slope-intercept form, including negative and fractional slopes.
- `ALG1-S4a.3-DM02` - Graph horizontal and vertical lines.
- `ALG1-S4a.3-DM03` - Graph equations in standard form using intercepts or conversion.
- `ALG1-S4a.3-DM04` - Graph equations in point-slope form using the given point and slope.

**Critical distinction:** An authentic LG 4a.3 assessment response requires the student to **graph the line on a Cartesian coordinate plane**. Only identifying slope, converting notation, writing a line's equation, or selecting among prepared graphs cannot by itself fulfill the graphing DM.

**Historical snapshot warning:** The December 12 handoff reported that `source_lessons` and scope lesson membership for 4a.3 were empty, and that its Assessment Bank was not yet authored. That snapshot is STALE: December 13 bank-build/practice records indicate 4a.3 work and approved question families advanced. **Do not assume it is still empty, nor assume integration is complete. Verify the latest installed artifacts and matching SHA-256 first.**

### Step 1 audit inventory (no invented results)

- **Goal catalog / Assessment Plan:** `data/fourweek_assessment_plans.json`; exact LG 4a.3 record, DMs, status, source lessons, chapter identity; compatibility with existing LGs and legacy numbering.
- **Approved Assessment Bank and scope:** latest `banks/data/ALG1_CH4A_FAMILY_SETS_V1.json`, `banks/data/ALG1_CH4A_ASSESSMENT_SCOPE_V1.json` or verified successors; exact family IDs/versions and their approved difficulty, eligibility, accepted DMs, question provenance and graph/answer rendering; no exposure of Practice-reserved variants in assessments.
- **Practice Bank / Student Practice Builder:** verify student goal selection, difficulty/level controls, requested worksheet creation, approved candidate families, `practice_variants` V13-V24 separation and graph correctness. Preserve the authorized Practice Builder 1+3 architecture or any newer explicitly approved installed policy. Step 2's small unspecified adjustment is a separate later change.
- **Lesson mapping/current-LG selection:** verify LG 4a.3 is selectable by all actual lessons it belongs to, across Quick Check source lesson mappings, section navigation and relevant builder catalog. Do not manufacture lesson IDs. Determine exact, legitimate new lesson identifiers only after reading current Assessment Plan, installed lessons, and teacher's schedule.
- **Quick Check generator:** verify 4a.3 approved-only selection, current vs older goal selection, adaptive choices if in use, 8-question print layout, version pools, graph grids/answer separation, known scan/ID contract, and same-day AI Request/grading flow. Preserve unrelated goals and student-specific question history.
- **Teacher review and M&E:** preserve numeric 0-5/N, N/unreached exclusion, teacher-approved evidence, response IDs, score corrections, no duplicate old/new evidence. Check LG 4a.3 appears in applicable roster, grading, student/reporting selectors and the actual calculation/report consumers. DO NOT implement the separate Dec 21 future L1/L2 grading design in these final two weeks.
- **Reporting and portfolios:** verify 4a.3 label, status and corresponding evidence in teacher M&E reports, student portfolio pages/PDFs, personal Google Drive student folders and any summary visualization; treat a successful update of another LG as a test case, not conclusive evidence for 4a.3.
- **PowerSchool:** verify catalog/template mapping, 4a.3 visibility where intended, export/import CSV behavior, all relevant classes, incomplete/Too Soon handling, and any current teacher-approved comparison/override workflow. No silent grade overrides and no broad rewrite.
- **Regressions:** inspect installed Python/JavaScript/CSS/tests and protect 3.1, 3.2, 3.3, 4a.1, 4a.2, 5a.1, 5a.2; practice-only families, review approval, flattened PDF, auto overflow, teacher-only answers, scoring and refresh. Run deterministic checks and real sample print/browser end-to-end QA as appropriate.

**Acceptance criteria:** LG 4a.3 is correctly recognized and functions end-to-end in all intended surfaces; every approved graphing DM can be selected/rendered/evaluated with proper provenance; existing approved data/workflows survive untouched; tests and actual exports succeed; remaining blockers are precisely documented rather than hidden or papered over. If current installed behavior already satisfies an item, do not modify it merely for symmetry.

**Step 1 implementation policy for the next chat:** inspect first, make only necessary scoped changes, run QA, and return **one** local-only `curriculum_transfer/3` GitHub Transfer ZIP. The teacher installs and handles repository synchronization with GitHub Desktop. No direct GitHub commits/pushes/pulls and no Drive/student-folder writes by the assistant. After Step 1, report actual completion vs remaining dependency; do not begin Step 2 until directed.

## 4. Step 2 - preserve the Student Practice Builder design

The teacher has said the Practice Builder needs a **slight modification**, but has **not given the exact changed behavior**. Preserve this as an unresolved requirement; do not invent controls or alter default question ratios.

The established December 12 Practice Builder design (must be checked against latest installed state and teacher amendments) calls for independent practice at selected LG/level using **four complete questions**: Q1 one approved Practice Bank family; Q2-Q4 three distinct approved Assessment Bank families' **Practice-reserved** V13-V24 questions at the matching difficulty. The corresponding Assessment V01-V12 remain assessment-only. Teachers may use different approved mixes for projection or intervention; student practice is not M&E evidence.

When Step 2 starts, inspect the latest live app/approved policy, obtain or use the teacher's specific desired minor change, implement it without disturbing Assessment eligibility or layouts, test with actual approved families (including graphing LG 4a.3), and verify student access plus print/Notability paths before first Monday.

## 5. Step 3 and Step 4 - Modified Lesson Builder and five lessons

Read the **current** Modified Lesson Builder Python, JavaScript, CSS, components, bank connections, PDF generation and regression tests from the connected Google Drive mirror. Preserve approved V7 CSS/print authority, graph tool, the December 10 flattened-PDF fix, 12-question shared selection when applicable, large-graph legibility, print overflow and duplex padding. Do not base a repair on an old ZIP or handoff alone.

Test actual representative cases for (a) point-slope graphing, (b) teacher's 'graphing form' / slope-intercept graphing once terminology is confirmed, (c) standard-form graphing with intercepts, (d) writing equations from graphs with noninteger y-intercepts, and (e) literal-equation manipulation with full fractions. Student blank graphs vs correct teacher solutions, no clipping, no answer leaks, readable negative/fractional slopes, proper line arrows, and graph coordinate labels must be verified in produced PDFs.

Build exactly the five Learning Focus lessons listed in Section 2, using the approved lesson architecture, quality-assured banks and appropriate activities. These lesson artifacts belong to Step 4, after builder readiness is verified. Avoid unnecessary custom builder redesign or rewriting existing previously approved lessons.

## 6. Step 5 and Step 6 - review, exams and closeout

Create one shared exam blueprint for two scheduled exam days. Map each question to its intended learning goal and relevant difficulty level. Cover the semester, not simply the newest line-graphing topics. Use existing approved assessment variants only as permitted; keep teacher review/approval status and avoid introducing unsupported grade evidence. Protect user-created scans and student grades. Build a deliberate Wednesday review from the same blueprint, including error correction/retrieval for older skills.

End-of-semester verification includes the last five Quick Checks, any exams, late scoring corrections, 0-5/N exclusion decisions, learner-facing annotations and reports, Google Drive student folder publication, data integrity, PowerSchool exports and relevant history. Confirm the correct current installed grade process and the status of incomplete evidence. Do not infer that the December 21 future Level 1/Level 2 rules have been installed.

## 7. Separate next phase: second-semester tool (do NOT start now)

After the existing semester is complete, build a **fresh standalone tool for second semester** rather than continuing ad hoc emergency patches to the four-week pilot. Reuse proved components by verified source/contract: Modified Lesson Builder / V7 CSS, Graph Tool, reviewed Assessment and Practice architecture, reliable PDF/scan/AI Request/annotation/portfolio workflows, local-only transfers and safeguards. Keep student records and assessment histories partitioned and preserved. Decide second-semester learning goals, grading rules, lessons, school calendar, and migration boundaries before making code; do not silently carry old temporary defaults into the new tool.

## 8. Separate later phase: next-year full rebuild (PRESERVE; do NOT start now)

The teacher and assistant developed a **nine-chapter, 18-candidate-LG** course framework for next year and saved it in a **live, native Google Doc**:

**Authoritative planning document:** https://docs.google.com/document/d/1gap2fXyCIo7_dcAjbElXcD0QbLtvmFh9gDgjNBUAq3M/edit  
**Title (as of December 22):** *Algebra 1 - Yearlong 9-Chapter Curriculum and Mastery Framework - WORKING DRAFT - 2026-12-22*.  
**Status:** Working draft; not a final adopted curriculum or current code requirement. Earlier eleven-chapter draft is in the native document's version history. Preserve this URL and context.

**Next-year course outline:**

1. **Functions:** Adapt our existing pilot Chapter 5a as new Chapter 1 (functionality, representations, domain/range, function notation, outputs and inputs); do not worry about preserving current-semester original chronology.
2. **Linear Relationships:** CPM Chapter 2 content, strengthened and streamlined.
3. **Expressions and Equations:** CPM Chapter 3 content, especially exponents, distribution and equation/literal-formula solving.
4. **Systems of Equations:** CPM Chapter 4 content, with meaning, methods and contexts.
5. **Sequences as a Bridge to Growth Models:** Compress CPM 5; emphasize constant difference vs constant ratio and linear vs exponential growth. Reduce formal explicit-vs-recursive indexing/rule conversion depth.
6. **Data, Statistics, and Modeling:** Compress CPM 6; prioritize reading data, best-fit lines, interpreting slope/intercepts and association/causation. Integrate selected accessible distribution/two-way-table content from old Chapters 10-11; de-emphasize excessive residual/LSRL/R^2 detail.
7. **Exponential Functions:** Require meaningful accessible Algebra 1 mastery (graph, evaluate, interpret and write simple models); Algebra 2 can deepen complexity.
8. **Quadratic Functions:** Require meaningful factoring and graphing competence; monic `a=1` accessible tasks as typical Level 1, nonmonic `a!=1` and less straightforward cases as candidate Level 2, subject to whole-task calibration.
9. **Solving Quadratics and Inequalities:** Retain appropriate quadratic solution methods and one/two-variable inequalities with genuinely differentiated Level 1/2 difficulty.

**Planning philosophy (do not dilute):** The teacher is not advocating *unassessed exposure* to exponentials or quadratics. Algebra 1 students should **master accessible versions**, while Level 2 uses genuinely harder variants of the same skill (often `a != 1` for quadratics; completing-square and formula difficulty similarly staged); Algebra 2 deepens complexity. Harder does not mean only adding wordiness. Do not rigidly equate a nonmonic coefficient with difficulty without considering the whole task.

**Retention:** Nine early foundational LGs in Chapters 1-4 are candidates for yearlong independent reassessment, because these skills most strongly support later study. Later LGs earn legitimate mastery evidence too, but may be assessed with different frequency. Instruction naturally spirals, but implicit use of a subskill does not automatically count as a separate scored LG response.

**Teaching:** Keep CPM's useful broad content sequence where it helps, replace old CPM Chapter 1 with our 5a, borrow clear question/task variety from both FlippedMath Common Core Algebra 1 and FlippedMath Traditional Algebra, build our own shorter lessons, warm-ups, Quick Checks, and restore meaningful **Modeling Mondays**. The teacher favors compressing repetitive direct instruction to make more time for in-depth activities. No requirement to keep CPM's assessment pacing; the team does require the **same common formative assessments at approximately the same time**, though teaching/grading methods can differ.

**Old Chapters 10/11:** Do not keep as standalone chapters in leading plan; selectively relocate essential two-way tables/data summaries, equation-solving, transformations/inverses and intersecting-function/modeling ideas. Current nine-chapter plan has **18 candidate LGs**, **nine foundational**, not final fixed counts. Review possible overlap/real grading meaning before approval.

**Phases:** complete current semester -> create clean second-semester tool -> return to this nine-chapter document and build next-year tool from scratch. Do not replace the future plan with the older eight-chapter or publisher's original 11-chapter draft, nor treat this handoff as approval of new chapter/LG IDs for production.

## 9. Other historical decisions and preservation rules

- Teacher-controlled source quality: use the current Curriculum Philosophy, all applicable amendments, approved Demonstrations of Mastery, actual Assessment Plans, bank standards, Modified Lesson Builder V7 styling and district graph/print standards. Do not guess based on generic textbook standards.
- Student-specific private evidence stays in the protected local workflow. Never put student names, identifiers, grades, scans, contact information or Portfolio content in a transfer ZIP.
- Practice is practice. Only teacher-approved, eligible, independently scored Assessment evidence belongs in M&E. Preserve all original family/variant IDs, version eligibility, score corrections, scan provenance and historical records.
- December 21 Level 1/Level 2 single-LG grade design exists as durable documentation only (`ALGEBRA1_FOURWEEK_LEVEL1_LEVEL2_ROLLING_WINDOW_DISCUSSION_HANDOFF_20261220.md`). The handoff records Level 1 latest eight/best six, Level 2 latest six/best five, a Level 1 threshold prerequisite and possible 20%/80% advanced combination. **It is NOT the installed final-two-weeks grading rule and MUST NOT be retrofitted without explicit authorization.** Follow latest installed evidence calculations now.
- Preserve the **complete December 9 sixteen-workstream master task list** for historical continuity. Its old priority sequence is superseded for this closeout by the December 22 six-step plan. Other unresolved historical tasks are not deleted, but are out of scope.
- Do not automatically invoke old student email/Drive/PowerSchool actions or publish corrected records on the teacher's behalf.
- Repository/source access: the latest current files are mirrored to connected Google Drive; some local applications are not on GitHub. Search live mirror before requesting uploads. GitHub may be read but never written/committed/pushed by the assistant.
- Only one `curriculum_transfer/3` GitHub Transfer ZIP per repository change; no standalone artifact files. Local teacher applies via Curriculum Transfer, reviews in GitHub Desktop, manages sync manually.

## 10. Mandatory fresh deep dive for next chat before implementing Step 1

1. Read **this entire handoff** and the companion prompt; then retrieve the latest `memories/Curriculum_Philosophy.txt` and applicable current amendments in full.
2. Read actual current `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` and approved 4a.3 DMs; Chapter 4a bank family/scope/eligibility files, Practice Bank, question provenance, the precise installed LG selectors and existing regression tests.
3. Read the **complete** `ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md` (all 16 tasks), the December 12 LG4a.3 MathGPT bank handoff, December 13 practice bank/Builder handoff, the December 14/15 Modified Builder and M&E predecessor handoffs, and any relevant more recent December 16-22 transfers/handoffs. Treat an older status or next-task command as historical.
4. Read current bank standards, teacher approval workflow, Student Practice Builder variant policy, print/PDF/V7 CSS/Graph Tool contract, Quick Check and AI Request/scan grading contracts, PowerSchool import comparison handoff, live Student Portfolio Visual Contract, and current Curriculum Transfer contract.
5. Inspect **latest installed** Four-Week Python, JavaScript, CSS, approved bank data, lesson maps, paper PDF generation and active tests from the connected Drive mirror. Identify what already works, what genuinely remains disconnected for 4a.3, and any safety constraints. Do not rely on old ZIP packages or previous chat summaries over fresh installed source.
6. Run end-to-end diagnostic tests and implement **only Step 1** fixes, then return one tested schema-3 ZIP with precise CREATE/REPLACE paths, exact SHA-256 preconditions for REPLACE, and brief QA results. No direct GitHub/Drive writes or student data in the payload.

### High-value verified reference locations (not a substitute for fresh reading)

- Current pilot Assessment Plan: `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json`.
- Chapter 4a banks/scope: `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_FAMILY_SETS_V1.json`, `ALG1_CH4A_ASSESSMENT_SCOPE_V1.json` (verify successors).
- LG4a.3 historical bank build: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_LG4A3_MATHGPT_BANK_BUILD_NEXT_CHAT_HANDOFF_20261212.md`.
- Approved Practice design: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_PRACTICE_BUILDER_VARIANT_POLICY_20261212.md`.
- December 13 master: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_PRACTICE_BANK_QUALITY_PASSES_BUILDER_ME_DRIVE_MASTER_HANDOFF_20261213.md`.
- December 15 resume: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_ME_VALIDATED_MODIFIED_BUILDER_RESUME_HANDOFF_20261215.md`.
- Latest proposed grading (documentation only): `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_LEVEL1_LEVEL2_ROLLING_WINDOW_DISCUSSION_HANDOFF_20261220.md`.
- PowerSchool comparison handoff: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_POWERSCHOOL_IMPORTER_COMPARISON_NEXT_CHAT_HANDOFF_20261220.md`.
- Original complete workstreams: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md`.
- Curriculum transfer contract: `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt`, schema `curriculum_transfer/3`; for this documentation package, the approved installed target uses root alias `maps_memories`, path `standards/algebra1_fourweek/...` (confirmed by historical successful transfer logs).
- Next-year curriculum doc: https://docs.google.com/document/d/1gap2fXyCIo7_dcAjbElXcD0QbLtvmFh9gDgjNBUAq3M/edit .
- Portfolio Visual Contract: https://chatgpt.com/space/page_05349ad9e64c8191af409c5245797487 .

## 11. Handoff verification and scope

This handoff records the teacher's current sequence, authority boundaries, classroom plans and separate future project. **It does not assert that Step 1 has been completed.** The next chat begins with Step 1. This transaction contains only two new documentation files and one transport manifest; it modifies no application, bank, grade, lesson, exam, assessment, student, PowerSchool or portfolio file.
