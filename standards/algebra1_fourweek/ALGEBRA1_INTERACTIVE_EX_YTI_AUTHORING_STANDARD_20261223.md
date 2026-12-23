# Algebra 1 Interactive EX / You Try It Authoring Standard

**Recorded:** 2026-12-23 (America/Detroit)  
**Status:** TEACHER-APPROVED DIRECTION, extracted from repeated classroom-facing review/repair of the January 2027 six-LG interactive review. This document is a reusable, subordinate instructional and QA standard, NOT a new Assessment Plan, grading rule, or approval of newly authored bank questions.  
**Initial implementation:** `algebra/semester_exam_review_2027/` at `https://tnezki.github.io/algebra/semester_exam_review_2027/index.html`.  
**Future intent:** use the proven interaction and authoring discipline for permanent, exam-independent Chapter/LG review pages, and later for approved EX/YTI bank methods in lesson builders. Do not assume that the first pilot's exact number of examples is a universal quota.

## 1. Authority, learning purpose and provenance

1. Start with the current Curriculum Philosophy v3.19 and applicable amendments, actual Algebra 1 Assessment Plan and exact LG/Demonstrations of Mastery, current Question Structure authority, approved question/representation banks, and approved V7 CSS. Current explicit teacher decisions govern this artifact.
2. The purpose of an EX is to model a coherent mathematical method. The YTI is a truly independent parallel opportunity to perform the same reasoning job. Preserve accurate family ID, variant ID, source, level, approval and answer/solution/graph provenance.
3. Use approved active **Practice** families for student study/review; the exam's separately approved **Assessment** families are NOT interchangeable. Do not expose scored exam variants in an online public review. A new mathematical job or unvalidated number/context change is a candidate requiring teacher review, not an approved bank variation.
4. The lesson builder and review pages are deterministic displays of approved content wherever feasible. AI is appropriate for authoring novel methods/questions and semantic QA, not a hidden routine bank substitute.
5. Practice and interactive review are not scored Portfolio evidence; no student identities, grades or scans may be written to GitHub Pages or a transfer package.

## 2. Student question is an assessment-like stem, NOT a scripted tutorial

- Show a concise, complete question with the information students actually need and a clear requested output, as if on an assessment. Do not embed a sequence of instructions such as 'Step 1 ... Step 2 ...' or leak an answer in the question.
- Example of an appropriate prompt: **'Write the equation of the line passing through (3, -6) and (1, -4).'**
- If the requested result is only a slope, do not add equation writing or an unrelated graph. If the requested result is a graph, do not treat merely identifying slope or rewriting an equation as completion.
- A coherent bank multi-part task may remain multi-part when its parts share a genuine stimulus, reasoning bridge or meaningful comparison; do not compress unrelated jobs.
- Graph-reading questions must **actually present the given line from the beginning**, labeled appropriately. Graph-construction questions begin with a **blank coordinate plane** and build after reveals. Two-points-only equation-writing questions do not require a decorative graph.
- The question wording, worked solution, final answer, YTI and graphics must agree exactly. No instructional operation may introduce a second, unstated student task.
- No decorative/source captions directly below student-facing graphs, tables or diagrams; the question should introduce the representation.

## 3. Locked Show Work interaction: visible action, hidden result

The step engine is a two-phase state machine for each step:

1. When a card opens, display ONLY its first instruction, e.g. **'Step 1 - Find the slope.'** The calculation/result is hidden.
2. Clicking **Show work** reveals the mathematics for precisely that instruction, and only then updates any associated graph/rectangle/table highlighting.
3. The next control advances to **Step 2 - Write an equation in graphing form** without pre-revealing that step's work. Another Show work reveals its substitution. Continue to the final result.
4. Never combine 'Next step' and revealing that new step's calculation into one click. Never reveal later algebra or downstream representations before the corresponding step is authorized.
5. Preserve previously revealed steps in order. Restart returns to the first unrevealed step and resets worked graph/rectangle progress. Each example starts **collapsed** by default; opening a card should not expose the solution.
6. The reveal steps should be *small enough to teach*. Avoid a single action labelled 'Simplify' if it hides two distinct operations. The explicit teacher correction is **Distribute -> Multiply/simplify products (if needed) -> Combine like terms** as separate justified reveals. If no like terms exist, say so; do not invent a fake combine result.
7. For exponent expressions, separate distributing powers, coefficient arithmetic, product/quotient exponent rules, and converting negative exponents to positive, where they represent distinct reasoning changes.
8. The final result should occur after justified steps and only be visible on its own reveal. Do not mislabel the current equation as the result of a future instruction.

**Illustrative aligned example, not a substitute for a bank item:**

Question: `Write the equation of the line passing through (3,-6) and (1,-4).`

- Step 1 instruction visible: `Find the slope using the two points.` Show work: `m=(-4-(-6))/(1-3)=2/(-2)=-1`.
- Step 2 instruction visible: `Write an equation in graphing form using the point (3,-6).` Show work: `y=-1(x-3)-6`.
- Step 3 instruction visible: `Distribute -1.` Show work: `y=-x+3-6`.
- Step 4 instruction visible: `Combine the constant terms.` Show work: `y=-x-3`.
- Optionally verify by substituting both original points if the question/lesson explicitly asks for checking; do not silently add another assessed job.

The word 'Photomath-style' is NOT a student-facing label. Prefer **Worked steps**, **Show work**, **You Try It**.

## 4. Equations, slope and named forms

- **Graphing form means exactly `y=m(x-h)+k`**, with known slope `m` and point `(h,k)`. This is the teacher's default instructional form when using a known point and slope. It is equivalent to point-slope form but is NOT named point-slope form in this teacher's materials.
- `y=mx+b` is **slope-intercept form**, never renamed 'graphing form'.
- `y-y1=m(x-x1)` is conventional point-slope form, used when an approved assessment item explicitly requests it or when useful for comparison; do not replace the teacher's preferred graphing form with it in new walkthroughs.
- For **slope read from an actual graph**, show horizontal run and vertical rise on the graph; let students see the signed movement, not just a memorized `(y2-y1)/(x2-x1)` formula. For **two coordinate points without a graph**, the two-point difference formula is appropriate.
- Distinguish graph reading, graph drawing, equation writing, equation conversion, and interpreting starting value. The whole task determines evidence/level; do not grade implied subskills without independent student response.
- Standard form `Ax+By=C` may be graphed via intercepts or conversion. Horizontal/vertical lines need exact slope/intercept interpretation, including when an intercept does not exist.

## 5. Progressive coordinate planes and layout

- On a graph-construction EX, present the blank coordinate plane first. After the relevant Show work clicks, reveal chosen starting point(s), signed rise/run, additional points, then the complete line extended in both directions with legible arrows.
- On a graph-reading EX, display the GIVEN graph/line immediately; use subsequent Show work clicks to highlight the rise/run, intercept or other feature being analyzed. Do not make students infer a line from a blank plane.
- Keep **Worked steps on the LEFT** and **graph on the RIGHT** on wide screens. The Next/Show work controls sit ABOVE the graph. When the history grows beyond the graph height, only the left step panel scrolls independently; DO NOT delete prior steps merely to keep the graph in view. On iPad/narrow screens, stack the pieces legibly without horizontal overflow.
- Graph and text must be synchronized: each reveal changes exactly the corresponding visual feature; all coordinates, slope, intercepts, graph extent and label positions are independently checked against the source math.
- Avoid overlapping point labels, rise/run labels, ticks and arrows; preserve large, undistorted grids. The interactive YTI graph begins blank for drawing if the YTI asks the student to graph; a YTI that asks to READ a given line must show that line immediately.
- If a graph is not necessary for the requested mathematical job, omit it instead of padding the page with decoration.

## 6. Generic rectangles for polynomial multiplication

- Use a mathematically correct **2 x 2 rectangle** for binomial times binomial and **2 x 3** for binomial times trinomial. Use generous equal-sized cells, real visible algebra and no underscore blanks.
- **Before Step 1 Show work:** do not show the labeled generic rectangle at all. The first instruction asks the student to set it up.
- **Step 1 Show work:** reveal the factor labels on the left/top with blank internal cells.
- Subsequent steps: reveal all products in the first row, then those in the next row, in the actual worked sequence; do NOT fill future cells early.
- Separate the **partial-product stage** from **combining like terms** in the final polynomial. Show intermediate expanded expressions when needed. No compression into a 'distribute and combine' button.
- The YTI uses a distinct approved parallel variant and a blank labeled rectangle (if that is appropriate for the independent student task); do not fill its cells until **Check answer**.
- Independently verify every cell, signs, exponent rules, sums and final polynomial; visually check its presentation on desktop and iPad.

## 7. Tables, starting value and authentic interval work

- Do not make every x-table `0,1,2,3` merely for rendering convenience. Include non-unit/unequal x-intervals as appropriate to the LG, while making all y-values mathematically consistent.
- Compute slope as `change in y / change in x`, showing actual differences. If an example claims constant rate, check every displayed interval, not an arbitrary subset.
- If the instruction asks **'Identify the starting value at x=0'**, highlight the `x=0` column (both x and y entries) only on the relevant step, and add a short explanation `When x=0, y=b` with the ACTUAL value. Highlighting must survive MathJax rendering.
- A table with no `x=0` entry must not fabricate a directly read intercept; derive it mathematically.
- A review-only adaptation of bank table inputs must be marked as an adaptation and independently checked. It does **not** overwrite an approved family/version or automatically create a teacher-approved new variant. Do not adapt assessment-bank questions silently.

## 8. EX / YTI structure and interaction

- Every worked EX has a parallel YTI at the same method/representation/difficulty level, normally a different approved Practice variant from the same source family. Preserve both source IDs.
- EX walks students through an actual method; YTI asks them to do it independently, then uses **Check answer** to reveal an accurate result. No score is generated or transmitted.
- Each LG is an index destination; default reviewed examples are COLLAPSED and can be selectively opened. Students may mark an example 'reviewed' on their own device without claiming that a grade/evidence has been earned.
- For the January 2027 *pilot* library, the teacher chose **8 EX/YTI pairs per LG (3 Level 1 + 5 Level 2)** across six LGs, 48 pairs in total. This exact count reflects that pilot; future chapters should get enough meaningful examples based on the Assessment Plan rather than mechanical 8-question quotas.
- Retain visible **Review index** and the verified **Student Practice Builder** link `https://tnezki.github.io/algebra/student_practice_builder/index.html`. Avoid obsolete builder links.
- Maintain a clear bank provenance record and deterministic local rendering; MathJax/graph code should load without generative AI services or a private backend.

## 9. Mandatory quality gates before publishing or reusing a method

**Pass A - mathematical/pedagogical:** check exact target LG/DM, authentic assessment-style prompt, coherence of EX/YTI, purpose, step order (one action per revealed work), complete endpoint, appropriate representation, concept vocabulary and no pedagogical sleight of hand.

**Pass B - independent correctness/provenance:** independently recompute every formula, intermediate line, answer/key, YTI, graph coordinate/line, generic-rectangle cell, table interval, units and restrictions. Verify approved Practice vs Assessment eligibility and that source IDs/variants are true. No new family/variation may be silently approved.

**Pass C - user-experience/rendering:** test all collapsed cards, Show work and Next step alternation, no premature reveal or accidental double-advance, restart, answer checking, graph/rectangle synchronization, left-pane scrolling, x=0 highlight, MathJax, responsiveness/iPad/touch, keyboard access, no clipped math/graphs/overlapping labels, no accidental name/grade exposure.

**Regression invariants:** preserve all unrelated LGs, source bank families/versions, published site paths and link, teacher approval records, exam content separation, Portfolio/grade calculations and local-only transfer rules. No claim of browser/mobile pass unless actually executed. Give the teacher an opportunity to inspect the updated page; do not keep redesigning the accepted layout.

## 10. Where this standard lives and what it does NOT authorize

The current working pilot is `algebra/semester_exam_review_2027/` (`index.html`, six `lg_*.html` files, `review.js`, `review_data.js`, `review.css`, `bank_provenance.json`). Those current installed files, not this document's illustration, define execution specifics. This document describes the teacher's AUTHORING and QA contract.

Do not turn the review into an exam, expose the 30 selected exam families/answer keys on a public page, rewrite Assessment Bank questions to match review terminology, implement the planned permanent all-LG library before semester closeout, or introduce new grading rules.
