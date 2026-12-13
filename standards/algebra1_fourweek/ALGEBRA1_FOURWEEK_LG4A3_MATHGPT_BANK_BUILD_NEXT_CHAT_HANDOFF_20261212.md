# Algebra 1 Four-Week - LG 4a.3 MathGPT Assessment Bank Build - Next-Chat Master Handoff

Recorded: 2026-12-12 (America/Detroit)
Status: Documentation/handoff ONLY. This handoff does not build, approve, or install any 4a.3 question families and does not edit student records.
Next action: When the teacher uploads the completed MathGPT Markdown anchor-question file, BUILD the new Learning Goal 4a.3 Assessment Bank in one focused implementation and return ONE tested, local-only curriculum_transfer/3 ZIP. The finished MathGPT Markdown has NOT been supplied in the conversation creating this handoff. Do not invent its contents or treat the earlier MathGPT authoring prompt as the returned questions.
Companion next-chat prompt: ALGEBRA1_FOURWEEK_LG4A3_MATHGPT_BANK_BUILD_NEW_CHAT_PROMPT_20261212.md

## 1. Nonnegotiable first step: fresh, COMPLETE source deep dive

Before editing files, fully read and reconcile, in their CURRENT versions from the connected Google Drive mirror:

1. `memories/Curriculum_Philosophy.txt` and all applicable current amendments (Portfolio, print layout, local tools/mirrors, downstream representations, shared curriculum/teacher workspaces). The newest teacher decision and newest amendment take precedence over older descriptions.
2. `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BANKS_ME_PORTFOLIO_MASTER_HANDOFF_20261212.md` in its entirety, including references to the COMPLETE prior master task list (`ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md`); current Big Picture and relevant Four-Week memories. Do not discard deferred tasks, but do not act on them now.
3. The ACTUAL `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` entry for LG 4a.3, including exact goal, Demonstrations of Mastery, supporting skills, practice methods, status, and source lessons. Also read `banks/data/ALG1_CH4A_ASSESSMENT_SCOPE_V1.json` and `banks/data/ALG1_CH4A_FAMILY_SETS_V1.json` in full for the relevant families, eligibility and schema.
4. Current bank quality and design authorities: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md`, `maps_memories/standards/question_banks/LEARNING_GOAL_DIFFICULTY_BANK_BUILD_STANDARD_20261208.md`, `QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md`, and the current `ASSESSMENT_BANK_MATHGPT_ONE_QUESTION_ONE_FAMILY_PROMPT_TEMPLATE.md`.
5. Current `maps_memories/standards/algebra1_fourweek/ALGEBRA1_TEACHER_BANK_REVIEW_UI_CONTRACT.md`, `ALGEBRA1_ASSESSMENT_REVIEW_AI_REQUEST_CONTRACT.md`, and `ALGEBRA1_ASSESSMENT_BANK_REVIEW_WORKFLOW_FIX_LEDGER_20261212.md`. The live December 12 **direct local approval** amendments override the outdated Pending Installation or approval-via-export descriptions.
6. Graph authority: `memories/Tools/DISTRICT_GRAPH_RENDERING_STANDARD.md` and `memories/Tools/MANIFEST.json` -> `tools.graph_tool` (currently `memories/Tools/graph_tool.py`). Read current graph capabilities and the bank rendering/print consumer before building.
7. Current `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt` (schema `curriculum_transfer/3`) and actual installed approved-root mapping. Verify the existing transfer helper and use approved `algebra1_fourweek_tool` for application files, `maps_memories` for canonical memories as appropriate.
8. Complete latest Student Portfolio Visual Contract (ChatGPT Space Page `https://chatgpt.com/space/page_05349ad9e64c8191af409c5245797487`) as an authority for future downstream uses. This build must NOT modify Portfolio, M&E, student work, grades, or its separate future tasks.
9. Fresh latest installed code in the Google Drive mirror: `Algebra1_FourWeek_Tool/banks/bank_v2.js`, `bank_v2.css`, `assessment.html`, `app/server.py`, `app/fourweek_bank_approval.py`, `app/fourweek_quickcheck.py`, actual Chapter 3 and Chapter 4a bank JSON/scope, graph assets and graph provenance, regression tests, and current optional Extension rules. Read-only GitHub inspection may help find a canonical tool; NEVER write or push GitHub.
10. The complete attached MathGPT LG4a.3 Markdown source, when provided. Inventory EVERY authored anchor; preserve author-only specifications and original LaTeX. The source must be inspected directly, not inferred from this handoff or the earlier MathGPT PROMPT.

If any truly required source is unavailable, identify the precise gap honestly; do not fill with imagined questions, lesson mappings, or variants. Do NOT ask the teacher to re-upload content that is already reachable via the Drive mirror. The MathGPT Markdown is expected as a NEW user upload to the next chat.

## 2. Exact LG4a.3 authority and the distinction to preserve

Learning Goal ID: `ALG1-S4a.3`
Exact statement: **I can accurately graph linear equations in multiple forms using slope, intercepts, and points.**
Chapter: **4a - Linear Relationships**; NOT publisher CPM Chapter 4 systems.

The current FOUR approved Demonstrations of Mastery in the actual Assessment Plan are:

- `ALG1-S4a.3-DM01`: Graph equations in slope-intercept form, including negative and fractional slopes.
- `ALG1-S4a.3-DM02`: Graph horizontal and vertical lines.
- `ALG1-S4a.3-DM03`: Graph equations in standard form using intercepts or conversion.
- `ALG1-S4a.3-DM04`: Graph equations in either point-slope form using the given point and slope.

The supporting skills (`SK01` through `SK05`) are separate from the Demonstrations of Mastery. They cover graphing y=mx+b; horizontal/vertical lines; standard form; point-slope form; and plotting/checking points and a complete line. Supporting skills guide practice and tagging but DO NOT replace the exact four DM coverage audit. In the final bank, record compatible canonical skill/DM fields verified from the live schema.

Crucial target: STUDENTS GRAPH THE LINE on a provided blank Cartesian plane. Merely calculating slope, writing an equation, selecting a graph, or rewriting into y=mx+b is not sufficient standalone LG4a.3 Assessment evidence.

As of the last inspected source snapshot, `source_lessons: []`, the 4a.3 scope had empty `lesson_ids`, `core_family_ids`, `draft_core_family_ids`, `extension_family_ids` and no teacher-approved families. Readiness was `GOAL_DEFINED_NO_AUTHORED_OR_APPROVED_FAMILIES`. These are observations, NOT permission to fabricate 4a.3 lesson IDs. The four DM targets above are from the real Assessment Plan. Check current source again before editing.

Quick Check readiness nuance: the current paper Quick Check maps lessons to LGs using actual `source_lessons`; an empty LG4a.3 lesson mapping may prevent selecting it as a current lesson even after families are reviewed. Build the ASSESSMENT BANK only; report that separate course-scheduling dependency accurately, rather than inventing lessons or claiming immediate use from the bank alone. Preserve all already functioning goal selection and eight-question paper logic.

## 3. Teacher-settled MathGPT-to-bank implementation method

- Treat the uploaded LG 4a.3 Markdown as the exact author-supplied starting point. Inventory all Easy, Medium, Hard, Optional Extensions questions with stable MathGPT anchor IDs and relevant DM tags. Check the anchor against each of the four official DM targets and actual difficulty. The previous authoring request aimed for about 7 Easy, 7 Medium, 7 Hard and 3 optional Extensions; NEVER fabricate an anchor because a quota is short. If actual Markdown differs, use what it really contains and disclose the difference.
- ONE mathematically distinct complete worthwhile anchor question = ONE new candidate family, preserving coherent multipart questions AS ONE family. No artificial regrouping, merging, or padding. Maintain anchor-source provenance. Do not silently rewrite source text except to repair a verified problem and clearly record the repair.
- Give each valid family 12 independently verified, genuinely parallel versions; use the original anchor as Version 01 if mathematically valid. The other 11 preserve the SAME graphing skill, mathematical work, number of parts, difficulty, and reasonable time/workspace. Reject accidental duplicate versions or difficult-to-plot coordinates. Verify independently, not only with the generation algorithm itself.
- Every version has full student question/HTML or MathJax, a precise answer, a clear worked mathematical solution, and an accurate answer graph/graph specification where appropriate. Use meaningful numeric variety, including negatives and rational slopes; don't always use 2 and 3. Avoid repeated numerals in unrelated roles when confusing. Easy is genuinely accessible; Medium has genuine additional structure; Hard adds meaningful strategy, not bigger numbers. Apply is a question TYPE, primarily Medium and Hard (and optional Extension), not a new difficulty. No Easy Apply.
- Coverage matrix: DM01, DM02, DM03, DM04, positive/negative/fractional slopes, zero slope, vertical lines, standard form, point-slope in both permitted forms, points satisfying equations, contextual graph domains. Never accidentally assign a finite slope to vertical line x=c.
- The teacher adopted the MathGPT-first replacement for earlier 4a.1 and 4a.2 banks. LG 4a.3 currently has no authored/approved old families; do NOT archive or alter 4a.1 or 4a.2 during this build. If a later installed 4a.3 family unexpectedly exists, reconcile against live source and protect already-approved content/IDs; report before doing any destructive replacement.
- New 4a.3 candidates MUST enter **Needs approval** unapproved. Do not mark a candidate TEACHER_APPROVED, set assessment_eligible true, or add it to the Quick Check selection pool on the teacher's behalf. Optional Extensions stay separate from adaptive core selection. Preserve original source/archived evidence and all already-approved previous-goal families.

## 4. Graphs are the center of this build: implement correctly once

**One graph engine only:** Resolve `tools.graph_tool` through the current `memories/Tools/MANIFEST.json`; use its registered Python entrypoint, not browser CSS/SVG hand drawings, arbitrary plotter copies, image generation, or a parallel dynamic endpoint. Use the actual renderer at build/QA time; do not claim Graph Tool verification when using a substitute.

**Student construction surfaces:** For each numerical version, produce a truly BLANK, answer-neutral Cartesian grid using `graph_tool.make_window_graph(ax, [], xmin, xmax, ymin, ymax, ...)` with an empty functions list. No pre-plotted solution line, intercept dots, or coordinate labels revealing the solution. User-preferred ordinary default -10 to 10 axes with unit grid and numerical labels at multiples of five, no cramped repeated origin, no unnecessary x/y decoration. Choose a different bounded window only when the data genuinely require it. No decorative arrows at the ends of blank axes. Follow exact district printed stroke weights: grid 0.6pt, axes 1.8pt, relation 2.0pt (answer key), ticks 1.2pt, answer-line exit arrows 1.5pt where applicable.

**Answer keys:** Construct the matching COMPLETE graph with correctly plotted line or context-limited ray/segment and correct units/domain, with continuation arrows for an unbounded full line. For two-line questions, align the same scale and keep visually discernible intersections/coordinates. The earlier 4a.2 failure was graph points carrying distracting coordinate labels and axes labeled too frequently. Student blank grids must have NO point labels; completed reference graphs should only label necessary features for clarity, with 5-unit axis numbering on ordinary scales.

**Delivery integration:** Graphs in the bank viewer are currently static pre-rendered vetted SVG assets served by a bounded whitelist; never require the Mac's runtime web server to import matplotlib on every page view. Preserve the current single review CSS/JS implementation and the existing graph provenance records. For Quick Check PRINT HTML/PDF, check exactly how `student_html` graph markup is consumed (`fourweek_quickcheck.py` currently recognizes `<svg class="bk-graph">`): an absolute `/banks/assets/...` image URL may render in a running browser but fail in standalone offline PDF. Embed or otherwise securely resolve the canonical SVG in print without leaving blank pages. Do not invent a new graph delivery route as a convenience. Verify the actual sample printed/previewed duplex Quick Check PDF (when possible using only safe synthetic data), including page count, legibility, workspace, student answer-neutrality and no clipped graphs. Don't adjust the entire Quick Check layout or per-question scoring to make this build fit; flag a truly incompatible print limit.

**Testing requirement:** inspect a REPRESENTATIVE SVG from each family and diverse variant (especially negative/fractional/vertical, paired graphs); then programmatically validate every generated grid/answer graph, all assets present, all SHA/provenance, and real browser render without mocks if feasible. Explicitly disclose tests not runnable on the user's Mac. No blank graphs, missing SVGs, point-label artifacts or axes with wrong numbers.

## 5. Review UI and immediate approval: NOT part of this redesign

The current teacher UI contract was updated on December 12. Reuse the EXACT existing shared `banks/bank_v2.js` and `banks/bank_v2.css`; do not create new button rows, CSS overrides, duplicate event handlers, or redefine familiar terms.

Visible filters EXACTLY: **Needs approval**, **Approved**, **All / archive**. There is NO Pending installation tab. Card controls: **Approve**, **Needs changes**, **Reject**, **Move to Practice**, **Clear**; difficulty selector and comment box in established positions; ONE `+ Add Family` at the bottom of each difficulty level, NEVER on individual cards. Export AI Change Request ZIP only for Needs Changes / Reject / Move to Practice / Add Family work.

When the teacher subsequently clicks Approve, the existing validated local server saves the family and all 12 eligible versions plus scope AT ONCE at selected tier and makes an approved CORE family eligible for FUTURE Quick Checks subject to goal/lesson selection readiness; no export for approval. It must fail visibly on stale hashes or failed write. An optional Extension never enters automatic core selection. A corrected family returns to Needs Approval with old request/comment cleared, never preapproved. DO NOT modify this pipeline merely to install new 4a.3 drafts; only make a narrowly proven cross-goal compatibility fix if a regression test exposes a legitimate gap, and disclose it.

Important previous pitfalls: A review could show Needs approval (0) while there were Needs Changes requests still pending. All reported counts/statuses must be derived from actual live bank fields and review state. An old AI Request ZIP is not an approval and not an installation package. New 4a.3 teacher approvals will happen AFTER installation and review.

## 6. Protected boundaries

DO NOT modify LG 4a.1/4a.2 content, approved difficulties, graph fixes, 12-version math, question IDs, saved decisions, archival history or current source maps. Preserve Chapter 3 and Chapter 5a bank/Quick Check behavior. Do not touch Practice Bank, Modified Lesson Builder, M&E numeric 0-5/N rubric, scanning, AI grading, teacher numeric review, last-eight mastery, N interpretation, roster, reports, Portfolio, PowerSchool, lesson scheduling, Google Drive sharing, or student-specific data.

Paper Quick Checks are personalized, teacher-controlled duplex packets. Preserve math/diagram rendering, original student/assessment IDs, saved printed source snapshots, the private original PDF, worked teacher solutions and historical evidence. Only future eligible bank families may change after separate teacher approval.

No remote GitHub writes/commits/pushes/pulls/PRs. No direct mutation of the connected Drive mirror. No unreviewed student evidence in the GitHub Transfer payload.

## 7. Build order and rigorous acceptance checklist

1. Read the full authoritative sources above, read the ATTACHED MathGPT Markdown completely, inspect current installed bank/scope/tests/renderer and actual transfer contract. Compare latest installed 4a.3 inventory and all prior-goal approvals against previous snapshots. Do not base work on an old ChatGPT claim that a ZIP was installed.
2. Parse every anchor including full student prompt, title, difficulty, optional Apply and graph specifications, and identify mathematical/grade-level errors. Present only meaningful repair notes; DO NOT stop after proposing a plan or ask for the already-given green light to build.
3. Construct each vetted new family as 12 comparable, unique verified versions with exact answer, worked steps, blank graph, and completed key graph. Use the installed JSON schema and stable IDs; construct family and variant metadata for teacher-review drafts only.
4. Use canonical district Graph Tool for every Cartesian asset, preserve one asset delivery path, update provenance and the bounded whitelist only if required by actual code. No competing CSS or dynamic renderer.
5. Build/preserve Chapter 4a scope membership for all existing goals and new 4a.3 drafts; ensure consistency of live bank and scope, version fields, and reviewer/selector eligibility. Do not guess new lesson IDs. Check Quick Check consumer's 12-version and approved-only gates.
6. Run three passes: (i) classroom/evidence/difficulty/duplication/coverage; (ii) independent arithmetic, key, lines, points, sign, domain, parallel variants and all versions; (iii) actual MathJax/SVG/browser and print/PDF QA including blank vs answer graph. Run existing Chapter 3 and 4a.1/4a.2 regression suites, direct-approval and AI-export regression, and fail-on-stale-hash checks. Report exact counts and any limitations, never invented PASS.
7. Package exactly ONE valid local-only `curriculum_transfer/3` ZIP: `TRANSFER_MANIFEST.json` and `payload/<approved-root-alias>/<relative path>`, every `replace/delete` with exact expected SHA256 from the latest installed mirror, every `create` with verified nonexistent destination. Include tests and only necessary source files, no standalone component cards. Verify ZIP opens; parse manifest; all payloads accounted for; no private student data; no Git/Drive writes.
8. Give the teacher the ZIP link at TOP and BOTTOM with a compact factual summary and installation instruction. After applying, newly built families must be waiting under Needs approval for teacher decisions; not falsely marked ready.

## 8. Initial state/supersession cautions

- On 2026-12-12/13 mirror inspection, LG 4a.3 had NO authored families and NO assigned source lessons. The 4a.1/4a.2 banks had advanced through several direct approval and graph-correction transfers. The latest 4a.2 correction package `Algebra1_CH4A_LG42_Review4_Graphs_Corrections_20261212_GITHUB_TRANSFER.zip` was DELIVERED in the previous chat; its final installation on the teacher's Mac has NOT been confirmed here. Never assume installed merely because it exists as a downloaded ZIP. Verify the mirror immediately before any bank edit.
- As of the latest scope snapshot, LG 4a.1 reported 20 approved CORE + 5 optional Extensions; LG 4a.2 reported 15 approved CORE + 4 optional Extensions plus five corrected and one new unapproved review family. These figures are transient, not transfer preconditions or future truth. Direct clicks can change counts and SHA outside a ZIP.
- `source_lessons` for 4a.3 was an empty array in the observed Assessment Plan, even though the goal/DMs are defined. Do not add lesson mapping or promise teacher can select it as a current lesson without a separate plan decision.
- The earlier LG 4a.3 MathGPT *authoring prompt* exists in the previous chat. It is not the MathGPT question output. The next chat must use the actual separately attached `ALG1_LG4A3_MathGPT_Anchor_Questions.md` or whatever correctly named Markdown the teacher supplies.
- The current UI contract direct-approval clauses SUPERSEDE old handoffs and older AI Request document paragraphs about pending-installation tabs or requiring export for approval.

End. Work only on the LG 4a.3 assessment build and do not reopen settled UI/approval design decisions.
