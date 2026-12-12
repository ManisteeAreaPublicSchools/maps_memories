# Chapter-Wide Curriculum Component Quality - Three Passes (Canonical)

**Recorded:** 2026-12-06  
**Owner:** `maps_memories/standards/question_banks/`  
**Status:** Current reusable standard for auditing and repairing an entire declared chapter/unit of instructional and assessment components. Existing file path remains stable for consumers.  
**Does not replace:** `memories/_question_structure/recipes/ALG1_CHAPTER_BANK_BUILD_RECIPE.md` (five-pass **new-bank construction**), approved goals/skills, course-specific constraints, source materials, or teacher approval.

## When to use and what the shorthand means

In a declared chapter- or unit-wide REVIEW/REPAIR workflow, "make pass 1", "pass 2", and "pass 3" mean the three **quality passes** below. A pass covers **all relevant instructional and assessment components** in that declared chapter, not merely the Practice and Assessment lists or the newest families. Complete only the requested pass, verify it, deliver one Curriculum Transfer - Local Only ZIP, and stop for teacher review. A new bank built from scratch still uses the established separate five-pass bank-building recipe unless the teacher explicitly changes it.

The teacher's explicit current request wins. First resolve current live source files and their checksums, exact learning goals, supporting skills, and bank/component contracts from the connected mirror; do not use prior transfers as if installed. The scope is the teacher-specified chapter/unit/course, not every unrelated chapter/course. Audit every existing in-scope component, not merely those edited recently. **Do not perform Pass 1, 2 or 3 automatically when the teacher requests an update to this standard**; the standard update and each execution pass are separate deliverables.

## Chapter-wide scope and component ownership

For the Algebra 1 four-week Chapter 3 pilot, **all nine lessons (3.1.1-3.3.3)** and the following sources are in-scope for each pass, **using the pass's focus and component-appropriate criteria**. For other chapters/courses, map the analogous actual sources without inventing missing components. A missing source is recorded as a coverage gap or blocker; it is not silently represented as reviewed.

| Component to inspect | Its instructional job / pass-specific review emphasis |
|---|---|
| **Warm-Ups, fluency, retrieval, spirals** | Accurate prior-skill retrieval with course-approved pacing and no future untaught skill; Q3/Q4 must be distinct where applicable; optional Q5/Q6 extensions link to their actual parent skill. Do not scan all 102 historical lessons as if they belong to Chapter 3. |
| **Launch / Explore** | Authentic pre-example investigation; distinct options, sensible student choices and evidence, valid discoveries, honest visuals/models, feasible phase timing, hidden teacher facilitation in student output. Not a two-minute assessment drill. |
| **Notes / instructional explanations** | Exact I Can/goal and supporting skills, correct definitions and representations, precise but teachable explanations, instructional progression, useful examples and highlighting/reading load. Verify actual Notes source files in the installed copy; do not infer completeness from the bank menu alone. |
| **Examples / You Try It (EX/YTI)** | A fully worked and readable example; a structurally matched but independent YTI with correct teacher key; real model (tiles/rectangle/diagram) when promised; one selected pair independently covers essential lesson I Can. |
| **Practice / Direct Skills / harder families** | Purposeful lesson-level learning, coherent multipart fluency where appropriate, exact response jobs, genuine family variety and sensible optional challenge families. Difficulty is a property of the **family/task**, not automatically of numbered versions 1-12. Practice never becomes Portfolio evidence merely by appearing in a bank. |
| **Assessment core / Quick Check / Checkpoint / Test candidates** | Section-level LG evidence, independent response demand, appropriate short-task timing, defensible scoring unit, equivalent forms and teacher-approval gate. Assembling a format does not make a draft assessable. |
| **Test-only Multiple Choice and optional Extensions** | Valid unique MC options and keyed misconception distractors; extensions provide real transfer, application or reasoning rather than arbitrary larger arithmetic. Preserve category/routing restrictions. |
| **Smarty Pants / enrichment** | Separate optional substantive challenge aligned to lesson I Can, diverse reasoning moves, no disguised long drill or claim of DOK 4 for a short task, independent student task and valid teacher solution. |
| **Authentic CPM Review & Preview** | Verify the original problem's identity, wording, mathematics and display against canonical `CH03.json`/source where available. Preserve publisher-original content/source provenance; only source-faithful display repair with traceability, never an invented replacement or automatic spiral. |
| **Cross-component assembled student experience** | Compare the Launch -> Notes -> EX/YTI -> Practice -> Assessment arc for accidental repeated examples/prompts, misleading scaffolding and answer leakage. Check the actual renderer/selection/print behavior appropriate to each component. |

A component has its own fit-for-purpose standards. **Do not apply one generic two-minute item, twelve-variant, four-choice, worked-example, or print-page quota to Launch, EX/YTI, Notes, Smarty Pants, Warm-Ups and original CPM material.** Check all three pass dimensions with basic smoke tests after repairs, but the requested pass owns the deep review for that round.

For each lesson, keep a **component coverage matrix** of available/inspected/changed/blocked sources. Compare across banks for duplicated mathematical tasks, inconsistent notation and the same solved example reappearing as an ostensibly independent student task. A source declared reviewed requires actual file inspection; historical QA logs count as leads, not current certification.

## Pass 1 - Editorial / classroom / curriculum quality

**Question:** Would this be worth giving to students, and could they answer it as written without extra teacher clarification?

- **Exact goal:** Correct chapter, lesson (Practice) or section-level LG (Assessment), approved supporting skill and response evidence; no off-topic advanced material used to fill quotas.
- **Complete directions:** Specific action, expression, named unknown in literal equations, clear requested solution form, appropriate assumptions, domains and required units. No dangling "requested variable", missing question, incompatible figure, or unfocused "explain" appended for show.
- **Student-facing clarity:** Concise and age-appropriate wording, no excessive reading burden, unnatural language, misleading cues, awkward parts, ambiguous names/references or contradictory givens.
- **Evidence value:** Question is a meaningful task; bundle extremely short micro-calculations into a complete multipart task, but let a substantial whole product or application stand alone. Target about two minutes for a short CORE assessment item where appropriate; classroom timing remains unverified until tested.
- **Teaching progression:** Coverage spans relevant supporting skills and representations. Difficulty differences come from mathematical structure, decisions and transfer - not just larger numbers. Twelve number-swap variants are NOT a twelve-family limit; versions within a family remain comparable rather than becoming hidden levels.
- **Anti-repetition:** Identify excessive quantities of near-identical procedures even when their numbers or wording differ. Plan a reasonable mixture of symbolic, visual, table, context, inverse, error-analysis and reasoning tasks where relevant; a single architecture should generally not dominate more than about 30% of a deliberately varied set.
- **Context realism:** Plausible numbers, consistent units, correct comparison directions, physically possible geometry, complete diagrams, meaningful domain assumptions, no invented factual claims, and no decorative stories that add words without mathematical value.
- **Assessment Apply tier restriction (Algebra 1 Four-Week):** Author genuine Apply tasks in Medium, Hard, or optional Extensions only, not Easy. Require useful contextual or representational evidence rather than surface stories. Preserve existing teacher-reviewed/historical forms unless the teacher requests a change; flag active mismatches for review.
- **Resource comparison:** Consult relevant verified entries in `math_curriculum_craft_guide.md` and actual relevant examples from the large Resources archive where accessible. Use strong structural ideas; DO NOT copy publisher questions or presume that `status/named` files have been read. Prefer teachers' own validated examples and retain provenance.
- **Differentiation:** Supported tasks preserve reasoning and change entry/scaffold, not merely remove challenge. Preserve exact source question and original CPM Review & Preview identity; do not fabricate publisher R&P or use it as automatic Practice spirals.

**Across instructional components:** Check the planned progression from Launch discovery to Notes definitions to EX/YTI modeling to Practice independence to Assessment evidence; remove accidental answer exposure or repeated identical work. In Warm-Ups, distinguish intentional spaced retrieval from template repetition and reject untaught future skills. For Launch, ask whether each phase adds a real investigative action; for Notes, whether definitions/representations actually teach; for EX/YTI, whether students must do independent work after the complete example; for Smarty Pants, whether the challenge requires a different thinking move. Check repeated prompts both **within** and **between** components, not only within the Practice bank. Compare against verified archived resources as structural references, not replacement authority.

**Pass 1 exit:** No known unusable/ambiguous items in the reviewed scope; specific coverage and repetition problems documented and repaired. Any unresolved blocker stays teacher-pending or excluded.

## Pass 2 - Independent math / solutions / variation audit

**Question:** Is EVERY displayed variant mathematically sound, genuinely distinct, and accurately solved?

- **Independent check:** Recompute from the DISPLAYED prompt, not the stored answer, preferably with independent symbolic/numeric calculation (SymPy or an independently authored method) and direct substitution; do not assume historical QA certifies current content. Check every variant and every multipart subpart within achievable automation, plus careful review of nonautomatable tasks.
- **Full solution:** Record a correct concise answer separately from a genuinely worked solution: show actual distribution, equivalent steps, substitution/check, or relevant model. Reject placeholder solutions such as "apply the rule" when a worked example is required. Use approved subject-specific form (e.g. equation aligned steps, polynomial in standard form, simplest exact fraction, all valid solutions, units). Make the method match the visible givens and grade level.
- **Math pitfalls:** Errors in signs, coefficients, exponent rules, distributing through each term, simplifying like terms, rounding, arbitrary symbol changes, no-solution/all-solution cases, extraneous roots, forbidden denominator zeros, unexpected repeated roots or unwanted zero terms, and invalid geometry/data combinations.
- **Parameter bounds:** Verify EVERY generated parameter and intended solution against the explicit target-family/course constraints; avoid accidental degeneracy from zero/missing variables. For Algebra 1 Four-Week families, the **newer 2026-12-12 teacher correction supersedes old numeric authoring defaults**: freely chosen nonzero input coefficients may range from **-10 through 10 excluding zero**, and should actually sample broadly rather than cluster at 2 and 3. Constants may exceed 30 when appropriate to the question's grade level and structure; do not force a common hard cap. Intentionally zero coefficients remain valid only where a zero case is itself the intended mathematical evidence. In legacy multistep *equation-solving* families, target integer solutions -12..12 excluding zero only where that older family contract still explicitly requires it; this is NOT a universal bound for multiplication or literal-formula questions. Historical printed source maps and existing question/answer/solution identities are immutable.
- **Parallelism:** Distinct variants preserve the same evidence job, structure, response demand, similar difficulty and subpart count. Do not use version numbers 1..12 as difficulty levels. Do not pad a family with repeated or weak number swaps just to reach twelve; approved templates may differ elsewhere by course.
- **Repeats:** Audit exact prompt duplicates, mathematically equivalent swapped-order expressions, within-variant duplicate a/b/c subparts, across-family/lesson overlap, answer-pattern artifacts, and equivalent situations that differ only superficially.
- **Multiple choice:** Four distinct choices, exactly one intended correct key, strong misconception-based distractors, letter matches actual displayed choice, key position varies without bias, no answer leakage in text/alt/title/metadata.
- **Context/visual math:** Figures, areas, grids, proportions, tables, graphs, domain/units and model direction agree with answers; verify all tabular/graph numeric relationships, not just expressions.

**Across instructional components:** Independently check each available Warm-Up/spiral instance, Launch sample and teacher conclusion, Notes worked statement, EX/YTI example **and** YTI, Practice/Assessment version and subpart, MC/Extension, and Smarty Pants example, including figures, tiles, rectangles, tables and graphs. A Launch or open-ended enrichment challenge may require checking the teacher's expected reasoning and sample cases rather than pretending there is a unique numeric key. Confirm that EX/YTI student work does not expose its own worked result. Check explicit number bounds only on problem types for which those bounds apply. Exact CPM originals remain source-faithful and any suspected source issue is logged instead of silently altered.

**Pass 2 exit:** All automatable math/variant checks pass; any remaining manually reviewed or blocked records named honestly. New/reworked drafts retain approval gates.

## Pass 3 - Algebra notation / MathJax / visual / runtime integration

**Question:** Does the student actually see a readable, complete, correctly formatted and functional problem, answer, and solution?

- **Algebra typography:** Suppress unintended `1x`, `-1x`, `x^1`, `0x`, `+ -`, doubled minus, stray `*`, improper spacing, polynomial terms out of standard order, missing brackets, or parentheses stripped when distribution is the actual task. Keep intentionally instructional zero/one coefficients or zero/one powers when the task itself requires them.
- **MathJax:** Balanced `\(` `\)`, correct TeX syntax and escaping, no `mjx-merror`, valid negative signs and superscripts, proper `\frac` stacked fractions (including variable fractions). Use existing *offline* MathJax and approved CSS/renderer, not a new CDN or alternate visual shell.
- **Solutions visually:** All answers and worked solution steps render after Answer/solution expansion. Use legible alignment, standard form, adequate space, correct a/b/c labeling, proper units, and no awkward run-on answer strings. Preserve original CPM multipart label placement and content.
- **Visuals:** Any original or teacher-created area models, generic rectangles, coordinate graphs, diagrams or tables have correct labels, dimensions, cells, scales and realistic aspect; image assets present and valid. Do not silently replace graphs with misleading mock-ups.
- **Student display:** Test cards in practice and assessment at desktop and narrower widths. Check wrapping, font size, math overflow, clipping, expansion panels, page breaks, printing, answer writing space and duplex layout where relevant.
- **Controls/runtime:** Chapter/lesson/LG navigation, supporting skills, counts, question variant selectors, answer matching upon version swap, correct MC/extension partitions, local/offline fallback; no JavaScript exceptions or missing data. Verify student-facing and teacher-answer displays, not JSON alone.
- **Integrity:** Stable family and variant IDs, source provenance, original publisher problem text, teacher review history/status, eligibility flags, no answer leaks, no unapproved auto-grading, no practice-as-Portfolio evidence.

**Across instructional components:** Verify each distinct component's actual view (Warm-Up, Launch, Notes, EX/YTI, Practice, Assessment, MC/Extension, Smarty Pants and CPM original) with the shared approved CSS/offline MathJax as applicable. Inspect lesson/section selectors, supporting skills, collapsible teacher explanations, example/YTI matching, number swaps, student/teacher print separation, and width/page behavior. Where a component lacks an accessible live preview, report **NOT VISUALLY VERIFIED** rather than reusing a neighboring bank's visual test.

**Pass 3 exit:** Syntax and automated HTML/TeX checks plus actual rendered browser/print review where supported; explicitly say if a Mac/local browser, print, or MathJax visual verification could not be performed. No unverified claim of visual success.

## Shared acceptance and reporting rules (every pass)

1. Re-run the universal smoke checks from ALL THREE passes after every edit; a wording change cannot invalidate an answer, and a MathJax cleanup cannot change the intended mathematics.
2. Audit **every available in-scope chapter component**, not only bank families and not only new records. Use a deterministic QA ledger with a lesson x component coverage matrix; record family/variant/pair/option or source ID as appropriate, actual inspection method, reasons for repairs and protected source provenance.
3. Distinguish exact duplicates, mathematical equivalence, and same-skill family concentration; each needs its own detection/review. Structural pass alone is never mathematical certification.
4. Status categories are **PASS**, **REPAIRED**, **BLOCKED**, **NOT INSPECTED / SOURCE UNAVAILABLE**, and **NOT VISUALLY VERIFIED** as appropriate. Claim full math certification only for what was independently checked, and browser/print certification only for sessions actually run.
5. Stop and disclose blocking issues instead of promoting unapproved content. No previous teacher approvals, original CPM source, source question IDs, Portfolio history or grades are changed by a quality pass.
6. Deliver only one authoritative verified Curriculum Transfer schema-3 ZIP for changes, through the approved root/path and existing-file hashes; never write, commit, push, pull or sync GitHub. Provide the ZIP at both the beginning and end of the response.
7. One **chapter-wide** quality pass per teacher request. A **standards update is not Pass 1**. After each actual pass, stop for teacher review before the next pass. Do not treat the next bank (e.g. four-week Chapter 4a) as started until the teacher requests it.

## Source hierarchy and companions

- `memories/Curriculum_Philosophy.txt` - universal beliefs, authority and quality loop; points to this procedural standard.
- `memories/_question_structure/recipes/ALG1_CHAPTER_BANK_BUILD_RECIPE.md` - existing FIVE-PASS BANK CREATION workflow, not overwritten by this quality workflow.
- `math_curriculum_craft_guide.md` (connected Drive: `All Clasess Resources/Resources/`) - curated Resources index and instructional craft reference; the copyright/anti-copy rule always applies.
- `ALGEBRA1_BANK_CONSUMER_CONTRACT_20261122.md` and current live pilot `banks/data` - exact bank navigation, math display, eligibility and source handling.
- Course Assessment Plans - source of exact section LGs and supporting skills; no generic rubric may change them.

### December 12 archive-first review preflight (current)
Before placing new anchor families beside existing Assessment core, inspect all current in-goal families, retire/diagnostic-archive redundant older forms with original IDs/content preserved, and honor explicit keep/approve decisions. Never equate archive with deleting printed evidence. Apply current coefficient and constant variation policy from `ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md`, audit broad numerical coverage, and hide technical review/transfer commentary in metadata rather than repeating it in each question card.

**Portable Review handoff:** Chapter 3 Assessment review exports are teacher-owned AI requests when supplied for implementation. See `maps_memories/standards/algebra1_fourweek/ALGEBRA1_ASSESSMENT_REVIEW_AI_REQUEST_CONTRACT.md`. Preserve all review comments/IDs, current installed bank checks, teacher final approval, archive-first handling, and source history. A JSON export is not a direct installation.

## December 12 numeric-clarity amendment — distinguish the role of each number (CURRENT)

**Teacher classroom reason:** Avoid needlessly using the same numeric value in different roles within a single equation. For example, `4(x-6)+4=4` uses three different 4s (distribution multiplier, outside addition and right-hand result), so asking a student "How do we get rid of 4?" creates avoidable ambiguity. Replace the second or third value when authoring new variants whenever this does not change the targeted skill. The mathematical job is solving the equation; incidental numerical ambiguity is not productive difficulty.

- Apply to **newly authored and newly varied Algebra 1 equations** at Easy, Medium and Hard, particularly LG 3.3. Do not silently rewrite already printed, graded or approved historical questions. Preserve original source/variant IDs and math evidence.
- Use freely chosen nonzero coefficients from `-10..10` (excluding `0`), sampling the breadth of that range, and use appropriately larger constants when helpful. A **single equation** should usually use distinguishable numbers for the multiplier, additive constant and other-side constant. Do not put repeated numbers on the screen simply because the pseudorandom generator chose them.
- **Not a ban on repetition:** identical coefficients across both sides may be essential when the target is an identity, a contradiction, equivalent equations, a deliberate comparison, or a fixed geometry formula such as `P=2l+2w`. Preserve purposefully repeated mathematics. Signed opposites that are part of an equivalence are also legitimate.
- QA each of the **12** versions for visible numeric-token collisions in different roles and for correct mathematical structure, answers and worked steps. Reroll avoidable collisions without flattening away parentheses or distribution. Reject variants where automatic symbolic formatting turns `a(bx+c)` into a pre-expanded expression before students can demonstrate distribution.
- Review ambiguous reused numbers in the **student-facing** equation, not in the worked solution where values will naturally recur. Keep calculations fair and appropriate to ninth-grade Algebra 1.
