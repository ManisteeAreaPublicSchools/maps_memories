# NEW BUILD — SPRING 2027 ALGEBRA 1 TEACHER TOOL
## Copy-and-paste prompt for a fresh ChatGPT conversation (December 23, 2026)

We are ready to begin the **planning and architecture of my new, separate Spring 2027 Algebra 1 Teacher Tool**. This is NOT simply a repair to the current Four-Week Tool and NOT yet the full-year 2027–28 tool. We have largely worked out the mathematical/assessment philosophy and many Python, bank, render, Quick Check and grading mechanisms. I want a cleaner design and easier Modified Lesson Builder, grounded in our new Assessment Plan **before any code**.

**FIRST: Read this installed handoff completely:**
`maps_memories/standards/algebra1_fourweek/ALGEBRA1_SPRING2027_TEACHER_TOOL_MASTER_HANDOFF_20261223.md`

**Mandatory live Assessment Plan:**
https://docs.google.com/document/d/1gap2fXyCIo7_dcAjbElXcD0QbLtvmFh9gDgjNBUAq3M/edit

Read the COMPLETE current Google Doc, including the detailed families, supporting skills, Levels 1/2, Challenge, and generation rules. I consider this **our new master Assessment Plan**, not just a curriculum outline. It currently contains **9 next-year chapters and 20 Learning Goals**. I have **approved next-year Chapters 1–4 (11 LGs)** as the starting assessment blueprint. This means I approve the content/family architecture, not that every candidate question/variant has been authored or QA-approved. Next-year Chapters 5–9 need further audit; newer explicit decisions override older records showing 18 LGs or other chapter orders.

## Correct spring sequence — teacher confirmed

I call next year's chapter `nychN` (for example `nych3` means the 2027–28 Chapter 3). Spring 2027 classroom/display chapters are DIFFERENT:

- **Spring Chapter 5 = nych1**, Functions (approved source chapter).
- **Spring Chapter 6 = nych4**, Systems of Equations (approved source chapter).
- **Spring Chapter 7 = nych5**, Sequences as a Bridge to Growth Models (planned sequence; source chapter not yet fully audited).
- **Spring Chapter 8 = nych7**, Quadratic Functions (planned sequence; source chapter not yet fully audited).
- **nych6, Exponential Functions, moves to the END of the spring sequence**. Do not accidentally teach it in nych order. Its actual spring display chapter number is still to be decided.
- The remaining spring chapters AFTER Chapter 8 are not fully assigned; discuss rather than assume. The previous duplicate Chapter 6 was corrected: Chapter 7 is nych5.

Next year's original nine-chapter/20-LG source blueprint, in order:
1. nych1 Functions: 1.1, 1.2.
2. nych2 Linear Relationships: 2.1, 2.2, 2.3.
3. nych3 Expressions and Equations: 3.1, 3.2, 3.3, 3.4.
4. nych4 Systems: 4.1, 4.2.
5. nych5 Sequences: 5.1.
6. nych6 Exponentials: 6.1, 6.2.
7. nych7 Quadratics: 7.1, 7.2.
8. nych8 Solving Quadratics and Inequalities: 8.1, 8.2, 8.3.
9. nych9 Data/Statistics/Modeling: 9.1.

**Important architectural question:** Propose a stable separation between canonical LG identity, next-year `nych`, spring classroom chapter number, lesson sequence, bank family ID and variant ID. We must reuse the same math banks next year without pretending a spring Chapter 5 LG is a different mathematical standard. Existing Four-Week Chapter 4a is linear, not nych4 systems.

## Our approved assessment/bank direction

- The plan is `Chapter → LG → supporting skills / Practice families and Levels 1/2/Challenge Assessment families → fixed question family → parallel variants`.
- One family = one consistent mathematical question structure and student action; a variant may swap calibrated values, signs and parameters without changing the representation or the method being assessed. Equation, table and graph evaluation of f(a) are separate families.
- The tool MUST permit safe future additions of family records, questions, answer/solution variants and controlled story templates without breaking approved identities or forcing a wholesale rebuild. Maintain teacher review, math QA, provenance and practice/assessment eligibility separation.
- **Do NOT create sub-families now**. I agree that optional sub-families may come later (e.g. discrete/linear/quadratic graph types), so design extensible Python/data rules, but don't add empty subfamily columns or cumbersome UI now.
- **nych4.1 contextual variation**: one family may contain different story contexts if the same two-equation structure, action and comparable difficulty remain. A changed mathematical relationship may need a distinct family.
- **nych4.2 solution count**: THREE SEPARATE internally-labeled question families—one solution, no solution, infinitely many—with identical student wording **"Determine the number of solutions to the system. Explain your reasoning."** Each item shows ONE system. Never reveal family outcome label. Do not combine three systems in one question.
- Every normal **Solve a System** item, at any difficulty, must generate **exactly one unique solution**, not no-solution/IMS. Only the dedicated classifier families vary the solution-count outcome.
- **nych2.2 linear graphing and nych3.3 linear equation solving** should later source warm-ups from their approved family banks; do not implement warm-ups yet, because I have more ideas to discuss after we focus on plan/architecture.
- nych3.3 algebra structure boundaries: `ax+b=c` practice-only; `a-bx=c` Level 1; `b(cx+d)+a=e` and `b(cx+d)+ax=e` Level 1; `a+b(cx+d)=ex` Level 2; `a+b(cx+d)=e(fx+g)+h` provisional Challenge. Read all other exact constraints and family names in live Doc.
- nych3.1 exponent bounds: L1 one variable/no numeric coefficients, L2 two variables/integer coefficients/at most two exponent rules, Challenge three variables/more than two rules; flag tricky edge cases rather than silently changing them.
- Distinguish nych2.3's *given slope/intercept* equation task from *direct contextual situation* task; both are intentionally separate.
- Never assume the Challenge list is automatically a graded Level 3.

## Reuse and protect the current infrastructure

Read current Curriculum Philosophy v3.19/amendments and actual relevant Framework and approved Four-Week Assessment Plans/DMs, bank standards, actual latest Python/JS/CSS and tests via the connected Google Drive mirror and canonical repository, the current Modified Lesson Builder V7 print styling, Graph Tool, practice banks, Quick Check/scanner/evaluator and Portfolio contract, Dec 9 master tasks and Dec 23 newer handoffs, and latest `curriculum_transfer/3` contract/approved roots. The existing installed source is authority for what actually works; do not infer implementation from past transfer ZIPs.

Keep current student records, approved banks, Portfolio calculations and upcoming January 14–15 2027 old-semester exams untouched. The old tool has private evidence and distinct old LG IDs. New tools must not auto-import/overwrite records or change grades. Teacher chooses PowerSchool weights; do not change mastery mathematics to make statistics count less in PowerSchool. No student info or rosters in public repos or transfer ZIPs. All GitHub actions remain **read-only** for ChatGPT; I handle local install/sync with GitHub Desktop.

Reuse proven Python generation, mathematical validation, bank selectors, V7 CSS, graph/generic-rectangle renderers, EX/YTI progressive Show Work (align each action with the CURRENT equation), automatic overflow, standalone flattened/duplex/Notability-compatible PDFs, student practice and AI/teacher-reviewed paper Quick Check grading **where sensible**. Simplify the Modified Lesson Builder around approved LGs, methods and optional components, without forcing generation of every output. Avoid speculative full rewrites of reliable legacy mechanics.

## FIRST DESIGN DISCUSSION (no code yet)

1. Briefly verify what the live Assessment Plan actually contains and the approval boundary: nych1–4 approved, 11 LGs; nych5–9 still need approval.
2. Confirm the spring Ch5=nych1, Ch6=nych4, Ch7=nych5, Ch8=nych7 and nych6-at-end sequence. Flag only **remaining** unmapped spring chapters.
3. Inspect installed source and recommend a stable **canonical LG / display-chapter / family identity crosswalk**.
4. Propose a practical **folder/module structure** for the fresh Teacher Tool: curriculum, semester maps, bank definitions and variants, question generation and QA, lesson builder/renderers, warm-up eligibility, Quick Checks, practice, grading/teacher review, Portfolio, student/teacher print output, private data boundaries, contracts and tests. Check roots/installer before making directories.
5. Propose a clean **teacher-facing UI/navigation and workflow**. Possible areas: Curriculum/LGs, Bank Management, Lesson Builder, Quick Check Builder, Student Practice, Grading Review, Portfolio Reports, Saved Resources. Treat these as discussion candidates, not approved implementation.
6. Recommend a minimal first-phase tool for actual spring instruction and assessments, with math/print QA on representative approved questions and protected teacher approvals. Discuss this with me **before writing code**.

When file creation is later authorized, deliver **only one** authoritative schema-3 GitHub/Curriculum Transfer ZIP, with the ZIP link at the top and bottom of your reply, never separate component files. No GitHub writes, commits, pulls, pushes or synchronization.

**Start with the architecture discussion now. Do not ask me to re-explain decisions already in this handoff or the live plan.**
