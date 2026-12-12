# Algebra 1 Four-Week — LG 3.2 MathGPT Prompt Construction: COMPLETE Next-Chat Handoff

**Recorded:** 2026-12-12 (America/Detroit)  
**Status:** Current conversation decisions / prompt-authoring handoff; DOCUMENTATION ONLY.  
**Immediate next task:** Create the teacher-ready **MathGPT prompt for LG 3.2**, using the current course authority and the approved *one worthwhile complete question = one family* workflow. **Do not build or install the LG 3.2 bank yet.** Teacher will run MathGPT and return its Markdown questions for ChatGPT to curate and expand.  
**Handoff location:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_LG32_MATHGPT_PROMPT_BUILD_NEXT_CHAT_HANDOFF_20261212.md`  
**Companion copy/paste new-chat kickoff:** `ALGEBRA1_LG32_MATHGPT_PROMPT_BUILD_NEXT_CHAT_START_20261212.md`.

## 1. What the teacher is trying to achieve

Build good, fair ninth-grade Algebra 1 Assessment Banks efficiently. The teacher does **not** want to run both MathGPT and Claude for every Learning Goal, repeatedly redesign proven questions, inspect hundreds of numerical swaps, or debate a model-generated family taxonomy when the actual question quality is strong. MathGPT has proved fast and capable of making worthwhile questions. ChatGPT then does the curation, exact parameter variations, mathematical checks, teacher review integration, and safe installation. Claude is an **optional targeted second opinion**, not part of the default workflow.

**Do not restart the philosophical discussion** or relitigate what Easy/Medium/Hard means abstractly. Teacher already approved the authoring process below and wants to proceed to LG 3.2. Maintain focus, make reasonable decisions, and flag only genuine content/authority ambiguities.

The immediate deliverable from the NEXT chat is **the prompt to paste into MathGPT**. It is not the 3.2 assessment bank, 12-variation expansion, another model comparison, live Quick Check alteration, or practice-bank rebuild.

## 2. Read the authorities, and resolve earlier wording conflicts by date

Read the following **complete current copies** from the connected Google Drive mirror (or read-only GitHub when appropriate). Do not use an old transfer ZIP as proof that the installed application changed.

1. `memories/Curriculum_Philosophy.txt` and relevant current amendments. Core philosophy: practice creates learning; assessment collects evidence; focus on approved I Can statements; retain good material; independent verification; teacher control.
2. `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` — exact current section-level goal and Demonstrations of Mastery. This is the preferred course authority for LG 3.2 wording.
3. `maps_memories/standards/algebra1_fourweek/ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md` — **newer one-question-one-family decision**, MathGPT/Claude handling, LG 3.1 Easy-specific coefficient calibration, Extensions and approval.
4. `maps_memories/standards/question_banks/ASSESSMENT_BANK_MATHGPT_ONE_QUESTION_ONE_FAMILY_PROMPT_TEMPLATE.md` — CURRENT reusable external-AI prompt template; customize it for 3.2 instead of inventing a new workflow.
5. `maps_memories/standards/question_banks/LEARNING_GOAL_DIFFICULTY_BANK_BUILD_STANDARD_20261208.md` — seven approved general progression blueprints and bank design framework. Its **older instruction to group anchors into families** is superseded by the teacher's newer explicit instruction that **each worthwhile complete question IS its own family**. Its older LG 3.2 wording that ends in "explain my reasoning" is not the exact current Assessment Plan wording; do not automatically add explanation requirements.
6. `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md` — classroom quality / independent mathematics / final rendering and integration QA.
7. `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BANKS_ME_PORTFOLIO_MASTER_HANDOFF_20261212.md` and the relevant **current** bank consumer/assessment contracts. This LG 3.2 prompt work is an intentional narrow next task; it does not authorize unrelated Portfolio, M&E, chapter 4a/5a, or Practice changes.
8. For later bank implementation only: latest installed `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json`, `ALG1_CH03_ASSESSMENT_SCOPE_V3.json`, assessment review UI, Quick Check consumer, and `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt`. Preserve approved material and historical source identity.

**Authority hierarchy:** newest explicit teacher decision > current approved Learning Goal / Assessment Plan > applicable canonical standards/contracts > older proposal, mockup, or stale handoff. If the mirror and a prior ZIP differ, report what is verified installed; do not guess.

## 3. Exact verified LG 3.2 authority and mathematical boundaries

Current section-level Assessment Plan (`ALG1-S3.2`):

> **I can multiply and simplify algebraic expressions using the distributive property.**

Approved **Demonstrations of Mastery** (not a mandatory rectangular family matrix):

- **D1 / `ALG1-S3.2-DM01`:** Multiply a monomial by a polynomial.
- **D2 / `ALG1-S3.2-DM02`:** Multiply two binomials, including negative terms and coefficients.
- **D3 / `ALG1-S3.2-DM03`:** Multiply a binomial by a trinomial.

Related lessons: `3.2.1`, `3.2.2`, `3.2.3`, `3.2.4`.

The plan separately lists **Practice Skills/Methods:** model multiplication using area models and generic rectangles; apply the distributive property; combine like terms; compare/explain why multiplication methods agree. These may guide good representations or later practice, but **do not force a method name, an area model, a written defense, or a proof onto every student-facing core assessment question**. The mastery is the correct multiplication and complete simplification. Avoid incomplete "partial product only" results if the task says simplify. A legitimate short multipart anchor stays one question/family.

Approved initial **LG 3.2 difficulty blueprint** from the seven-progression guide (apply intelligently, not rigidly):

- **Easy:** accessible monomial × binomial/distribution; modest sign or coefficient work where appropriate; a simple meaningful area representation can be used if it truly assesses the goal. **Do not import LG 3.1's no-coefficients-in-Easy rule to LG 3.2 automatically.**
- **Medium:** binomial × binomial, correctly combine like terms, meaningful signs/coefficients or a compact generic-rectangle representation when worthwhile.
- **Hard:** appropriately involved binomial × trinomial and substantial multiplication with signs/coefficients; grade-appropriate complexity, no artificial arithmetic or unrelated prerequisite. Older blueprint mentions trinomial × trinomial; this is **not an explicit current D1–D3 requirement** and must not displace the actual LG 3.2 demonstrations without teacher direction.
- **Apply:** context/model/missing area/dimensions/comparison can be tagged Easy, Medium or Hard according to mathematical demand. **Apply is a question type, not a fourth mastery tier.**

It is NOT necessary to put exactly one D1, D2 and D3 family at each difficulty. Check that the **entire candidate set** meaningfully covers the current demonstrations. Individual anchors need not each cover all of them. Maintain fair evidence demands for a student who may encounter different parallel forms later.

## 4. LOCKED WORKFLOW — how we arrived here

### Final teacher decisions

1. **MathGPT generates student-facing individual ANCHOR QUESTIONS first**, separated into Easy / Medium / Hard and a small optional Extensions section. The tried-and-accepted target is approximately **6–8 mathematically distinct anchors per regular difficulty** plus **2–4 worthwhile optional Extension anchors**. These numbers are flexible, not artificial quotas.
2. **"Each question is the family."** Each complete worthwhile MathGPT question is the candidate family template. If it has parts (a)/(b)/(c), the whole multipart task is ONE family and all parts are retained. Do not merge unrelated anchors or reorganize Phase A into "proposed families" in Phase B.
3. MathGPT should **not** generate 12 number swaps, full answers or worked solutions in its first idea-generation run. Do not ask it to build an entire 144/192-question bank. Do not ask it to generate a family taxonomy/grouping. A compact author-only demonstration coverage check is welcome; it is not a second grouping pass.
4. ChatGPT independently judges the **actual mathematics**: worthiness, grade level, fairness, variety, approximate duration, D1–D3 coverage, relative level, mathematical correctness and honest application. Do not elevate superficial organizational objections above strong questions. Repair obvious issues, flag real mathematical defects and identify meaningful gaps. Preserve already-approved strong existing bank content when the later build occurs.
5. **Each selected anchor becomes 12 genuinely parallel verified variations** in the later construction stage, with the original anchor as Version 01 when mathematically valid. Retain task structure, number of parts, response demands, difficulty, mathematical evidence and legitimate domain conditions. No duplicates, accidental cancellations that eliminate the skill, invalid parameters, or variant-induced jumps between levels.
6. ChatGPT verifies answers and mathematical equivalence **independently** with exact algebraic checks, symbolic computation and appropriate numerical substitution; verifies HTML/MathJax, visual page rendering, bank reviewer, offline prints and consumer compatibility when actually building. Strong pedagogical step-by-step/Photomath-style exposition is a **later dedicated improvement**, not a reason to delay good anchor questions. Keep current solutions valid and helpful.
7. Teacher reviews **representative family questions and flagged exceptions**, not every minor numerical variation. Teacher may use Approve / Needs changes / Reject / Move to Practice / Clear, comments and `+ Request Family` (including under Extensions and a future Multiple Choice section). One **Export Review & Requests JSON** carries teacher review and requests; the previously redundant Import Review JSON and Build AI Request buttons were removed from the Assessment view.
8. **Approve is the FINAL teacher approval decision** for that family and its mathematically verified 12 variations in that reviewed use/category. Do NOT demand a second teacher approval or ask the teacher to reapprove already approved questions. New unreviewed families remain ineligible. Needs changes / Reject must not activate them. Exporting JSON and installing the resulting Curriculum Transfer **deploys** the teacher's decision; browser-only selection itself cannot edit repository files or alter live Quick Check eligibility. Newly approved core questions become eligible in the future through the reviewed installed bank/consumer pathway. Previously printed paper source maps/history stay frozen.
9. Optional **Extensions are separate**, not an additional Easy/Medium/Hard adaptive tier. Ordinary Hard multi-step math is not automatically Extension. Strong Extension changes the thinking move (work backward, compare structures, missing expression, meaningful compact application) while staying in Algebra 1. DOK is cognitive demand, not bigger arithmetic. Borrow DOK 2 / short DOK 3 from the teacher's district Tiered Task Tool; no forced DOK 4 investigation, long essay or advanced symbolic-exponent system. Future **Performance Tasks** own prolonged justification and investigation.
10. **Multiple Choice is a separate test-only pool**, planned for development before the semester ends. A placeholder sits after Extensions and before the legacy archive; do not generate MC as part of the initial LG 3.2 MathGPT anchor request unless the teacher explicitly requests it.

### What we tested, and what is SUPERSEDED

- Initial MathGPT and Claude LG 3.1 Extension experiments yielded some good ideas. Claude was more consistently strategic, MathGPT often made complexity symbolic. This led to short DOK 2–3 Extension guidance, **not** a requirement to use Claude on every goal.
- A full-bank prompt compelled a Demonstration × difficulty grid, resulting in MathGPT **12 families / 144 variations** and Claude **16 families / 192 variations** for LG 3.1. It manufactured organization before we had chosen worthwhile questions. **Do not reuse that full-bank prompt.**
- A representative-first MathGPT experiment generated **21 anchors** (7 Easy, 7 Medium, 7 Hard) and optional Extensions in about one minute. MathGPT also proposed Phase B family groupings; its groupings were less useful, but **the actual math questions—including realistic multistep Medium/Hard and Extensions—were good**. Teacher explicitly rejected the assistant's preoccupation with family grouping and approved the quality of the student problems.
- Teacher clarified unequivocally that **each anchor is already its own family**. The rebuilt LG 3.1 Assessment was constructed from those 21 anchors plus four optional Extensions with 12 variations each; later teacher feedback reclassified and retired selected anchors.
- **LG 3.1-specific Easy rule:** no non-unit numerical coefficients in the Easy exponent expressions; numeric bases are acceptable for exponent evaluation. Keep Medium/Hard coefficients. This was explicitly approved and applied to 3.1. **Do not generalize it to LG 3.2** or reopen the issue.
- MathGPT/Claude shared web chat links proved unreliable for the assistant; **stop using links for content handoff**. Require a complete downloadable **Markdown `.md` file and the full response in conversation**, original LaTeX/MathJax math source, stable question IDs, no PDF, no screenshot of math and no reliance on external model reading private/unreachable GitHub. Attach the quality standard to MathGPT if the raw GitHub link is inaccessible; the prompt itself must carry the critical requirements.

## 5. LG 3.1 review and activation snapshot — DO NOT confuse prepared ZIP with installed state

Teacher completed the LG 3.1 review and requested these changes, applied in the preceding review transfer:

- `LG31-ANCHOR-M-A07` moved from Medium to Hard.
- `LG31-ANCHOR-H-A05` moved from Hard to optional Extensions.
- `LG31-ANCHOR-X02` rejected/retired and retained in the archive.
- LG 3.1 Easy coefficient cleanup applied without altering Medium, Hard or Extensions.
- Approved review controls and `+ Request Family` supported across standard difficulty tiers and Extensions; `Multiple Choice · Tests` is a blank future section; Legacy/retired appears after it.

The **most recent PREPARED** ZIP in the prior chat was:
`Algebra1_LG31_Teacher_Approval_Activates_QuickChecks_20261212_GITHUB_TRANSFER.zip`.
It contains a schema-3 transfer promoting teacher-approved LG 3.1 content to actual future Quick Check eligibility: **20 core families (7 Easy, 6 Medium, 7 Hard; 240 eligible variants)** and **4 approved separate Extensions**, with the rejected Extension archived. The transfer also introduces a Quick Check gate to prevent unapproved new families/variants entering the core pool, and display of recorded approval without a misleading "Candidate · teacher approval required" warning.

**IMPORTANT:** The previous assistant reports QA success of that ZIP, but the NEXT chat must **verify installation in the connected mirror** before calling its new bank/selection active. The user did not explicitly confirm installation after the ZIP was supplied. The handoff package itself **does not install or activate** any questions. Do not request another approval for the teacher's existing LG 3.1 decisions.

For LG 3.2, the existing bank already contains previous assessment families, MC and Extensions, plus current approved content. Before its eventual bank replacement, inspect approval/eligibility status, retain strong material, avoid duplicate anchors, and keep old family IDs and the personalized scan/grade chain. **The immediate prompt-authoring stage does not edit these files.**

## 6. Content quality rules for the LG 3.2 MathGPT prompt

- Student directions should be concise, e.g., **"Multiply and simplify."** Do not disclose the exponent/FOIL/distribution rule or name the algorithm students should pick when method choice contributes to mastery.
- Each anchor must have real mathematical purpose, use reasonable coefficients and exponents, and complete simplification (including like terms). A visually longer valid Hard expression is fine if the demand is appropriate to ninth-grade Algebra 1; bigger arithmetic alone is not rigor.
- Mixed signs/coefficients, whole polynomial products, and realistic binomial × trinomial structure belong. Avoid incomplete generic-rectangle filling presented as final simplification unless that is deliberately the evidence target.
- A short cohesive multipart question can assess more than one relevant component and stays one family. Do not automatically make every question multipart or tack on "explain why".
- A math model/area drawing can make a worthwhile independent task when it actually assesses multiplication. Avoid artificial narratives and don't force the area-model method in each question.
- Avoid unauthorized higher-course prerequisites and irrelevant symbolic puzzles. Preserve clear variable assumptions and avoid degeneracies, trivial cancellations, nonparallel difficulty, and duplicate tasks that differ only in numbers/letters.
- Questions must be original; don't reproduce copyrighted CPM/publisher questions verbatim. Existing authentic CPM Review & Preview is preserved as immutable source reference, not reauthored from memory.
- Fairness is about **comparable evidence opportunities and verified variation difficulty** per family, and thoughtful demonstration coverage across the whole bank; not the exact same D1/D2/D3 count in each tier.
- The prompt must ask MathGPT for: around 6–8 distinct complete questions each in Easy, Medium, Hard; 2–4 separate optional Extensions; stable IDs; student-facing text and principal-D author tags; compact D1–D3 coverage check; full output in conversation plus downloadable `.md` preserving LaTeX; **no 12 variants, answers, solutions, family proposal phase, secondary grouping, JSON/code, MC, PDF, or public link**.

## 7. Safe boundaries and subsequent stages

The paper Quick Check pipeline is personalized and duplex-scanned; printed student/question IDs, exact frozen printed questions, correct answers, worked solutions and source maps must survive any future bank update. Teacher-reviewed M&E numeric scoring is on **0–5/N**, with N reserved for blank/missing/no assessable response and uncertain transcription flagged for teacher review; older evidence and the **last-eight** mastery method are protected. **Bank prompt generation must not change any M&E scoring, adaptive level selector, Practice Builder, student permissions, grades, scans or historical assessments.**

Future repository changes follow **one reviewed `curriculum_transfer/3` GitHub Transfer ZIP** only; root aliases from actual current approved roots; exact existing SHA-256 for any replacement; no private student data. ChatGPT may read connected Drive mirror and GitHub but must not write/commit/push GitHub or automatically sync repositories. Teacher installs the ZIP locally and handles GitHub Desktop.

**This handoff is documentation only. It does not assert that an older proposal, a transfer file in chat, or an unverified repo state is installed.**

## 8. Exact handoff completion contract — next chat

1. Reopen and read the exact handoff and referenced CURRENT authorities; verify the LG 3.2 Assessment Plan wording and D1–D3.
2. Produce **one polished, standalone MathGPT prompt for LG 3.2** that a teacher can copy directly. Include critical design directions inside the prompt; it must not require MathGPT to access a possibly private GitHub repository.
3. Do **not** run the external AI, create numbered variants, assemble the 3.2 bank, alter approvals or create another Curriculum Transfer unless the teacher makes a separate implementation request.
4. Then the teacher will run MathGPT and upload its `.md` output. ChatGPT will review anchors and then later build/verify one family and 12 variations per worthwhile anchor, for teacher review and normal approval/installation.
5. Stay on LG 3.2. Avoid discussing next-course work or repeating the settled bank design debate.

**If some older standard still says "group related anchors" or "one family per demonstration per level," apply the newer teacher-locked ONE ANCHOR = ONE FAMILY direction from this handoff and the LG 3.1 quality standard.**
