# Algebra 1 Four-Week — Completed Banks, Independent Quality Passes, Practice Builder, M&E and Private Drive: MASTER HANDOFF

**Recorded:** Sunday, December 13, 2026, America/Detroit.  
**Canonical intended repository destination:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_PRACTICE_BANK_QUALITY_PASSES_BUILDER_ME_DRIVE_MASTER_HANDOFF_20261213.md`  
**Companion next-chat prompt:** `ALGEBRA1_FOURWEEK_PRACTICE_BANK_QUALITY_PASSES_NEW_CHAT_PROMPT_20261213.md`  
**Delivery scope:** DOCUMENTATION ONLY. This transfer creates these two Markdown files, changing NO application file, bank question, teacher decision, graph, Assessment eligibility, Quick Check, M&E grade, student record or Google Drive sharing permission.  
**Precedence:** latest explicit teacher directions from December 13 > this handoff for sequencing/snapshot > December 12 Practice Builder variant policy for its settled Builder design > December 12 banks/M&E/Portfolio master handoff on its still-relevant design > December 9 complete 16-task master list for preserved tasks > older snapshots where inconsistent. Above all, current Curriculum Philosophy, its applicable amendments, current Course Framework/Assessment Plans, live files and the teacher's decisions remain authoritative. This handoff is NOT a substitute for reading those sources live.

## 0. Start here — exact teacher concern and work order

Teacher: **“Banks appear complete for the moment.”** This means the eight Four-Week Practice learning-goal banks have been built and approved for the current review stage, NOT that their instructional quality has received all three independent quality passes, and NOT that the Student Practice Builder is integrated.

Teacher: **“I approved almost every question from MathGPT. Was that because these were all good questions or was I tired of doing this?”** The next job is to investigate this honestly, empirically and WITHOUT prejudging either explanation. At the fresh Google Drive-mirrored snapshot below, the teacher actually approved **216 of 216** new MathGPT Practice families. Those approvals remain final installed teacher decisions and must not be silently reversed. A bulk review of 216 families can plausibly increase fatigue; a genuinely strong source can also yield a high keep rate. Approval is NOT a substitute for an independent, blind-to-approval instructional-quality review. The outcome might be keep, refine, consolidate or recommend archiving individual families for teacher discussion. No mechanical target for rejection or artificial flaw-finding.

**Current order, overriding old “do M&E next” notes:**

1. **Quality-review the Practice Banks first**, using the canonical three-pass standard, one chapter-wide pass at a time with teacher conversation between implementation steps. Start with **Chapter 3 Practice Pass 1** (LG 3.1–3.3), then Chapter 4a (LG 4a.1–4a.3), then Chapter 5a (LG 5a.1–5a.2), and Pass 2/3 as deliberately scheduled. The teacher may reprioritize the exact sequence.
2. Review any **Assessment Bank** quality issues and remaining cross-bank fit after Practice reviews; the user's instruction is to make passes on **all the banks** before shifting to Builder, starting with Practice. Do not assume all Assessment passes were completed simply because individual mathematical variation tests passed. Treat Assessment as independent evidence material and protect its approvals/Quick Check eligibility.
3. **Then Student Practice Builder**: implement the already agreed Practice/Assessment 1+3 design safely, with student choice of LG and level, revised bank content, approved graph and offline print/Notability paths.
4. **Then return to M&E and the new private Google Drive/Portfolio system**, including exact student folder permissioning, review reliability and deterministic report/Help Guide/email plans. The teacher will choose which of these to tackle first; do not silently couple or automate publication.
5. **Preserve, but DO NOT start**, other deferred work: Photomath-style guided solutions/possible generic interactive hosting, PowerSchool grading design, Modified Lesson Builder PDF QA, special-ed contact sharing, AP Calculus, Physics and other classroom tasks unless explicitly requested.

**First next-chat execution target:** read the sources below, independently perform **Pass 1 editorial/classroom audit of the current Chapter 3 Practice Bank** (all LGs 3.1, 3.2, 3.3, all levels and existing archived comparators), and present an evidence-backed prioritized concern list for teacher discussion **one issue at a time**. Do not mass-rebuild or change approval flags during that first diagnosis. If the teacher explicitly authorizes a change later, make a targeted local-only transfer with exact current hashes and tests.

## 1. Mandatory new-chat deep dive and live-source check

Read fully and reconcile:

- `memories/Curriculum_Philosophy.txt` and latest applicable philosophy amendments (including Portfolio, Portfolio Progress, print, representations, teacher workspace, shared/standardized content). Current observed base Philosophy v3.19; **practice creates learning, assessment collects evidence**, purposeful abundance and repetition, representations that students genuinely use, deterministic/offline assembly, canonical IDs, registered tool use, and three-pass distinction.
- `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md` (historical 15-question rolling language superseded; newest rules prevail), current `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` and actual exact LG/DM/Supporting Skills, lesson scope and domain limits.
- **This entire handoff**, `ALGEBRA1_FOURWEEK_PRACTICE_BUILDER_VARIANT_POLICY_20261212.md`, `ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md`, `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md`, `LEARNING_GOAL_DIFFICULTY_BANK_BUILD_STANDARD_20261208.md`, `ALGEBRA1_BANK_CONSUMER_CONTRACT_20261122.md`, and the district Graph Tool standards via `Tools/MANIFEST.json` → registered `Tools/graph_tool.py`.
- **FULL historical 16-item master list** (also preserved in Section 10 below): `ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md`; later `ALGEBRA1_FOURWEEK_BANKS_ME_PORTFOLIO_MASTER_HANDOFF_20261212.md` and relevant Dec 10 M&E grading/calibration handoffs. Do not inherit their OLD work order over the teacher's new Dec 13 order.
- **Live full Student Portfolio Visual Contract**: `https://chatgpt.com/space/page_05349ad9e64c8191af409c5245797487`. Later Dec 12 annotations supersede early mockup notes. Existing v13 is a design mockup, NOT a live generator.
- **Current installed files via connected Google Drive mirror before edits:** `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json`, `ALG1_CH4A_FAMILY_SETS_V1.json`, `ALG1_CH5A_FAMILY_SETS_V1.json`, Assessment scope JSONs, `banks/bank_v2.js`, `banks/practice.html`, `app/fourweek_bank_approval.py`, `app/server.py`, registered SVG assets, Student Practice Builder source/consumers, and QA/regression tests. The mirrored source may change each time the teacher clicks Approve. Recheck fresh hashes immediately before every future code package.
- `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt`: schema `curriculum_transfer/3`, approved local root aliases, CREATE/REPLACE with exact SHA precondition, rollback safety, no automatic GitHub write/push/commit/pull, no direct Drive write, no private student data in transfer.

**No file-access assumptions:** local GitHub worktree is mirrored to connected Drive; inspect current mirror *before* asking for uploads. If the source is not indexed, inspect its actual parent folder and relevant manifest. Do not falsely claim `graph_tool.py` is missing; it has been retrieved and used in recent successful Chapter 4a/5a builds. Do not generate substitute coordinate-plane art. Read-only GitHub inspection is acceptable; never GitHub writes.

## 2. LIVE installed-bank inventory (retrieved Dec 13, approximately 06:50 America/Detroit)

The snapshot below is from the **actual connected Google Drive-mirrored current JSON files** inspected for this handoff, NOT from older ZIP promises. **These counts may change after another teacher action; recheck live each new chat.** Each new Practice family has exactly 20 full question variants; every new family currently shows `status=TEACHER_APPROVED`.

| LG | New MathGPT Practice families | Approved now | Numeric versions | Prior Practice families archived/read-only | Bank file |
|---|---:|---:|---:|---:|---|
| 3.1 | 27 | 27 | 540 | 53 | Chapter 3 |
| 3.2 | 27 | 27 | 540 | 77 | Chapter 3 |
| 3.3 | 27 | 27 | 540 | 77 | Chapter 3 |
| 4a.1 | 27 | 27 | 540 | 85 | Chapter 4a |
| 4a.2 | 27 | 27 | 540 | 84 | Chapter 4a |
| 4a.3 | 27 | 27 | 540 | 0 (none preexisting) | Chapter 4a |
| 5a.1 | 27 | 27 | 540 | 44 | Chapter 5a |
| 5a.2 | 27 | 27 | 540 | 42 | Chapter 5a |
| **TOTAL** | **216** | **216** | **4,320** | **462** | three installed chapter JSONs |

Each of the eight LGs has the same *creation* pattern: 7 Level 1, 7 Level 2, 7 Level 3, 3 Explore, 3 Extension. This uniformity is a **review trigger, not a mathematical flaw or proof of bad quality**. MathGPT created exactly these anchors; their 20 numeric versions do not transform them into 540 distinct instructional ideas. Evaluate purpose and concentration at the *family* level, not by tallying variants.

Specific installed bank hashes at the point-in-time review:

- Chapter 3 `ALG1_CH03_FAMILY_SETS_V2.json`: SHA-256 `de1d6e3d0b8ee678918f49853f5a6607b907f55f34e8d3f48e6cd7b68c0d33c2`; version `20261213-local-practice-approval-052239937909Z`.
- Chapter 4a `ALG1_CH4A_FAMILY_SETS_V1.json`: SHA-256 `283c8f22e6f72462cb441f5f16ebd6a65dfe6f95989a075995cabe66cde7e109`; version `20261213-local-practice-approval-055705767131Z`.
- Chapter 5a `ALG1_CH5A_FAMILY_SETS_V1.json`: SHA-256 `4f1db1998001fbce633981c9fa6610125c1ee13df3cf76f19e22dfda0862e808`; version `20261213-local-practice-approval-114935269006Z`.

**Approval meaning:** All 216 MathGPT-derived Practice families are presently teacher-approved for Practice only (`practice_eligible=true`); each original source/variant ID remains stable and Assessment eligibility is false. **Do not equate a green approval badge with an independently completed three-pass QA.** Neither automatically reverse these teacher decisions nor falsely report they are still awaiting approval.

**Archive meaning:** The 462 old Practice families are archived/retired as nonselectable history, with original variants, identities and review provenance retained. The precise LG3.3 current count is **77**, not an earlier build announcement's 81; rely on today's actual source/goal fields, not a stale title-based count. Some lesson IDs from `3.2.1` are attached to other LGs; use canonical assigned LG when auditing archival or selectors. Never delete archives or reactivate them implicitly.

**Current Practice UI:** `Learning Goal → Level 1 / Level 2 / Level 3 / Explore / Extension`; the redundant outer LG accordion and explanatory text are removed. **All five levels start collapsed**, and manually expanded levels remain open after direct approval saves and filter refresh. Direct Approve is a one-click teacher action; selected level reclassification saves in the same action; no duplicate approval. `Needs approval`, `Approved`, and `All / archive` filters remain. Historical archived cards read-only. After changing the actual bank JS, check the page and all other chapters; a prior SHA mismatch was caused by building a viewer fix from an outdated mirror snapshot, and had to be rebased. Don't bypass SHA checks.

**Representations:** Graph-heavy 4a.3 has 540 student worksheet grids + 540 answer SVGs. Other LGs also have verified district-generated SVGs and explicit static routes. Actual *print appearance* still merits independent Pass 3 inspection, especially the teacher's strongly preferred canonical -10..10 plane: thin grid, heavier dark axes, well-positioned tick labels, closed plotted points unless excluded, readable graph proportions, minimal caption clutter. The teacher previously flagged a bank graph that did not match the canonical axis/tick layout; a server 200 response or SVG parse is not a visual/print fidelity guarantee.

## 3. Parallel Assessment families and exact Practice-use boundary

**Assessment Bank:** organized by learning goal, **Easy / Medium / Hard** mastery families and separately approved optional Extensions. Assessment questions are independent evidence candidates; their original `variants` **V01–V12** (full questions and printed IDs) remain the assessment/Quick Check pool as existing rules permit. Assessment may have test-only MC and archive records separate from normal Quick Checks. Teacher approvals are final; no second approval after reclassification. Assessment QA must preserve scans, grade and frozen personalized source maps.

**Practice Bank:** five levels as above; scaffolds, prerequisite skills, method-building, conceptual work, reflection/error analysis, genuine Explore and constructive Extension. A complete multipart question is **one family/question**, not three separate selection units. Apply is a task type *within a level*, not a sixth level. Practice generates learning; its completion is NOT M&E evidence. Original CPM textbook Review & Preview is separate, preserved and not invented by this workflow.

**Assessment-derived Practice reserves:** for already-approved Assessment families there is a separate `practice_variants` array **V13–V24**; those are the reusable assessment-family structures with different verified numbers intended for Practice only. Do not append these versions to the Assessment `variants` or expose them in Quick Checks/Tests. `assessment_eligible=false` and practice-reserve provenance must remain explicit. Student Practice Builder consumption of these reserves is **future work**, NOT already live because they exist in the bank.

An inventory of *currently approved Assessment families with 12 available Practice-reserved versions*:

| LG | Approved Assessment families | Of these, full V13–V24 reserves |
|---|---:|---:|
| 3.1 | 24 | 24 |
| 3.2 | 36 | **28** |
| 3.3 | 26 | 26 |
| 4a.1 | 25 | 25 |
| 4a.2 | 25 | 25 |
| 4a.3 | 24 | 24 |
| 5a.1 | 24 | 24 |
| 5a.2 | 24 | 24 |
| **Total** | **208** | **200** |

**Important deferred Builder preflight:** eight teacher-approved LG 3.2 Assessment families lack complete V13–V24 reserves. This does **not** invalidate the existing Practice Bank or teacher approval, and every relevant level still has at least three reserves at this snapshot. Before implementing Builder, inspect the exact eligible family pool by selected LG/level and decide whether those eight need practice reserves; never silently use Assessment V01–V12 for Practice. Do not change them in the present handoff.

## 4. The approved Student Practice Builder plan — DO NOT REINVENT

**Authoritative newer policy:** `ALGEBRA1_FOURWEEK_PRACTICE_BUILDER_VARIANT_POLICY_20261212.md`, read in full. Its newer 1+3 decision supersedes older independent-Practice-only and lesson-first default designs. Implementation is not authorized by this handoff. The actual installed student Builder must still be freshly inspected before starting code.

**Student choice:** Select a **Learning Goal** and **Level 1 / Level 2 / Level 3 / Extension**. Explore remains available for purposeful teacher-led use, not a routine independent-level choice. Conventional `x,y` for linear functions, slope and graphing; variable diversity is welcome for exponent/distribution/algebraic-symbol tasks when it does not distort the mathematical purpose; contextual function names `C(d),T(t),W(t),P(l,w)` stay meaningful.

**Default independent paper/digital practice = FOUR complete questions:**

- **Q1:** ONE genuinely useful, teacher-approved **Practice Bank** question/family at the selected level. It should provide a relevant scaffold, supporting method, prerequisite or misconception check, ideally preparing the student for the next three tasks. Keep all its multipart subparts together.
- **Q2, Q3, Q4:** THREE **distinct teacher-approved Assessment Bank families** of the same LG and appropriately mapped level, but use exclusively **their Practice-reserved V13–V24** numeric versions. These are assessment-aligned independent practice—not Quick Check records. No exact Assessment V01–V12 reuse in a practice sheet. Do not count a/b/c as three questions or fill slots by randomly repeating the same source family.
- Map student Level 1/2/3 to Assessment Easy/Medium/Hard. An Extension sheet uses genuine approved optional Assessment Extension families for Q2–Q4, not a Hard family mislabeled Extension. If fewer than three distinct eligible reserves at a selected level, show an honest shortfall or seek a teacher-approved fallback; no unreviewed or wrong-tier items.

**Usage is not rigid universal 1+3:** The whole-class projected problem set may favor about three Practice families and one Assessment-derived variant; intervention groups often favor more purposeful scaffolds and a concluding independent check. Those are *teacher-selectable modes*, not automatic mandated percentages. The default independent 1+3 is fixed unless the teacher later changes it.

**Protect existing student workflows:** Learning Goal and difficulty chooser, new numerical version, offline deterministic rendering, shared approved CSS/MathJax, worked solution access, printable/downloadable PDF, Notability share, existing student access/Portfolio navigation, student I Can preselection from Portfolio, teacher projection and M&E source provenance boundaries. Verify actual current UI and renderer before changing it. Do not add unreviewed freeform AI question generation. No automatic scoring/grade changes. The long-range Student Portfolio QR/link should open Practice Builder with the relevant I Can/LG selected, not a redundant Student Bank page.

**Quick Checks are NOT Practice:** paper-based, independent, personalized and separately reviewed M&E evidence. Current builder has eight printed questions and recorded per-question provenance; numerical Practice requests and completion must not touch M&E's last-eight score projection, adaptive Quick Check difficulty selection, scanned evidence, annotations or PowerSchool. Different numeric variants can teach the same mathematical structures without turning practice into graded evidence.

**After quality passes:** pilot the 1+3 design on at least one LG at Level 1/2/3/Extension, inspect full printed/Notability output and the exact source family+version map, test reroll without repetition, verify graph assets and solution isolation, and have the teacher review actual student-use quality before broad rollout. Do not claim the Builder is finished merely because bank metadata has Practice reserves.

## 5. Canonical three-pass audit — independent of teacher approval and prior generator QA

**This is REVIEW of an EXISTING bank: use the THREE-PASS QUALITY STANDARD.** It is distinct from a five-pass construction recipe. Each teacher-requested pass is **chapter-wide**, runs all shared regression safeguards, produces an evidence ledger, and stops for teacher feedback. Historical good work stays intact.

### Pass 1 — Editorial / student learning value (FIRST next chat)

A blind-to-approval independent audit across the current Chapter 3's 81 new MathGPT Practice families; then Chapter 4a's 81; then Chapter 5a's 54 on separate agreed passes. Do not use installed `TEACHER_APPROVED` as a quality-score input. Use exact current LG/DM/Skills-and-Methods to build a **coverage and redundancy map**, and compare all candidate families both *within each level* and *against other levels, the other LGs, Assessment anchors and archived material*. Decide whether each family gives a genuinely different student **mathematical thinking job** rather than a new surface story/number swap.

Classroom checks: meaning and accuracy of student directions; intended difficulty, time/workload, signs/fractions/parameters and readability; usefulness of worked reasoning rather than token follow-up questions; valid contextual units; high-quality application where it changes the job; scaffolding/progression from Level 1 to independent Level 3; Explorations that actually require investigating, noticing or explaining; Extensions that genuinely construct, justify, reverse engineer or connect representations; 9th-grade cognitive accessibility, writing space and presentation. The teacher's **“less is more”** means not keeping 27 merely to fill 7/7/7/3/3. Retain worthwhile abundance for true differentiation, not quota-filler. A first pass can recommend **KEEP**, **REVISE**, **COMBINE/CONSOLIDATE candidate**, or **ARCHIVE candidate**, with evidence and estimated classroom benefit, but these are ADVISORY until the teacher chooses.

**Special review flags, NOT pre-decided errors:** LG 3.1 exponent property cases must be distinct and variable-friendly; LG 3.2 multiplication/distribution should avoid repetitive routine tasks and preserve good generic rectangle/multipart work; LG 3.3 solving/identities/contradictions should not sneak back algebra tiles or inadvertent repeated-number ambiguity. Ch4a graphs/linear relationships must keep `x,y`, canonical student grid, slope/starting value relevance. Ch5a function recognition should show genuine variety and correct endpoints. In LG 5a.2, scrutinize whether any algebraic *nonlinear inverse solving* goes beyond the approved DM03 boundary (algebraic solving `f(x)=b` is linear; nonlinear zero/one/multiple may be read from tables/graphs) versus useful teacher-directed exploration. Flag source examples requiring quadratic solving for teacher discussion; do not silently erase them.

**Fatigue vs quality:** We cannot infer teacher fatigue from the approval fraction alone. Produce a credible, non-performative second opinion with precise examples and comparisons: explicitly call out both excellent families and candidates for removal, and state when a recommended cut is for overlap/low incremental value rather than a mathematical error. Do not create a quota of bad questions or turn every harmless similar number variation into a separate problem family.

Suggested Pass 1 ledger columns: chapter/LG, installed family ID, tier, question title and anchor, DM/skill IDs, specific mathematical job, scaffold vs independent role, closest overlapping family ID(s), difficulty/reading/representation comments, recommendation, evidence/examples (version IDs), teacher action requested, regression-protection notes. Keep **family IDs** untouched. Separate 'review recommendation' from actual `status`. Use canonical reporting states PASS / REPAIRED / BLOCKED / NOT INSPECTED / NOT VISUALLY VERIFIED where accurate.

### Pass 2 — Independent math, every variant and solution

Not merely verifying that all questions were generated or previously compiled. Independently recompute every question's visible inputs/outputs, symbolic equivalence, table values, graph intercepts, domain/range, horizontal-level solution counts, open/closed inclusion, fraction/sign constraints, source parameter bounds, student answer and genuinely *worked* teacher steps. Check the **20 actual variants** in each surviving family and each multipart subpart, comparing difficulty invariance across versions. Fix inadvertent `1x`, repeated numbers in different roles, degenerate problems, contradictory prompts and omitted conditions according to approved standards, with teacher review for changed math. Preserve a complete audit evidence ledger; do not claim mathematical certification based on a structural JSON check or a random sample alone.

### Pass 3 — Actual display, graph-print, MathJax, runtime and student experience

Use the real offline MathJax engine/shared approved CSS and canonical renderer; visual test live desktop/narrow widths, answer reveal and version changes, tables, generic rectangles, axes/labels, SVG assets, graph endpoints, question workspaces and teacher solution placement. Specifically compare registered district Graph Tool's intended **print line weights and label positions** (not only valid SVG or HTTP 200), especially after the teacher flagged a nonmatching Chapter 4a coordinate plane. Use the registered tool via its manifest; no hand-drawn substitutes. Test print/PDF and Notability when the relevant student artifact/Builder is available; disclose NOT VISUALLY VERIFIED when not actually rendered/printed. Check that archive filters, collapsed level controls and direct approvals remain stable. Do not change student-facing bank/question text in a cosmetic pass without independently rechecking its solution.

### Implementation / QA discipline for each pass

- Inspect **all in-scope current families**, including the 216 new anchors when their chapters are reviewed, and relevant approved/archived comparators; sample rendered cards by representation but explicitly distinguish sampled from exhaustive.
- **One chapter-wide pass per user request**; stop for teacher feedback before next pass. The teacher prefers **one substantive revision at a time before rebuilding**; present the ranked concerns and discuss them, rather than performing a single mass rewrite or resetting all 216 approvals.
- Never silently auto-retire, demote, reject, reapprove, or duplicate an already teacher-approved family. If a teacher authorizes a concrete change, protect old question identities/versions and prior approved source maps and record changes as a new version/curation decision where the existing contract supports it.
- For authorized repository changes, deliver **ONE tested `curriculum_transfer/3` ZIP**, link first and last, no standalone PM files, and no GitHub writes; create exact SHA-guarded replacements and regression tests. Keep tests that recognize already-approved families (do not assert all 27 still pending).

## 6. M&E return after bank + Builder work — protected decisions, remaining verification

**M&E numeric grading is settled 0/1/2/3/4/5/N.** Targeted mathematical skill and process matter more than minor arithmetic slips; a 5 may tolerate a minor arithmetic error when the target skill is demonstrated. Zero is unrelated/irrelevant understanding, not blank; N is blank/missing/no verifiable response, **not** automatically any difficult-to-read attempt. Score only verifiable work, flag uncertain scans/transcription and leave teacher final decision. When genuinely between 2 and 3, teacher prefers rounding up if evidence warrants it. Teacher review/override is independent of AI recommendations. The six anonymized calibration anchors apply to future grading AI requests; private scans must not enter repo ZIPs.

Preserve exact frozen personalized printed questions, source-map `PRINTED_QUICKCHECK_SOURCE.json`, student/question IDs, original scans, returned annotated pages, answer keys/solutions, teacher-approved scores, duplicate/correction handling, scan date/identity and the self-contained AI Request/Return workflow. **Last-eight** per-LG mastery rule and current Quick Check difficulty selector are protected. Verify any remaining numeric-to-rolling compatibility only when specifically authorized. Practice and student Practice Builder interaction do not create this evidence. Independent Quick Checks/Checkpoints/Tests collect it.

When resuming M&E: read newest M&E source/transfer logs and Dec 10 calibration and scan reliability handoffs; compare what has actually been installed and used. Discuss narrow remaining defects one at a time. No grading algorithm redesign, silent N reinterpretation, stale legacy G/Y/R conversion, broad cleanup or restoration of prior removed grades without explicit teacher direction.

## 7. New private Google Drive student system / Portfolio — later work, not mixed into bank QA

The teacher's Google Drive for Desktop mirror is also the intended **local, permission-controlled private publication system** for individual student pages and progress report PDFs, NOT an invitation to publish private data to public GitHub or use native Google Docs for the master PDF.

**Recent concrete setup:** the local `maps_student_pages` folder initialization script targeted `My Drive/~Curriculum/__MAPS_Student_Pages` using the local current Four-Week roster. At the Dec 11 run the teacher reported **78 active students** and 78 total folders after **76 new folders plus 2 existing**; this is a point-in-time teacher-reported result, not a verification of current permissions or file links. No roster data belonged in the transfer. The teacher subsequently wanted a deliberate script to give **view-only access to the appropriate student, parents/guardians and authorized special-education personnel**. Permission policy, identities, exact group membership, behavior for changes, audit/rollback and current Drive sync must be reviewed before executing sharing; don't assume sharing is already completed. Never put student names, emails, classes, accommodations, scans, grade histories or individualized URLs in a generic GitHub Transfer ZIP.

**Approved visual/report direction from the live Portfolio contract:** Python-generated **static private PDF** in the local Google Drive synced student folder with stable professional styling; refresh as approved evidence changes (teacher considered about four times weekly); **three compact chapter graph/report pages**, not rejected sprawling v5; summary table and latest eight annotated Quick Checks on page 3, with links `VIEW LAST 30 >`, `GO TO LEARNING LADDERS >` and `GO TO PRACTICE BUILDER >` in specified positions. Recent-eight in Portfolio is not M&E last-eight grade calculation. Monday reflection and Learning Ladders are separate. Full live visual contract is required before implementation; latest December 12 revisions override old sample PDF contents.

**Help Guide:** identify up to **four lowest-scoring learning goals** in the most recent **32 teacher-approved numeric question records**. Average 0–5 by LG; exclude N, no minimum count, stable LG-ID tie-breaking; this priority rule does not change the last-eight mastery engine. Render **5–8 bank-derived problems per priority LG**, a concise rule/hint and `ASK:` prompt according to final layout. Any student-specific diagnosis needs actually verified evidence; do not invent AI judgments after teacher approval. Photomath-style guided steps/interactives are separate planned resources, NOT yet implemented.

**Sunday weekly email direction:** whole-class message → optional personal teacher message → private full Portfolio PDF link → **same complete two-column LG/NOW/CHANGE table from page 3** (including `— not reassessed` distinction) → Practice Builder link. Underlying M&E-approved data and chart/summary should be generated deterministically; no separate AI makes student rankings after the teacher approves scores. No mass emailing or permission changes without separate teacher authorization.

## 8. Source hierarchy and quality-sensitive exceptions

- **Purpose over count.** Strong practice may appropriately recur across grades or representations, but empty duplicate quantity is not learning. No content selection by raw family count, DOK/Bloom quotas or automatic one-family-per-skill matrix.
- Distinct groups: chapter 3 exponents/distribution/solving; Chapter 4a **LINEAR RELATIONSHIPS** (not original CPM Ch4 systems); Chapter 5a **FUNCTIONS** (not original CPM Ch5 sequences). Official exact LG, DM and supporting skills must come from live Four-Week Assessment Plan, not recollections.
- **Variable policy:** use x/y for coordinate plotting, slopes and linear equations; use other meaningful symbols for exponent/distribution/identities and literal contexts. Do not change axes and dependent variables just for superficial variety.
- **Numeric clarity:** sample varied justified coefficients, signs, and roles; avoid fake difficulty by same-digit collision, needless 1 coefficients, flattened distribution, signs that unexpectedly break the target skill or off-grid graph points. Preserve source-faithful cases and intended repetition.
- **Teacher review is final; not a QA blanket waiver.** Keep approvals intact until the teacher decides on particular refinements; no second approval for unchanged question structures merely because a new pass was run.
- **Answers vs future Photomath:** 20 versions' mathematical verification is not proof that every solution is pedagogically clear. Future deeper guided worked steps can improve answer presentation without redesigning whole banks. Preserve good existing work.
- **Graph fidelity** is content, not decoration: use canonical district Graph Tool, student coordinate grids and correctly plotted key, print weights, axis numerals, closed dots unless open specified, no incidental captions, proper contextual units.
- **Safe local transfer** is the only repository mutation channel: code or documentation ZIP, schema-3, approved root, exact paths/hashes; user installs and manages GitHub Desktop. The Drive mirror is a source-inspection aid, not write permission.

## 9. QA goals and expected deliverables for the NEXT CHAT

At beginning, independently re-open all authority; then audit the Chapter 3 Practice families even though they currently show teacher approved. Produce a **Chapter 3 Pass 1 evidence ledger and prioritized written findings**: meaningful strong exemplars, pairs/clusters that overlap, likely difficulty mistakes, missing supporting-skill coverage, any weak/contrived Apply, Explore or Extension, and how those would affect the four-question Practice Builder. Include EXACT family IDs, questions/selected excerpts as needed and learning-goal/level location. Use a blind quality evaluation—not a claim that all 27 per LG must be kept.

**Next chat should first discuss findings; no automatic edits.** Teacher decides individual changes/archivals and when to run the next pass. If an actual code/bank update is expressly authorized, verify the latest SHA and package one tested ZIP. Do not start Builder, M&E, Drive permissioning, grading change, Photomath or Portfolio implementation during the first Pass 1 review.

## 10. The complete preserved 16-workstream master task ledger (updated status)

The Dec 9 master handoff is the origin and remains an authority to read in full. These 16 items are preserved rather than dropped, with superseded old priorities marked as historical:

| Original # | Workstream | Dec 13 interpretation / next decision |
|---:|---|---|
| 1 | Chapter 4a.1 Practice Bank rebuild | **Built, 27/27 approved**; independent three-pass quality review now pending. |
| 2 | Chapter 4a.2 Practice Bank rebuild | **Built, 27/27 approved**; three-pass quality review pending. |
| 3 | Chapter 5a Assessment and Practice Bank rebuild | **Both LGs built** with 27/27 Practice approved each; complete independent quality passes remain to review. |
| 4 | Student Practice Builder bank integration / refresh | **NEXT MAJOR BUILD after quality passes**; settled LG/Level + one Practice scaffold + three distinct Assessment V13–V24 structures. Test offline PDF, Notability, new version, student links. |
| 5 | Adaptive Quick Check per-LG difficulty selector | Verify installed current behavior later with M&E; do not alter last-eight or selector during bank/Builder QA. |
| 6 | Photomath-style step-by-step solution standard | Deferred; examine actual reviewed family examples when teacher returns to this. Generic interactive assets/code may later be GitHub-hosted (never private student data). |
| 7 | Document/standardize Assessment + Practice model | This handoff records current design; after quality passes update formal standards only when teacher approves revisions. |
| 8 | GitHub hosting for appropriate interactive bank resources | Previously discussed only; no public publishing or remote Git writes authorized. |
| 9 | PowerSchool semester LG weighting / performance task (~10% proposal only) / midterm/final | **OPEN GRADING DISCUSSION, NOT DECIDED.** Weigh reliability vs curriculum value, avoid double counting. No auto-weight changes. |
| 10 | Historical Portfolio / contacts / Course Tool integrations | After Builder and M&E work, verify student pages, scans, history, roster/contact permissions, private Drive links; do not destroy source evidence. |
| 11 | Modified Lesson Builder for Chapters 4a / 5a and PDF QA | Separate deferred task; ensure correct chapter maps and exact Save Lesson → PDF print readability. |
| 12 | Physics grading | Earlier external classroom task; current status not reverified. |
| 13 | Build next Physics lesson | Earlier noted completed/historical; any new lesson needs teacher instruction. |
| 14 | Algebra 1 lesson creation | Separate workstream; current status not reverified. |
| 15 | Algebra 1 grading | Separate workstream; current status not reverified. |
| 16 | AP Calculus 5.3 notes/practice/teacher guide and 5.1-style bank follow-up | Separate external curriculum task; preserve exact graph/source fidelity, do not merge with Four-Week banks. |

**Extra newest workstream not to lose:** private Google Drive student-folder **view-rights automation** for student, guardian and authorized special-ed staff; current folder creation is not evidence of correct sharing or publication. Student Portfolio/Help Guide/weekly email remains a separate teacher-reviewed later phase. The teacher's latest priorities override any obsolete “NEXT” tags in the Dec 9/12 historical handoffs.

## 11. Final handoff state and change discipline

This documentation-only transfer makes no claims that **quality passes**, **Student Practice Builder 1+3 integration**, **M&E finish**, **private sharing**, **Portfolio generator**, **Photomath interactives** or **Sunday delivery** are already finished. It does establish a verified **bank content/approval snapshot** and clear tasks for the next discussion.

If an original MathGPT `.md` is needed to compare exact source wording, prefer current chat/project attachments and the connected Google Drive mirror; do not ask for repeat uploads before searching. If a source is truly unavailable, say so. Earlier automated math checks and browser tests are helpful construction evidence, not substitutes for the new independent three-pass curriculum review.

**New-chat prompt follows as a standalone companion Markdown inside this SAME transfer ZIP.** The user should start the next chat with that prompt, then inspect findings one issue at a time before any proposed rebuild.

**End of master handoff.**
