# Learning-Goal-First Assessment and Practice Bank Build Standard

**Approved decision:** 2026-12-08; teacher confirmed the seven Algebra 1 progressions and directed that this be the **starting method for all future bank builds**.  
**Canonical home:** `maps_memories/standards/question_banks/LEARNING_GOAL_DIFFICULTY_BANK_BUILD_STANDARD_20261208.md`  
**Scope:** Assessment and Practice question-bank design across courses, translated to each course's exact approved learning goals. Algebra 1 Four-Week Chapter 3, 4a and 5a are the first explicit reference implementation.  
**Priority:** Newest explicit teacher decision on assessment-bank **organization**; preserve the separate established question-bank quality, authoring, source, renderer, approvals, and grading contracts. Does not itself authorize a code/data rebuild.

## Non-negotiable method: start with the actual Learning Goal

1. Read the approved learning-goal statement first. Ask what a student should be able to **do independently** to demonstrate it. Do not begin by giving each supporting skill its own assessment allocation or its own adaptive level.
2. **Assessment Bank = Learning Goal -> Easy / Medium / Hard -> question families -> parallel variants.** Difficulty is a property of the question family, not a variant number and not a surrogate for the number of supporting skills. The core assessment is organized by **learning goal and difficulty**, not first by supporting skill.
3. **Easy:** a clear, accessible expression/representation involving the goal, generally one main mathematical move. **Medium:** expected course-level proficiency, with an additional operation, representation, or meaningful connection. **Hard:** more substantial structure, multi-step reasoning, combined variables/properties, independent decisions, or meaningful transfer. These are pedagogical descriptions, not universal hardcoded problem types. Bigger numbers alone do not make a harder question.
4. **Apply is a question-type tag**, NOT an automatic fourth difficulty tier. Applied, contextual, model, area, scientific, interpretive, graphical, and transfer situations may be Medium or Hard (and occasionally Easy if the mathematical demand is easy). A story does not automatically increase difficulty.
5. Target **about three genuinely distinct question families at each difficulty level per learning goal to start**, **not** a mandatory count or one-per-Demonstration-at-every-level grid. Include more strong existing/new families when available; expand later. **Reuse good questions**, their verified answers, worked solutions, identities, and variants. Do not replace good material or fabricate weak families to meet a quota. Favor varied mathematical jobs, representations and demands over three wordings of the same task. Make a separate coverage matrix: **all approved Demonstrations of Mastery** and essential task structures need credible assessment evidence across the bank and its planned use, even though individual families or Quick Check items need not each test every demonstration.
6. Aim for **12 parallel numeric/structural variations per family where the local bank contract expects them**; preserve the same difficulty, structure, number of tasks, and evidence demand within a family. Never disguise changing difficulty as variants 1–12; do not pad with duplicate or invalid variants.
   **December 12 authoring clarification:** When using MathGPT for new idea generation, **one distinct worthwhile student-facing anchor question IS one proposed question family**. If the question is multipart, preserve its parts as one family. Do not ask AI to write independent questions, then group or merge them into artificial composite families. ChatGPT generates and independently verifies the 12 parallel number variations from each individual anchor, with the anchor as Version 01 where sound. Family quotas remain flexible, and earlier teacher-approved families are preserved.
7. **Practice / Direct Skills are guided by the learning goal's approved supporting skills**, and are where the skill-by-skill diagnosis, focused reteaching, scaffolding, and targeted practice chiefly live. Assessment family tags may still record relevant supporting skills to make feedback and practice recommendations precise, but these tags do not control the assessment's organizational hierarchy or imply equal skill weighting.
8. Build the **Assessment Bank first** to define what demonstrates the learning goal at each level; produce separate Practice questions guided by supporting skills and informed by assessment demand. Do not just republish secure assessment prompts as practice; keep practice from becoming Portfolio grading evidence.
9. Distinguish **anchor source**, **candidate family**, and **variant**. Under the teacher-approved authoring workflow, **one worthwhile complete anchor question IS one proposed family**; the original is its Version 01, and the other 11 number variations preserve that exact task structure. It remains unapproved until teacher review. Preserve existing consumer categories such as test-only MC and Extensions and their eligibility rules.
10. This is an **authoring and assessment-selection policy** for future/revised banks, not an instruction to rewrite already printed Quick Checks, alter teacher approvals, or reorganize unrelated instructional components (Warm-Ups, Notes, Launch, R&P, etc.).

## Teacher-locked authoring method — original question = family (December 12, 2026)

The bank's **storage and selection hierarchy remains Learning Goal -> Easy / Medium / Hard -> families -> parallel variations**. The teacher has explicitly chosen a simple new **authoring** order: (1) generate original worthwhile student questions; (2) each individual distinct question is one family without a regrouping stage; (3) ChatGPT creates 12 numerical variants from that exact question with verified answers and consistent mathematical evidence; (4) teacher reviews the family candidates using the installed review screen. Preserve multipart structure intact. Do not combine MathGPT anchors into artificial composite families. Family counts are not quotas, and the candidate bank must still cover essential learning-goal demonstrations and appropriate progression.

MathGPT is an optional fast author of student questions, not the bank assembler, verifier, or approver. If current approved questions cover the target well, reuse them instead. Claude comparison is not required for recurring builds. **All new and modified questions remain pending teacher approval, with no change to Quick Check selection, grading, or historical evidence.** This process is the teacher's current working choice pending refinements after LG 3.1 review; it does not retroactively rewrite other courses or require rebuilding approved legacy material.

See `maps_memories/standards/algebra1_fourweek/ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md` and the current MathGPT one-question-one-family prompt template for the complete review/QA rules.

## Paper Quick Check selection — agreed intent, not an implementation claim

- Keep the paper/duplex scan -> AI return -> teacher review -> Python mastery and reporting workflow. **No online, in-session adaptive test.**
- Python selects a **Learning Goal**, then the student's current Easy/Medium/Hard level **for that goal**, then a less-recently-used eligible question family and a parallel variant at that level. Existing goal scheduling and nonrepetition mechanisms are preserved unless separately revised.
- **Green -> move up one difficulty level; Yellow -> remain; Red -> move down one level**, bounded by Easy and Hard. Use previously approved, reached evidence; do not use unreviewed AI guesses or unreached responses. Multiple responses on a single printed assessment need a deliberate aggregation rule before the next assessment; do not silently take several level steps.
- Do **not** maintain independent difficulty ladders or equal numeric weights for every supporting skill. Skill metadata helps generate targeted Practice and understandable feedback, even when the overall next assessment level is tracked per learning goal.
- Existing rolling **last-eight eligible attempts** is the teacher's presently discussed grading window for this live workflow; preserve whatever *verified current grading configuration and established scoring rules* actually govern the tool. Do not change grade weights, recent-evidence window, or teacher-review gates as part of a bank change. If older durable documents describe a 15-item pilot window, resolve that difference from the latest teacher instruction and live code before any grading migration. The Easy/Medium/Hard labels do not themselves dictate different percentage scores.
- As recent attempts roll forward, older evidence naturally exits the display/calculation window according to the separately approved grading logic. **A badly authored question is not automatically expunged from grade history.** Teacher identifies and retires/repairs a bad family for future generation; retroactive correction or exclusion of prior evidence requires a separate teacher-reviewed policy and audit trail. Preserve historical snapshots and original question identities.
- Variety is a **quality safeguard**: avoid repeatedly selecting equivalent tasks or merely swapping numbers. Use diversity of mathematical jobs, representations and Apply-tagged problems when appropriate; do not allow a larger bank bucket to become an unintended weight.
- New/modified families remain **teacher-review drafts** until approved under the course's bank/assessment eligibility contract. No code change here activates adaptive selection or approval automatically.

## Seven approved Algebra 1 Four-Week progressions

These are the initial **assessment-design blueprints**, not exclusive problem lists and not a request to rewrite the installed banks without a separate task. The example level boundaries are teacher-approved starting decisions; teacher may refine families during review. Existing sources and strong established questions should be retained.

### LG 3.1 — Exponent properties

**I can rewrite and simplify exponential expressions using exponent properties.**

- **Easy (teacher-calibrated 2026-12-12):** Exponent properties without non-unit numerical coefficients: `x^2*x^5`, `(x^3)^5`, `x^8/x^3`, `x^0`, `x^-3`, `(xy)^3`. Short two-step structures can still be Easy if arithmetic remains unobtrusive. Numerical bases used as powers (e.g. `2^-3`) are acceptable; the restriction concerns numerical coefficients attached to algebraic factors, not numerical bases. This is **LG 3.1-specific**, not a universal Algebra 1 level rule.
- **Medium:** Coefficients with exponent rules: `(2x^3)(4x^5)`, `(6x^5)/(3x^2)`, `(3x^2)^3`.
- **Hard:** Multiple variables or multiple properties: `(3xy^3)(5x^2y^6)`, `(6x^4y^-2)/(3xy^3)`.
- **Apply:** Area/volume with monomial dimensions, or other legitimate geometry uses of exponent properties, tagged Medium/Hard by actual demand.

### LG 3.2 — Polynomial multiplication

**I can multiply and simplify algebraic expressions using the distributive property and explain my reasoning.**

- **Easy:** Monomial times binomial: `3x(x+4)`, `-2(x-5)`; simple area model.
- **Medium:** Binomial times binomial, combining like terms and generic rectangles: `(x+3)(x+5)`.
- **Hard:** Trinomial times binomial or trinomial times trinomial with signs; compare/justify equivalent multiplication methods.
- **Apply:** Polynomial areas, missing dimensions, and comparing area models; appropriately tagged Medium/Hard.

### LG 3.3 — Solving and rearranging equations

**I can solve and rearrange equations using equivalent steps and explain why my methods work.**

- **Easy:** One- or two-step inverse operations: `3x=18`, `2x+5=17`.
- **Medium:** Distribution, absolute value such as `|2x+3|=11`, rearranging simple formulas.
- **Hard:** More involved equations; variable isolation with fractions or several operations; verification/explanation of equivalence.
- **Apply:** Rearrange authentic geometric or scientific formulas to find a named unknown.

### LG 4a.1 — Recognizing linear relationships

**I can recognize, represent, and explain linear relationships using slope and starting value.**

- **Easy:** Constant change in tables, read coordinates from graphs, recognize slope direction.
- **Medium:** Find slope using graphs/tables/ordered pairs; identify and explain starting value.
- **Hard:** Compare differing representations including negative/fractional slope; explain linear versus nonlinear.
- **Apply:** Interpret realistic rates and initial values in costs, savings, distance and other situations.

### LG 4a.2 — Writing linear equations

**I can determine and write equations of linear relationships using slope, points, tables, and simple situations.**

- **Easy:** Write `y=mx+b` from a supplied slope and starting value.
- **Medium:** Determine linear equation from a table, graph, or one point with known slope.
- **Hard:** Write equation from two points, including signed/fractional slopes; verify equivalent equations.
- **Apply:** Write/use equations for meaningful constant-rate and starting-value situations.

### LG 5a.1 — Understanding functions

**I can identify and interpret functions using rules, graphs, tables, domain, and range.**

- **Easy:** Inputs/outputs, ordered-pair or mapping representations that are or are not functions.
- **Medium:** Vertical line test; determine domain/range from tables, graphs, ordered pairs.
- **Hard:** Interpret nonlinear graphs, domain/range with endpoints or holes; compare representations.
- **Apply:** Meaningful domains/ranges for contextual constraints, including nonnegative quantities where appropriate.

### LG 5a.2 — Function notation

**I can use function notation to evaluate functions and find inputs that produce a given output using equations, tables, and graphs.**

- **Easy:** Evaluate simple function rules by substitution; read table values, e.g. `f(x)=2x+3`, find `f(4)`.
- **Medium:** Evaluate linear/nonlinear rules, find input values in tables/graphs, solve **simple linear** `f(x)=b` algebraically.
- **Hard:** More involved rules; multiple possible input values on nonlinear **graphs/tables**; more demanding **linear** function equations algebraically.
- **Apply:** Interpret function outputs/inputs in context.
- **Important scope guard:** Algebraically solve `f(x)=b` **only when the function is linear** for this goal. Nonlinear inverse questions are read from tables/graphs, including multiple answers; do not introduce algebraic quadratic solving.

## Required workflow at the beginning of every new bank build

1. Verify the latest teacher-approved LG wording, course scope, current installed banks, supporting skills and existing approvals. Source from the live Google Drive mirror; never use an old transfer as a stand-in for the installed copy.
2. **First establish the LG's Easy, Medium, Hard and Apply progression**, using already-approved blueprints where applicable. Inventory strong existing examples/families and teacher feedback; no unnecessary reapproval of a settled progression.
3. **For new ideas, draft varied independent anchor questions by level before creating 12 variations**. Inspect question quality, demonstration coverage, difficulty and fair evidence. **Treat each distinct worthwhile anchor as one family, with no grouping stage.** Preserve good existing families and add only real gaps; the approximately three-families-per-level guide is not a quota. Present individual question anchors and material exceptions as a batch for teacher review.
4. Once strong family designs are chosen, generate rule-bounded, independently verified parallel variants and answers/solutions as appropriate for the stage. Build Assessment families first, then create related Practice families **from supporting skills** using separate problems and full solutions. Retain any app-specific lesson-level Practice routing and learning-goal linkage.
5. Perform the established three-pass chapter-wide quality reviews (editorial, independent math, MathJax/rendering) and relevant source/print/runtime checks. Do not claim all variants reviewed when only samples were checked. Keep drafts teacher-pending.
6. Before changing Python's paper selection, scoring or evidence pipeline, discuss any new selection/grade rule with the teacher; preserve existing grade history, teacher review and no-duplicate workflows. Package repository changes as **one schema-3 GitHub/Curriculum Transfer ZIP**, local-only, never direct Github writes.

## Relationships to other standards

- `memories/_question_structure/recipes/ALG1_CHAPTER_BANK_BUILD_RECIPE.md`: historical five-pass **build procedure** remains authoritative for compatible steps, but its earlier chapter-specific/per-skill level design must not override the present **LG-first assessment organization**. Original CPM source and category handling remain protected.
- `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md`: independent chapter-wide QA and repair, unchanged by this decision.
- Current bank consumer contracts, assessment plans, the four-week Quick Check Python code, and the teacher's latest approved grading rules: inspect and preserve rather than guessing their state.
