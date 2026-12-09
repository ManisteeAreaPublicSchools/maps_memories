# Algebra 1 Four-Week — Learning-Goal Adaptive Quick Check Selector — Next Chat Handoff

**Recorded:** December 8, 2026, America/Detroit (late evening).  
**Destination:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_QC_LG_ADAPTIVE_NEXT_CHAT_HANDOFF_20261208.md`  
**Status:** Authoritative continuation brief for the NEXT CHAT; this transfer contains the handoff only, **not an implemented Quick Check selector**.  
**Next task:** Modify the *existing* `Algebra1_FourWeek_Tool` Python Quick Check Builder to select each question from the **teacher-approved Assessment Bank by learning goal -> student's current Easy/Medium/Hard tier -> appropriate family -> parallel variation**. Preserve the entire paper/scanning/evidence/grading workflow. Do NOT rebuild Practice first or expand the scope to Chapter 5a bank authoring.

## Teacher's latest direction — do this next

The teacher explicitly wants the personalized paper Quick Check selection logic corrected **now**, before any further Practice Bank or Student Practice Builder overhaul. They can live with existing Practice for now; Practice is not a prerequisite for the Assessment Bank selector. Stop reopening that work order. Chapter 3 and Chapter 4a Assessment Banks have been curated; Chapter 4a's **30/30 teacher approvals** were installed successfully (transfer log `20261208-230722_Algebra1_FourWeek_Ch4a_All_30_Approved_20261208_GITHUB_TRANSFER.log`, post-apply PASS). Chapter 5a Assessment Bank has **not** been rebuilt into the new LG-first tiered form. No GitHub writes. Return a single, tested `curriculum_transfer/3` GitHub Transfer ZIP of code changes.

## Existing fully operational workflow — preserve

- Exactly **eight** individualized questions per student **per paper Quick Check**. Two physical letter-size pages per student, four questions per page. Current teacher selection is chapter/current lesson + class/student scope + assessment date/label; selected students can be previewed and individual questions swapped before finalization.
- Current **eight-slot LG allocation** is in `_allocation()` (one current-lesson LG slot; up to four teacher-reviewed greatest-need slots; remainder spaced rotation, using prior exposures). **DO NOT rewrite or rebalance this allocation.** Only change the family/difficulty/variant selected inside each allocated LG slot.
- Assessment content comes only from the already-installed **Assessment** core question families/variants, never Practice, newly generated questions, test-only Multiple Choice or Extensions, archived `diagnostic_only`, or unapproved drafts.
- Preserve distinct run/student/question/family/variant identity, private per-student printed question snapshots, source map integrity, student order and header shading, 600-dpi-compatible duplex scans, math graphs/tables, and existing PDF retry and layout-refresh protections.
- All grading/evidence changes happen only after the paper is completed, scanned, AI-returned, reviewed and **teacher approved**. A generated/printed Quick Check has **zero** grading effect. Existing corrections replace prior approval revisions rather than creating new evidence. Preserve `N` unreached exclusion, valid blank-but-reached `R`, review gating, private student identity, roster, duplicate protections, AI Request and Return packaging, Python mastery/reporting/emails, and manual PowerSchool/GitHub actions.
- No new tool, web quiz, M&E redesign, public student answer key, grading migration, bank rebuild, or unrelated lesson work.

## Agreed tier behavior (per learning goal, not per skill)

1. **Find the allocated Learning Goal** using existing `_allocation()`; supporting skill IDs are diagnostic/practice metadata ONLY.
2. Determine that student's current **Easy -> Medium -> Hard** tier for that Learning Goal from **previously completed, teacher-approved, reached R/Y/G** assessment evidence. **G: advance one tier; Y: stay; R: descend one tier.** Clamp at Easy/Hard. **Do not advance while printing questions**, and never change tier from an AI guess, unreached `N`, practice activity, or unapproved grading revision.
3. Pick an **eligible family inside the selected LG+tier**; prefer families/variants not used recently by that student, avoid exact or structure repeats within a packet, and preserve a sensible mixture of question jobs where available. The question's `Apply` tag is a **type**, not a fourth difficulty. **No equal supporting-skill quotas.**
4. When several questions for the **same LG** occurred on one already-reviewed paper, use **at most one tier transition per completed assessment**, not one per item. Multiple-item aggregation (mixed R/Y/G) still needs an explicit, simple teacher-approved rule; do not silently select one. Treat corrected versions of the same assessment as one event and replay deterministically.
5. For **no prior reviewed evidence**, an initial tier policy has not been expressly settled in these sources; do not claim an arbitrary starting tier is teacher approved. Resolve only this essential selector detail if needed. In tests and previews, any provisional default must be named and contained, not hidden in grades.
6. A tier may have **fewer than eight distinct families** (notably LG 3.2 Easy=3, LG 3.3 Easy=4 and LG 4a.1 Easy=4). Keep the eight-question paper AND preserve tier integrity. **Do not silently borrow Medium/Hard families to satisfy a count**, nor fabricate new questions. Resolve the shortage transparently and test it; potential controlled use of genuinely different variants of a family is a separate, explicit design choice.
7. Preserve old saved/printed question snapshots: later reclassification/retirement of a family does not rewrite completed evidence; a preview made before an installed-bank change already fails safely on the SHA mismatch at finalize.

## Installed sources VERIFIED from live Google Drive mirror Dec 8, 2026

App root: `Algebra1_FourWeek_Tool/`; local workspace mirrors to connected Drive. **Re-read latest sources before coding**; the hashes below are point-in-time verification, not permissions to overwrite newer files.

| Source path (relative to App root) | SHA-256 or status verified | Notes |
|---|---|---|
| `app/fourweek_quickcheck.py` | `13c4023175ad0d0f4d2ddc8e1ee9843f17ba29053a322aa2f29c1c842e9288c6` | Active 812-line selector + PDF/source map. |
| `app/test_fourweek_quickcheck.py` | `d4ef6d630daa59cea40fb7e0ba0c1cf38fda168f538ce25ba0677ddabd3cf954` | Non-destructive synthetic regression tests; old product-mix tests must be updated. |
| `app/fourweek_me.py` | `acd6f3acb5dbd6d63b33a1fb46a257e7138b9a399063c912274dd59dff6b2f89` | Approved evidence, scans, AI requests/returns; do not rewrite. |
| `app/fourweek_me_mastery.py` | `df1acd000a81e2026f61fbb69b1ef78764b45ad8cd643407b7cb3e356465c2d0` | Grading-only; see discrepancy below. |
| `app/server.py` | `b76a4bfa0bcebe4820aee3a1278cf354d4af862e7ad2e00e26faa546fc7d120f` | Existing endpoints/UI; modify only if necessary. |
| `data/fourweek_assessment_plans.json` | `0aa3818575bbb11edf94feaf763d2f9dc2629f878c470d536859f00221e93422` | Seven official learning goals, 23 lessons, supporting skills. |
| `banks/data/ALG1_CH03_FAMILY_SETS_V2.json` | `39db46524169de303559a4084edc65cfe56f67bfd608e6d80ad2d350b50c1963` | 68 current core assessment families; approved teacher pilot with **legacy/heterogeneous metadata**. |
| `banks/data/ALG1_CH4A_FAMILY_SETS_V1.json` | `4e4d8dd4523a10b751b630df96af3c47b68f160f7fc09d08e984e7905a46dc6d` | **30 teacher-approved, eligible, difficulty-tagged core families**, 360 variants; post-apply log verified. |
| `banks/data/ALG1_CH5A_FAMILY_SETS_V1.json` | `e99646856c27e3fbc7c7a3a6265e807b2f8fadc36dc159fe6c54bc63a9cc931e` | **40 core-named families but ALL have `assessment_eligible:false`, `PENDING_TEACHER_REVIEW`, and NO difficulty tags. NOT ready for LG-tier selection.** |

**Critical bank semantics discovered:**

- Chapter 3 legacy core family `goal_id` can be a **lesson ID** like `ALG1-L-3.1.1`. Its canonical learning-goal identifier is often `assessment_learning_goal_id` or `adaptive_goal_id`, e.g. `ALG1-S3.1`, and tier is `difficulty_tier` or `difficulty`. Do not group by lesson-level `goal_id` or discard those families. Also do not indiscriminately filter Chapter 3 on stale `status: PENDING_TEACHER_REVIEW` — historical chapter-specific approved-installed-bank policy differs from the new review workflow. Verify how installed bank identifies approved active core vs archived/draft.
- Chapter 3 active core tier counts verified: LG3.1 E9/M11/H7; LG3.2 E3/M9/H7; LG3.3 E4/M7/H11. Five additional `core_draft` families remain excluded. The `assessment` bank also contains `diagnostic_only`, MC and extensions, which MUST remain excluded from routine Quick Checks.
- Chapter 4a `goal_id` directly identifies `ALG1-S4a.1`/`ALG1-S4a.2`; active core has `status:TEACHER_APPROVED`, `assessment_eligible:true`, and Easy/Medium/Hard. Counts: LG4a.1 E4/M5/H4; LG4a.2 E7/M6/H4. Don't resurrect archived old families; preserve all 30 approvals.
- Chapter 5a is the **old** bank: 20 undifferentiated, unapproved core candidates per LG. The current `_core_pool()` would still ingest these simply because it tests `category=='core'`. **Fix this eligibility leak, and fail clearly for a new Chapter 5a tiered Quick Check until its Assessment Bank is rebuilt/approved, rather than silently inventing difficulty or using unapproved content.** This does NOT require rebuilding Chapter 5a in the current task.

## Exact current Quick Check code behavior (verified)

- `_bank(chapter)` opens the installed chapter JSON and records a SHA snapshot.
- `_goal_for_family(f, chapter)` checks `goal_id` then derives Chapter 3 from `lesson_id`; revise canonical LG mapping carefully with the available `adaptive_goal_id`/`assessment_learning_goal_id` without breaking legacy.
- `_core_pool()` currently selects every `bank=='assessment' AND category=='core'`, validates each `student_html/answer/solution`, but ignores difficulty and some eligibility flags; it then requires **8** independent core families PER LG (across all levels).
- `_reviewed_events()` takes `algebra1-fourweek-me-approved/2` records with `scoring_eligibility:'TEACHER_APPROVED'`, excludes checklist, accepts R/Y/G, and holds `family_id` and assessment ID, but does not yet track per-assessment difficulty. The question catalog/source map preserves family and variant identity.
- `_prior_quickchecks()` records previously finalized/printed **family ID per LG** (but not variant ID); extending recency to variants should reuse existing frozen private source records.
- `_need_order()` computes a recent-six score for choosing need LGs; `_allocation()` chooses one current LG + up to four demonstrated needs + rotation to total eight. **This allocation is ALREADY WORKING AND LOCKED.**
- `_family_pick()` uses legacy supporting-skill overlap and hard-coded **3.2 product-mix 80/15/5** plus a lesson/family rank. These per-skill and product-specific priorities must NOT override LG-first Easy/Medium/Hard. Replace the inside-tier rank, not whole app.
- `_assemble()` builds the eight questions per student, enforces unique family IDs, saves exact prompt/answer/solution and source SHA for later print/AI return. `swap()` currently swaps from **all families under the same LG**, ignoring tier — it too must select within the current designated LG tier, while retaining explicit teacher control and question/source integrity.
- `preview`, `finalize`, `_worker`, `pdf`, `request_context`, `verify_request_source_map` and `verify_return` already preserve print and grading provenance; modify only if needed to carry/audit tier identity without rewriting existing saved docs.
- Existing tests include first-lesson all-one-goal 8-question papers, need rotation, 78-student full runs/156 pages, immutability, swaps, request/return identity, retry, deletion protections, and a Chapter 3 special product-mix expectation that the new approved taxonomy supersedes. Update tests, don't weaken them.

## Grade engine discrepancy — explicit STOP boundary

`app/fourweek_me_mastery.py` **currently says** `WINDOW=15`, `INITIAL_MIN_ITEMS=8`, `MIN_ASSESSMENTS=3`, `POINTS={'G':100,'Y':60,'R':0}`. The December 8 LG-first conversation/handoff separately says the **newest teacher intent** is **rolling last EIGHT reached/scored items per LG**. These facts conflict. Do **NOT** silently change scoring, thresholds, roll-up denominator, grade windows or prior evidence while implementing the selector. The teacher's immediate request is **selection only**. Record/raise the grade-window discrepancy as its own follow-up before any grading migration; do not use `WINDOW` to define Quick Check paper length or difficulty progression.

## Implementation and testing requirements for the NEXT CHAT

1. Read this handoff completely, then live source and consumer contracts via connected Google Drive mirror; don't request uploads of mirrored files. Verify installed Chapter 4a 30 approvals and Chapter 3 core/tiers, and clearly identify Chapter 5a's unapproved/un-tiered status.
2. Implement LG/tier selection from **approved prior evidence**, with **one transition per assessment** and no transitions merely from building or previewing. Confirm unresolved seeding and mixed-rating aggregation when essential instead of assuming an approved policy. Separate ``eligible`` from ``difficulty`` from ``question type`` from ``supporting skill``.
3. Keep existing eight LG slots fixed, exact two-page duplex format and snapshot/AI return mapping. Make `swap()` remain in the allocated LG+tier and maintain nonrepeat/fallback integrity. Preserve teacher override operations.
4. Keep Chapters 3 and 4a functioning; guard Chapter 5a unapproved selection with a clear, intentional result, not a hidden legacy fallback. Preserve bank approvals and all historical snapshots.
5. Add deterministic, synthetic tests: E/G -> Medium; Medium/G -> Hard; Hard/G stays Hard; Medium/Y stays; Medium/R -> Easy; Easy/R stays; N/pending ignored; several same-assessment items -> **one** step; approved revised record replaces prior status; unique family/variant recency; LG 3.2 and 3.3 small Easy tier; Chapter 3 legacy LG fields; Chapter 4a approvals; Chapter 5a blocked; swap same-tier; 8 questions, 2 pages, 78-student/156-page source ID integrity; old frozen run still grades after bank changes; no AI-made variants or Practice content.
6. Run `python -m unittest test_fourweek_quickcheck` and all relevant existing M&E tests using synthetic data (do not touch live private records); run any possible print smoke checks. State honestly what is and is not verified. Preserve tests of complete scan->AI return->teacher approval->Python grade flows.
7. Package only required code, tests and narrowly needed assets into ONE **`curriculum_transfer/3` GitHub Transfer ZIP**, local-only. For `replace` use the actual installed SHA. No direct Drive/GitHub writes, no student data in ZIP. Include a QA ledger inside the ZIP if useful. Stop after selector test for teacher review.

## Deferred but remembered — remaining task list / priorities

The teacher explicitly reprioritized the **Quick Check selector now**, ahead of rebuilding Chapter 5a or Practice. Do not interpret this as abandoning later work.

1. **NOW:** Update Python Quick Check Builder to LG-first teacher-reviewed Easy/Medium/Hard selection. Preserve workflow.
2. Chapter 3 **Practice Bank** future rebuild/review; Assessment already teacher-reviewed to current level; no need to do this before task 1.
3. Chapter 4a **Practice Bank** future level organization; Assessment **30/30 approved**.
4. Chapter 5a Assessment/Practice Bank later rebuild and teacher approval under approved function-goal progressions; do not release unreviewed 5a to adaptive Quick Checks.
5. Refresh the Student Practice Builder with approved practice content; retain choice, self-service, print/Notability.
6. Discuss leveled Practice: student-selected **Basic / Core / Challenge / Extension**, plus **Investigations** such as comparing graphs with Desmos inside Practice Builder (not another difficulty tier); optional extension content. Student chooses their own practice level, not Python.
7. Photomath-style worked instructional solutions and checks.
8. Document the assessment model (paper Quick Checks, scanning, AI Return, teacher review, Python mastery, reporting).
9. Discuss GitHub hosting for assessment-related resources.
10. Grade Physics.
11. Prepare tomorrow's Physics lesson.
12. Prepare Algebra 1 lesson.
13. Grade Algebra 1.
14. **Future performance tasks**: discuss separate PowerSchool performance-task grade entries collectively counting for **10% of overall course grade**. Do not change current grading now.

## Ready-to-paste NEXT CHAT prompt

> Read `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_QC_LG_ADAPTIVE_NEXT_CHAT_HANDOFF_20261208.md` **completely**. Then inspect the **latest installed** `Algebra1_FourWeek_Tool/app/fourweek_quickcheck.py`, M&E approved evidence/mastery code, existing tests, and Chapter 3, 4a, and 5a Assessment Banks in our connected Google Drive mirror. Implement the **Learning-Goal-First adaptive difficulty selector** in the EXISTING personalized eight-question PAPER Quick Check Builder: the existing LG slot allocation stays unchanged, but for each slot choose the student's current **Easy/Medium/Hard tier** from previously teacher-reviewed R/Y/G evidence (**G up one, Y stay, R down one; one change per completed assessment**) and select a less-recently-used, eligible assessment family and valid variant inside that LG/tier. Do not use supporting-skill quotas, legacy Chapter 3 hardcoded product weights, Practice questions, drafts, MC or Extensions. Make swaps obey the assigned LG/tier too. Chapter 4a has 30/30 installed approved families; Chapter 3 has mixed historical metadata and valid tiered core; Chapter 5a is still unapproved and un-tiered, so **do not silently serve it as tiered assessment**. Preserve the current two-page/eight-question papers, source snapshots, scan/AI Return/teacher-review/revisions, grading, reporting, and history; no Practice Builder overhaul or grade formula change. Check the few actual selector ambiguities in the handoff rather than inventing policy. Write tests for tier progression, multiple results on one assessment, small tier pools, approvals, recency, swaps, and regression of old Quick Check workflows. Produce **ONE tested, verified Local-Only GitHub Transfer ZIP**, make no GitHub/Drive writes, and stop for my teacher review. No drift.

**End of handoff.**
