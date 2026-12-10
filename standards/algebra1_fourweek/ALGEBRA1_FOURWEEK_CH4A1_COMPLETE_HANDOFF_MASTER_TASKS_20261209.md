# Algebra 1 Four-Week — COMPLETE next-chat handoff, master task list, and Chapter 4a.1 Practice rebuild

**Authoritative consolidation dated:** December 9, 2026 (America/Detroit).  
**Canonical path:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md`  
**Companion copyable prompt:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_NEW_CHAT_PROMPT_20261209.md`  
**This package's scope:** handoff documentation ONLY; it does not modify banks, grades, apps, or teacher approvals.  
**Next execution task:** Chapter **4a.1 Practice Bank** curation and five-category review UI.  
**Precedence:** latest explicit teacher decisions in Dec 9 conversation > this consolidation > prior Dec 9 detailed 4a.1 handoff > older Dec 8 LG-first handoff > Dec 6 Big Picture when incompatible. Live code/data must always be re-read before implementation.

## 1. Why this document exists, and hard boundaries

The preceding `Algebra1_FourWeek_Ch03_Review6_Locked_Ch4a1_Handoff_20261209_GITHUB_TRANSFER.zip` contained Chapter 3 **Review6 approval code** and a strong Chapter 4a.1 pedagogical handoff, but **omitted the complete task list and the later PowerSchool weighting/performance task/exam discussion**. This document corrects that omission, and contains the full earlier 4a.1 handoff in section 7 below, with stale install assumptions corrected. The companion prompt explicitly points to THIS complete handoff. The old handoff remains historical; do not mistake its absence of tasks for a decision to drop those tasks.

**Never assume a delivered ZIP is installed.** At consolidation, the latest fetched connected mirror copy of `ALG1_CH03_FAMILY_SETS_V2.json` was version `20261209-ch3-lg33-teacher-review5-revisions-v6` (SHA-256 `3cb0428f4c149fbe9f6d00f4e40f362c613cbbb57fb495e2f639492364614139`). The preceding Review6 ZIP packages version `20261209-ch3-lg33-review6-approvals-locked-v7`. Verify local transfer log and then mirror readback to know whether v7 is actually installed. **This new handoff-only transfer does not itself lock Review6 approvals**; the preceding transfer must be successfully applied if not already.

**User's hard delivery rules:** read latest local-source mirror before edits; preserve GitHub read-only access; deliver code changes only as ONE GitHub Transfer ZIP with `curriculum_transfer/3` manifest and SHA-256 existing-file preconditions; user installs locally and uses GitHub Desktop; no auto pushes, pulls, commits, or direct Drive writes. `maps_memories` and `algebra1_fourweek_tool` are known root aliases from the preceding transfer, but always verify before code packages. Do not publish student data, IDs, grades, scans, contacts, accommodations, or private Portfolio records.

## 2. Current finished work and important outstanding review details

- Chapter 3 **Assessment Bank**: learning-goal-first Easy/Medium/Hard assessment categories; preserve approved active questions, MC test-only category, extensions and archived material. Assessment is separate from Practice; practice-only questions NEVER become Quick Check evidence. The newer question philosophy is settled; do not reopen it.
- Chapter 3 **Practice Bank**: learner/navigation structure `LG 3.1/3.2/3.3 → Level 1 / Level 2 / Level 3 / Explore / Extension`. No supporting-skill menu between LG and level. The five categories are accepted, and **Apply** is a type/tag woven into them rather than a sixth category.
- **LG 3.1:** 31 active-or-review families by level: 11/9/7 numbered, 2 Explore, 2 Extension. **30 teacher-approved**; 1 needs changes. Teacher praised the "design three different equivalent power structures" Extension; this is a reusable pedagogical pattern, not just a subject-specific exercise.
- **LG 3.2:** 35 active-or-review families: 10/12/9 numbered, 2 Explore, 2 Extension. **32 teacher-approved**, 3 still need changes. Many low-value repeated multiplication tasks were retired; ordinary trinomial × binomial work was moved toward Level 2 where appropriate. Generic rectangles are valuable, but keep equal-cell tables, no placeholder underscores, and ample writing space.
- **LG 3.3:** The **preceding Review6 ZIP** sets 28 active-or-review families: 8/7/9 numbered, 2 Explore, 2 Extension; **26 teacher-approved, 2 Needs Changes**, with the other rejected unsuitable material archived. Seven algebra-tile lesson families were removed from active review and the other archived tile families hidden from the reviewer (source retained). No algebra-tile skill questions should reappear. Five pending new/revised LG 3.3 families received teacher approvals in Review6. Check actual installation before reporting this as live.
- Previously retired duplicates are preserved in the archive rather than treated as candidates to inflate a bank. Original Assessment question IDs and printed historical snapshots are protected. The teacher wants *multiple independent quality passes*, not mechanical reclassification.
- **Quick Check graph layout:** after a directly repaired 156-page PDF, the permanent builder change had a **better first print test** (teacher confirmed). Large legible graphs, side-by-side A/B, preserve existing vertical question space, duplex four questions/page. The graph task can be considered test-improved; no reason to revisit it during this Chapter 4a.1 bank rebuild.
- **Student Practice Builder:** the existing builder has not yet been changed to match the new Chapter 3 five-category view. The next bank task should preserve its existing functionality; its eventual LG/Level integration is a separately tracked future task.
- **Review6 companion ZIP vs this ZIP:** earlier ZIP is the code/approval transfer. THIS ZIP is documentation-only. Neither starts the 4a.1 rebuild, which belongs to the next chat.

## 3. Full working task list — NEVER drop these in a new chat

These are the accumulated tasks from the project's December 8–9 working list and earlier handoffs, with latest user priorities overriding stale schedules. **Only item 1 is authorized for actual development in the next chat.** "Pending" reflects the working list, not a verified current classroom deadline or claim a tool is broken.

| Priority | Task / workstream | Status and next action |
| --- | --- | --- |
| **1 — NEXT** | **Chapter 4a.1 Practice Bank rebuild** | **Open.** Curate LG 4a.1 (4a.1.1–4a.1.4) with five-category Practice navigation, 7–12 quality families per numbered level as a loose range, 1–2 Apply each, 2–3 Explore/Extension, Chapter 3 review workflow. Stop for teacher review. |
| **2** | **Chapter 4a.2 Practice Bank rebuild** | **Pending.** Start only after 4a.1 review, use same philosophy. Preserve approved Chapter 4a Assessment Bank. |
| **3** | **Chapter 5a Assessment and Practice Bank rebuild** | **Pending.** Two LGs, six lessons. Review graphical fidelity and variety (domain/range; mapping diagrams; graphs with appropriate open/closed endpoints and nonlinear examples); teacher approval before any assessment eligibility. Current older bank is not necessarily tier-eligible. |
| **4** | **Student Practice Builder bank integration / bank refresh** | **Pending.** Verify teacher-approved Practice source changes actually propagate. Make student UI LG → Level 1/2/3, Explore, Extension while keeping on-demand new-number variation, worked solutions, print/Notability and approved CSS; do not silently mix Assessment content into Practice. Separate from new-bank curation. |
| **5** | **Adaptive Quick Check per-LG difficulty selector** | **Verify current installed state before deciding remaining work.** Earlier handoff described G up/Y stay/R down and pending Python implementation; a later task list labeled an Adaptive Quick Check first draft as done. Do not claim final activation without current source/functional test. Preserve eight individualized paper questions, allocation and teacher-reviewed evidence; avoid grading policy changes. |
| **6** | **Photomath-style step-by-step solutions standard** | **Future discussion/test.** Revisit on an actual bank problem; a math engine validates truth but teaching order/explanation must be authored and reviewed. Preserve strong existing solutions rather than mass-rewriting them. |
| **7** | **Document and standardize approved Assessment + Practice bank model** | **Pending documentation.** Capture seven LG progressions; distinct family/parallel version difference; Easy/Medium/Hard Assessment; five student Practice categories; Apply tagging; 3-pass QA; approval/retirement; avoid filler; exemplar Explore/Extension patterns. |
| **8** | **GitHub hosting for bank resources / original HTML interactives** | **Discussed idea, implementation not committed.** Consider online hosting only for appropriate public assets; protect private curriculum content and student/grade data. Earlier list marked the discussion itself completed, so don't reopen unless requested. |
| **9** | **PowerSchool semester grading: learning-goal weights, Performance Tasks, midterm/final exams** | **Deferred discussion — IMPORTANT.** See section 4. Do NOT implement or claim a weighting decision. |
| **10** | **Historical Portfolio evidence/contacts and Course Tool integrations** | **Existing M&E and scanning workflows operate; exact remaining migration/translation tasks require verification.** Earlier architecture plan mentioned Portfolio data translation before picker upgrades; do not rebuild working systems without a specific user direction. Preserve contact, rollup, reports, review, privacy and manual email controls. |
| **11** | **Modified Lesson Builder for 4a/5a and PDF output QA** | **Separate outstanding verification/adjustment.** User previously requested 4a/5a handling and exact Save Lesson → PDF legibility. Preserve note sheet/lesson flow and approved CSS. Do not fold into bank rebuild. |
| **12** | **Other classroom work: grade Physics** | **Earlier pending item**; user may have completed it since. Keep on list, don't automatically schedule. |
| **13** | **Other classroom work: build next Physics lesson** | Previously marked completed on the Dec 9 working list; keep in completed/history unless teacher requests another. |
| **14** | **Other classroom work: build Algebra 1 lesson** | Earlier pending item; distinct from this bank rebuild. |
| **15** | **Other classroom work: grade Algebra 1** | Earlier pending item. |
| **16** | **AP Calculus materials/pacing follow-up** | **Separate curriculum work if still current.** Requested accurate 5.3 notes+practice HTML/PDF, associated assessment materials, teacher guide and a 5.1-style bank, with exact graphs/source fidelity; do not substitute or conflate with Algebra 1 Four-Week work. |

**Done/recent milestones (not pending rebuilds):** Chapter 4a initial component banks and 30 approved Assessment core families; Chapter 3 review UI, repeated-family cleanup and Review6 approval transfer (check install); paper Quick Check graph-format first successful test; initial adaptive Quick Check builder draft (do not infer Python selector final validation); historical Chapter 3 review viewer task. No new grading rule has been authorized by those milestones.

**One item at a time.** The teacher explicitly dislikes drift and unnecessary reopening of settled design. The next chat should implement #1 only. Other tasks remain on the handoff until discussed or verified complete.

## 4. PowerSchool / Performance Tasks / exams — important parked discussion

The teacher explicitly asked to add a dedicated future discussion, possibly together with **Performance Tasks**: Should **PowerSchool Learning Goal categories receive progressively less weight over a semester** because early LGs have more assessment opportunities and later LGs have had less time? Their specific thought experiment: should LG 1.1 have a bit more weight, LG 1.2 somewhat less, LG 2.1 less, etc.? Do not mistake this as an approved formula. Need compare **equal LG weights vs mild progressive taper** against realistic student histories, and distinguish (a) *confidence/reliability due to number of opportunities* from (b) *instructional importance of newer skills*. More evidence does not automatically mean a goal deserves more weight; newer more complex mathematics should not be unreasonably discounted. This is an OPEN teaching/grading discussion.

**Performance tasks:** an earlier discussion floated entering Performance Tasks as a separate PowerSchool component, collectively **10%** of the semester grade. Treat **10% as a prior proposal for examination**, not a final locked weighting. Define purpose, scoring and balance with LG categories before implementation.

**Exams:** include the **midterm and final exams** explicitly in this same conversation: should they be separate PowerSchool-weighted categories, feed LG evidence, serve both, or have a carefully designed combined role? Consider weighting, timing/coverage, growth, and avoiding accidental **double counting** of the same demonstration both in an exam category and in its LG. Avoid auto-changing grading, teacher-approved evidence, letter grade mapping or PowerSchool exports.

**Current rolling-grade distinction:** The later teacher-approved *Four-Week* direction is **rolling last eight eligible/reached assessed question attempts per LG**, **not** the stale Dec 6 Big Picture's rolling 15. The Dec 5 general simulator also contained 25/20/15 exploratory policies; those are not permission to overwrite the latest four-week rule. Practice is not grade evidence. Grading takes place only on completed, scanned, AI-graded, **teacher-reviewed/approved** work. N/unreached is excluded; corrected grading returns must not create duplicate evidence. The proposed PowerSchool **category weights are a different issue** from (and must not silently modify) the per-LG rolling evidence engine. Any numerical grade boundaries or semester PowerSchool mapping require their own explicit settled decision.

**Status:** DEFERRED. The user said, 'We will discuss more.' Do not model weights or modify PowerSchool yet unless invited. This item must survive chat transitions.

## 5. Operational, privacy, and anti-drift rules

- Chapters in the four-week pilot are **3** (exponents, distribution, solving), **4a** (linear relationships), and **5a** (functions); don't mistake Four-Week 4a for original CPM Chapter 4 systems or 5a for original CPM Chapter 5 sequences.
- Preserve the teacher's printed personalized **eight-question Quick Checks** (two letter-size pages, four questions/page, duplex, alternate gray/white packet headers), existing fixed question snapshots, QR/IDs, 600-dpi document feeder scanning, existing AI Return ZIP grading and teacher review, corrections, grading rolling evidence, email/reporting and historical traceability. No new online quiz flow is implied.
- Review files exported from bank UI are teacher **feedback**. They do not write/auto-approve installed source. Only a source-backed Curriculum Transfer after teacher review locks approvals; new/revised questions must start teacher-pending.
- Data tables: compact x/y tables with uniform, MathJax-measured column widths; generic rectangles large equal-width columns/cells, sufficient white writing space, with **no underscore blanks**. Present precise LaTeX/subscripts. Graph axes, labels and lines must print legibly; side-by-side comparisons where appropriate; no distorted graphs.
- No algebra tiles in active LG 3.3 Practice; do not conflate excluded lesson 3.2.1 provenance with legitimate equations or generic rectangles.
- Existing class/scanning/contact folders are private, outside transfers; never place student records in the ZIP or public GitHub. Course-tool infrastructure and offline-first deterministic content selection must continue working.
- Review the currently installed bank and renderer from **connected Drive mirror** before code edits, verify exact hashes/preconditions, and inspect previous teacher approval JSON when available. Read-only GitHub is secondary, never automatically modified.

## 6. Current connected sources and references (point-in-time, recheck before new code)

- **Chapter 4a bank:** `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_FAMILY_SETS_V1.json` Drive `1j34BUOJKu3NIQCADNpid0_Toyjo88CGA`, version `20261208-fourweek-ch4a-all-30-teacher-approved-v6`, SHA-256 `4e4d8dd4523a10b751b630df96af3c47b68f160f7fc09d08e984e7905a46dc6d` verified Dec 9. **53 Practice family inputs** across 4a.1.1–4a.1.4, **13 LG 4a.1 teacher-approved core Assessment families** (4 Easy / 5 Medium / 4 Hard); **30 approved Chapter 4a Assessment core families total** across both learning goals. Do not alter them.
- **Chapter 4a LG scope:** `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_ASSESSMENT_SCOPE_V1.json`, Drive `1DIJ5Rg3hHlZeSToQK4L1YABhNS-i8npo`, verified SHA-256 `63c595d6e512e05075a1359314ab0c774847535e73e4d220a623bf72d96e8660`. LG 4a.1 exact wording and 4 lessons authoritative.
- **Chapter 3 bank:** `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json`, Drive `1zVs-eBRfBl76FwuOe8O-RrcZcZBiFujW`; the latest mirror copy checked during Review6 transfer preparation was v6 (`3cb0428f...`); preceding Review6 transfer contains v7. Verify local apply before relying on v7.
- **Bank browser:** `Algebra1_FourWeek_Tool/banks/bank_v2.js`, `banks/bank_v2.css`, `banks/practice.html`, `banks/assessment.html`; Chapter 3 Practice has five-level teacher-review UI; Chapter 4a Practice is still lesson/skill-first. Use Chapter 3 implementation as reference without disturbing its behavior. CSS includes approved table formatting; source `banks/algebra1/components/question-content.css`.
- **Prior detailed handoff:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_CH4A1_PRACTICE_REBUILD_NEXT_CHAT_HANDOFF_20261209.md`; its complete substantive content follows below in section 7, with supersession note for install status.
- **Earlier philosophy/handoff:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_LG_FIRST_BANK_REBUILD_NEXT_CHAT_HANDOFF_20261208.md`; Assessment LG first still valid, Practice supporting-skill-first section SUPERSEDED by Dec 9 five-category decision.
- **Three-pass QA standard:** `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md`.
- **Current local transfer contract:** `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt`, `curriculum_transfer/3`, local-only, `/Users/tnezki/GitHub/_curriculum_transfers/downloads` on teacher Mac; filename and SHA-256 validation, safe path roots, no GitHub operations.

## 7. Earlier detailed 4a.1 handoff preserved in full (pedagogy, ideas, implementation, QA)

The following section copies the previous detailed handoff in full for continuity. Any status/installation claim in its body is subordinate to sections 1–6 above. It includes the teacher's exact target ranges, example designs and code implementation checklist.

---

# Algebra 1 Four-Week: Chapter 4a.1 Practice Bank Rebuild - New Chat Handoff

**Date:** December 9, 2026 (America/Detroit)
**Status:** The previous Review6 Curriculum Transfer **contains** the Chapter 3 approval changes; its installation must be verified. Chapter 4a.1 Practice is NOT rebuilt by this or the previous package.
**Canonical handoff location:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_CH4A1_PRACTICE_REBUILD_NEXT_CHAT_HANDOFF_20261209.md`
**Authoritative teacher direction:** Preserve all previously settled decisions; teacher favors quality over volume, wants a limited first release, a clear five-category Practice Bank, good applications, and authentic explorations.

## Exact next job

Rebuild **Chapter 4a.1 Practice Bank**, organized by the single Learning Goal, not by lesson or supporting skill in the student-facing or teacher-bank hierarchy. Begin by inspecting the latest installed source in the connected Google Drive mirror, compare the existing Practice families with teacher-approved Chapter 4a.1 Assessment families for useful skill coverage, and curate, not simply reclassify. Chapter 4a.2 is a later task.

**Learning Goal 4a.1:** `I can recognize, represent, and explain linear relationships using slope and starting value.`
**Source lessons:** `4a.1.1`, `4a.1.2`, `4a.1.3`, `4a.1.4`; remember Four-Week Chapter 4a is LINEAR RELATIONSHIPS, not original CPM Chapter 4 (systems).

## Locked Practice structure and targets

```
LG 4a.1 - I can recognize, represent, and explain linear relationships using slope and starting value.
  Level 1  [internal easy]    ~7-12 distinct useful task families
  Level 2  [internal medium]  ~7-12 distinct useful task families
  Level 3  [internal hard]    ~7-12 distinct useful task families
  Explore                   ~2-3 worthwhile investigations to start
  Extension                 ~2-3 worthwhile enriching challenges to start
```

- **7-12 is a working RANGE, never a quota**. Fewer is fine when duplicates would otherwise be included. Do not invent filler merely to reach the range. New good questions may be added later.
- Initially aim for **one or two genuinely distinct Apply task families in EACH numbered level** where appropriate. Apply is a cross-cutting question TYPE, not a sixth category or extra tier. It must demand meaningful contextual use of linear mathematics, not a superficial story glued to a calculation.
- A family is a meaningfully distinct TASK, potentially with multipart questions such as a/b comparisons of related structures. Multipart questions are fine when coherent; do not attach obligatory unrelated 'follow-up' questions.
- Use strong existing questions whenever possible, but discard or archive weak, repetitive, redundant, misleading, or mathematically wrong ones. No copy of a bad family simply to pad counts. Distinguish changed numbers from a changed mathematical demand.
- Numerical variation target is up to **12 genuinely distinct valid variants**, not an enforced minimum. Avoid equivalent duplicate swaps; preserve meaningful existing variations, IDs, answers, and worked steps. Treat newly designed families as pending teacher review, NOT automatically approved.
- Keep question stems concise and instructions readable; provide fully worked, accurate, classroom-useful solutions, not only a bare answer. Prefer a coherent teaching progression similar to Photomath's clarity without automatically adding a separate reasoning demand.
- The Practice Bank and student Practice Builder should eventually present Learning Goal -> Level 1 / Level 2 / Level 3 / Explore / Extension. Chapter 3 teacher review UI is the implementation reference. Supporting/Direct Skills remain useful behind-the-scenes tags, not navigation levels.

## Teacher-approved exemplars from Chapter 3 (adapt DESIGN PATTERNS; not the actual exponent/absolute-value question)

1. **Extension: design three equivalent power structures** (`ALG1-FW3-PR-LG31-EXT-THREE-FORMS-01`). Students construct THREE genuinely different valid representations of the same expression (product, quotient, power-of-a-power), explain validity; teacher explicitly praised this as a GREAT extension. Transfer the open-ended *design multiple equivalent representations and justify* principle to linear relationships, e.g. design a table, graph, and rule all sharing the SAME rate and starting value; or design distinct linear models satisfying constraints. Distinguish these from mere routine conversions.
2. **Explore: design absolute-value equations** (`ALG1-FW3-PR-LG33-EXPLORE-DESIGN-01`). Teacher said 'good question type'. Students CONSTRUCT their own examples meeting contrasting solution-count conditions, then explain. Adapt construction under linearity constraints: construct a linear and nonlinear table with deceptive output differences, build two lines with a chosen crossing and explain, or find multiple examples matching a specified slope/intercept.
3. **Extension: recover a missing monomial dimension** (`ALG1-FW3-PR-LG31-EXT-MISSING-SIDE-01`) and **missing rectangle side** (`ALG1-FOURWEEK-PRACTICE-3.2.2-CH02`). Students reverse a model from its result. For 4a.1, reverse-engineer a missing starting value, rate, table entry, or graph coordinate from partial constraints; check that demand stays within LG 4a.1 rather than 4a.2 equation-writing goals.
4. **Explore: why a zero exponent equals one** (`ALG1-FW3-ADAPT-PR-3.1-SK03-HARD-N01`), **exponential growth across stages** (`ALG1-FW3-ADAPT-PR-3.1-SK01-MEDIUM-N01`). Students look at PATTERNS and justify what stays invariant. Adapt to equal increases, irregular x-intervals, positive/negative/zero slope, and what makes a relation genuinely linear.
5. **Extension: link perimeter and area formulas** (`ALG1-FOURWEEK-PRACTICE-3.3.2-CH04`), **design with formulas and substitute real measurements** (`ALG1-FW3-PR-LG33-EXT-GARDEN-VALUES-01`). Good tasks connect symbolic models to practical measurements and verify numerical sense. In 4a.1 consider real rate/starting-value comparisons or constraints with realistic units.
6. **Error analysis with real diagnostic value.** Examples include identifying a missing distributed term in LG3.2. For 4a.1 use a targeted sign/rise-run/starting-value misconception only when it is NOT repetitive of a simpler task.

These are examples of **pedagogical FORM**. Do not copy Chapter 3 mathematical content into 4a.1. Explore/Extension can be more open-ended, can admit multiple correct answers, and should have worked/sample solutions plus clear validation/acceptance criteria rather than arbitrary single 'correct' creations.

## Possible content distribution for LG 4a.1 (IDEAS ONLY, not teacher approvals)

- **Level 1:** find constant change from a simple evenly spaced table, identify slope sign, read a starting value at x=0 on a clean graph or table, interpret increasing/decreasing/constant, read coordinates, complete short table; Apply examples such as starting fee plus constant dollars per unit.
- **Level 2:** calculate rate from unequal input steps, from ordered pairs and graphs, distinguish slope from initial value, compare two linear representations, interpret slope and intercept in meaningful units; Apply examples such as two phone plans, distance-time, or savings balance with a starting amount.
- **Level 3:** cross-representation comparisons with fractional/negative slope, distinguish linear vs nonlinear with non-unit x gaps, match constraints and detect subtle graph errors, justify which relationship has greater starting value/rate even when graphs/tables look deceptive; Apply in a genuine context with reasoned comparison or prediction.
- **Explore:** investigate the invariant change per unit even as table spacing changes; construct examples and counterexamples of constant rate; compare tables with same slope but distinct starting values and discover what that means. Prefer exploratory prompts and data with well-defined mathematical conclusions.
- **Extension:** design two or three equivalent representations meeting rate/start restrictions; reverse-engineer constraints such as a missing starting value; construct a pair of relationships with a chosen intersection and explain; use realistic constraints to design and critique competing linear situations. Stay faithful to LG 4a.1 and reserve routine equation writing from a point and slope for LG 4a.2.

## Verified installed input sources at handoff time

Connected Google Drive mirrors teacher's local GitHub workspace; read from this source BEFORE edits. Do not use GitHub as the source for local CPM_Tools, and do not write to GitHub or Drive.

- Chapter 4a Bank: `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_FAMILY_SETS_V1.json`; Drive file ID `1j34BUOJKu3NIQCADNpid0_Toyjo88CGA`; version `20261208-fourweek-ch4a-all-30-teacher-approved-v6`; SHA-256 `4e4d8dd4523a10b751b630df96af3c47b68f160f7fc09d08e984e7905a46dc6d` on December 9. Current LG 4a.1 has **53 lesson-oriented Practice families** and **13 approved core Assessment families** (4 Easy, 5 Medium, 4 Hard), plus archived/test-only assessment content. This is an INPUT POOL to curate, not a quota or proof of quality. All 30 existing 4a Assessment core approvals across both LGs must remain protected.
- Chapter 4a Assessment Scope: `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_ASSESSMENT_SCOPE_V1.json`; Drive ID `1DIJ5Rg3hHlZeSToQK4L1YABhNS-i8npo`. LG 4a.1 wording and lesson list are authoritative.
- Chapter 3 practice reference: `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json`; Drive ID `1zVs-eBRfBl76FwuOe8O-RrcZcZBiFujW`. The previous Review6 transfer carries the following expected version AFTER successful local installation (verify the apply log and live bank): `20261209-ch3-lg33-review6-approvals-locked-v7`. Use approved Chapter 3 Explore/Extension families as task-design exemplars, but NOT as content copies.
- Viewer: `Algebra1_FourWeek_Tool/banks/bank_v2.js`, CSS `banks/bank_v2.css`, `banks/practice.html`, `banks/assessment.html`; Chapter 3 Practice viewer has a five-tier teacher review workflow. Chapter 4a Practice is currently lesson-first/Direct Skill, so it needs to be brought to LG-first with five categories and teacher-review controls. Reuse existing code, do not rebuild unrelated bank views.
- Teacher-approved table/graph standards: large, equal-size generic-rectangle cells; blank cells without underscores; x/y tables with uniform MathJax-aware widths. Graphs printed from new Quick Checks must be legible, prioritize large canvas and side-by-side A/B when they share one question; preserve four-question-per-page duplex format. These are established standards, not a request to modify the Quick Check renderer during this bank task.
- Prior philosophy: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_LG_FIRST_BANK_REBUILD_NEXT_CHAT_HANDOFF_20261208.md`. Follow its settled LG-first Assessment decisions, but for Practice the LATER teacher-approved five-category structure and lean-bank numbers in THIS handoff supersede older supporting-skill-first remarks.
- Three-pass QA standard: `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md`.
- Transfer contract: `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt`, `curriculum_transfer/3`; approved local-only roots include `algebra1_fourweek_tool` and `maps_memories` (verified by successful previous transfer logs). Never commit/push/pull GitHub; the teacher applies a single ZIP via Curriculum Transfer and GitHub Desktop.

## Implementation and QA contract for the new chat

1. Inspect latest Drive-mirrored files and confirm installed SHA/version, including the Practice Bank renderer, student Practice Builder consumers, and current Assessment Bank protections. Do not use stale downloaded source or start by asking the teacher to upload available files.
2. Map all 53 current 4a.1 Practice families by *mathematical demand*, not just titles. Run several passes: semantic duplicates (including variants), grade-level difficulty, unwanted follow-up prompts, source alignment, physical/graph/table design, numerical variation validity, worked-solution mathematics. Keep only the best 7-12 per numbered level if enough good exist; fewer is fine.
3. Use the 13 APPROVED 4a.1 Assessment core families solely as mathematical coverage/representation inspiration. Do NOT change, demote, delete, auto-approve, or reproduce their assessment-only prompts verbatim into Practice. Assessment stays the independent evidence source.
4. Organize Practice teacher-review UI as `LG 4a.1 -> Level 1 / Level 2 / Level 3 / Explore / Extension`; add Approve / Needs Changes, version swaps, teacher comments, JSON import/export, optional family requests and AI request ZIP. Preserve all features in Chapter 3 review and existing Chapter 4a Assessment review. Keep source IDs/history; archive rather than destroy rejected families. No approved Practice statuses for newly authored/revised material without explicit teacher review.
5. Include ~1-2 high-quality Apply families in each numbered level when appropriate, plus ~2-3 distinct Explore and Extension tasks initially. If there are fewer excellent tasks, prefer fewer. Preserve already strong content with full worked solutions and meaningful variations. Avoid misleading visual graphs and ornamental context.
6. Run honest three-pass QA (content, mathematical, visual/integration). Verify every new numerical variation by independent recomputation or substitution; detect exact and conceptual repeats; test MathJax, graph scale, table layout, review decision persistence, Approved/Needs Changes, number swapping, and that Practice-only content cannot enter Quick Checks.
7. Deliver **one** tested `curriculum_transfer/3` GitHub Transfer ZIP with SHA-256 preconditions. No standalone component files. Do not modify saved/printed Quick Checks, scanning, AI grading, rolling evidence, teacher review, reporting, contact, email, or unrelated Chapter 4a.2 or Chapter 5a.
8. Stop for teacher review of LG4a.1. Do not auto-proceed to 4a.2.

## Context carried forward

- The student-facing names are exactly **Level 1**, **Level 2**, **Level 3**, **Explore**, **Extension**. Internal Easy/Medium/Hard are fine. **Apply** is interwoven and labeled as a question type, never a sixth tier.
- The teacher has explicitly rejected many near-duplicate question families, spurious follow-up instructions, and counting a family as distinct merely because its numbers differ. 'Less is more' is a binding quality principle.
- A strong Extension asks students to **design, reverse-engineer, connect, and explain**, often permitting several valid answers and requiring a clear exemplar solution. A strong Explore helps students **notice, test, conjecture, and justify**, not merely do a harder calculation.
- Current Chapter 3 teacher-review decisions are source for their Practice ONLY. The 4a.1 transfer must not change previously approved Chapter 3 content or independent Assessment banks.

---

## 8. Ready-to-copy NEXT CHAT PROMPT (same content as the companion prompt file)

# Next chat prompt — Chapter 4a.1 Practice rebuild (complete handoff)

Read `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md` **completely**, including its master task list, preserved previous detailed handoff, and supersession notes. Do not use the older, incomplete handoff in place of this one.

**EXECUTE our next task: rebuild the Four-Week Chapter 4a.1 Practice Bank**, LG 4a.1 "I can recognize, represent, and explain linear relationships using slope and starting value." Scope is lessons 4a.1.1–4a.1.4 only. Do not start 4a.2, Chapter 5a, grading changes, or unrelated tasks. Chapter 4a is LINEAR RELATIONSHIPS, not the original CPM Chapter 4 systems.

**Inspect the latest installed files through my connected Google Drive mirror first**, including Chapter 4a's Practice/Assessment Bank, scope, bank viewer, CSS/MathJax renderer, review workflow, student Practice Builder consumers, and the current approved assessment content. Verify whether the preceding Chapter 3 Review6 approval transfer was applied; the prior ZIP is not proof of installation. Do not ask for files already on the mirror.

Use our settled **Learning Goal → Level 1 (Easy) / Level 2 (Medium) / Level 3 (Hard) / Explore / Extension** Practice structure, exactly as the teacher sees it and eventually the student sees it. Supporting/Direct Skills may be metadata for targeting, NOT navigation levels. **Less is more**: start with roughly **7–12 DISTINCT, mathematically useful task families per numbered level**, fewer when quality would suffer; **1–2 genuine Apply families per numbered level**, woven into the levels, NOT a separate tier; and initially **2–3 worthwhile Explore and 2–3 Extension tasks**. A good multipart task counts as one family. Keep up to 12 distinct valid parallel versions only when genuinely different; remove fake diversity, duplicated swap prompts, meaningless follow-ups, and conceptually repeated tasks. Preserve good questions and worked solutions. Retire redundant/bad material from selection while retaining archives/history/identifiers.

Use the **13 teacher-approved LG 4a.1 Assessment core families** as inspiration for mathematical demands and representation variety, but DO NOT change or duplicate the approved Assessment Bank. Adapt the *pedagogical pattern* of my favorite Chapter 3 Extension — students design three structurally different equivalent power expressions and justify — to linear relationships. Other strong Explore/Extension patterns are constructing examples under constraints; building counterexamples; reverse-engineering missing information; examining constant-rate invariants; comparing models; realistic rate and starting-value measurements. Use open-ended tasks with explicit acceptance criteria and sample solutions. Keep 4a.1 focused on recognizing, representing, and explaining slope/start; leave routine equation derivation for LG 4a.2.

Mirror the Chapter 3 **teacher-review workflow** (Approve / Needs Changes / comments, number swaps, request new family, review JSON export/import, AI request) in Chapter 4a.1 Practice. Do not auto-approve changed/new families. Make multiple QA passes: conceptual deduplication, independent math/answer/step verification, visual browser and MathJax/table/graph checks, review-control tests, student selection eligibility, and ZIP/manifest validation. Preserve the existing offline Practice Builder's functionality, Quick Check personalization and duplex printing, scanning, AI grading, teacher review, rolling-last-eight evidence policy, reporting, and history. Do not implement Python tier selection or PowerSchool weighting changes in this task.

Read the **full master task list** in the handoff and preserve it for later. PowerSchool LG weighting taper, performance-task contribution (10% discussed, not finalized here), and midterm/final exam role are a **future discussion**, not permission to change grades. Do not drift. Return **exactly one tested `curriculum_transfer/3` GitHub Transfer ZIP**, no standalone component artifacts, no GitHub/Drive writes, commits, pulls, pushes, or syncs. Stop for my 4a.1 Practice teacher review.
