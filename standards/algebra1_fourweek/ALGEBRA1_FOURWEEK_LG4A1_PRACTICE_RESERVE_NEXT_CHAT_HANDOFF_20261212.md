# Algebra 1 Four-Week - LG 4a.1 Practice-Reserved Versions 13-24 - Next Chat Handoff

**Prepared:** December 12, 2026 (America/Detroit)
**Status:** Planning and implementation handoff ONLY. This ZIP creates the handoff and prompt; it does NOT create LG 4a.1 new variants or change current banks.
**Teacher's next requested implementation:** Generate 12 additional, mathematically verified Practice-reserved versions (V13-V24) for every currently TEACHER_APPROVED LG 4a.1 Assessment family, including optional Extensions, and display all 24 in the teacher bank viewer. One tested `curriculum_transfer/3` ZIP. No GitHub writes.
**Handoff path:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_LG4A1_PRACTICE_RESERVE_NEXT_CHAT_HANDOFF_20261212.md`
**Companion prompt:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_LG4A1_PRACTICE_RESERVE_NEXT_CHAT_PROMPT_20261212.md`

## 1. Teacher-settled philosophy and limits - do NOT redesign

- The **Student Practice Builder** will eventually let students choose Learning Goal plus Level 1/2/3/Extension and receive **one scaffolded Practice Bank question FIRST and three distinct Assessment-derived questions** using the Practice-reserved V13-V24 at the selected level. Explore is a teacher-directed category. Student builder changes are a separate future task; DO NOT implement them during this variant expansion.
- Practice Bank content is particularly useful for interventions, class discussion, projection, targeted prerequisites, scaffolded multipart work, misconceptions, Explore and Extension. When useful, classroom projection can use about 3 Practice questions + 1 Assessment-derived Practice question, but no rigid global quota. Eight-question Quick Checks remain formative, independently completed and teacher-reviewed M&E evidence.
- Every complete question = ONE family; coherent multipart question parts stay together. Reuse the approved mathematical structure and create new parallel numbers/variables, not new families.
- **V01-V12** are the original approved **assessment** variants. Leave every byte of every variant record intact (IDs, question HTML, answers, worked solutions, graph refs, metadata). Continue using existing `variants` and assessment eligibility/Quick Check controls unchanged.
- **V13-V24** are twelve new separate Practice-only variants per approved Assessment family, under **`practice_variants`**, never appended to `variants`. Include unique IDs, real independently verified answers/solutions, `ordinal` 13-24, `assessment_eligible:false`, `practice_eligible:false` and clear reserve provenance. They are teacher-previewable but NOT yet published to the student builder. No need for a second teacher approval of the ORIGINAL approved family.
- Teacher viewer must present **Assessment 1-12 / Practice 13-24** and allow changing versions across the 12/13 boundary, showing exactly matching question and solution. Do not change other chapters' displays and do not let clicking Approve on a Practice preview send V13-V24 to the assessment approval backend.
- **Variable diversity:** change numerical values AND mathematical variable letters. Preferred `w, v, u, z, m, n, a, b, c, k, r`; avoid `t, s, f, e, g, i, l, o, h` as newly assigned lowercase math variables. Distinct variables for multiple-unknown structures. Standard coordinate axes x/y, explicitly required equation notation, units, conventional labels and original V01-V12 are not casually rewritten. The requested letter diversity should be noticeable throughout V13-V24, without sacrificing mathematical meaning. Use only meaningful transformations; do not merely rename a variable while repeating identical values.
- Do not touch M&E 0-5/N scoring, last-eight mastery, source maps, scans, student records, grades, difficulty selector, Quick Check print layout, student Practice Builder, unrelated banks, or historical evidence. No automatic GitHub or Drive writes. Output ONE tested local-only GitHub Transfer ZIP with exact SHA preconditions on replacements.

## 2. Current task's precise curriculum authority

**LG 4a.1:** `I can recognize, represent, and explain linear relationships using slope and starting value.`
**Source lessons:** 4a.1.1, 4a.1.2, 4a.1.3, 4a.1.4.
**Demonstrations of Mastery:**
1. Determine whether a relationship is linear using tables, graphs, and equations.
2. Calculate and interpret slope from graphs, tables, and two points.
3. Identify and interpret slope and starting value in linear relationships.
4. Connect and compare linear relationships across tables, graphs, and equations.

**Skills and Methods** (developmental inspiration, NOT new Assessment scope): read/plot ordered pairs; constant rates; rise/run; slope formula; positive/negative/zero/undefined slopes; slope and y-intercept from graphs/equations; proportional relationships; effect of slope and starting value on a graph. All remain within LG 4a.1 (recognizing/interpreting); routine new equation-writing goals belong to 4a.2.

## 3. Verified current mirror snapshot - recheck before actual edit

These reflect the mirror on this handoff's creation; teacher may install more transfers. Always fetch latest LIVE mirrored files and SHA-256 again, and reconcile rather than overwriting fresh teacher approvals:

| Canonical local path | Drive file ID | Verified SHA-256 at handoff |
|---|---|---|
| `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_FAMILY_SETS_V1.json` | `1j34BUOJKu3NIQCADNpid0_Toyjo88CGA` | `ad26c6ddbbb71828a3b16843c76573e02c8f346d3f8131fc000020537795f3da` |
| `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_ASSESSMENT_SCOPE_V1.json` | `1DIJ5Rg3hHlZeSToQK4L1YABhNS-i8npo` | `c8d0bb4eb2444be4a123764e1097334f9093e62868bb3ffa06bc9c5ca8b6d9d3` |
| `Algebra1_FourWeek_Tool/banks/bank_v2.js` | `1OrBOeXkU9qZjm5mMVQKAyaHGuepuVFsD` | `dd1644f21ea996256ef4b0741cb8e9dab8884913771d5dfd4437fe274c1271b6` |
| `Algebra1_FourWeek_Tool/banks/assessment.html` | `1X3hxtAyXqv1BRmiks-c0i8FBbIvdbFmE` | `da206fc14d7ec77fbc88fb41f8a4e4ac080d7db7c724fbc5502a025acc19259a` |
| `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json` | `1zVs-eBRfBl76FwuOe8O-RrcZcZBiFujW` | `ed95fa8f11c1177a1131d4374495790039ce15f865f2df72636b5ffa0b9d8a87` |
| `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` | `1axZj-oO8X2IJsU8J3xU7zPfM4ac5EdRS` | `e91f7a3bd435683fbdafc9dd0ffaa679c10432d808f4742aedf267d9093a04c6` |

Current LG 4a.1 Assessment bank version: `20261213-local-teacher-approval-010230324446Z`.
**25 fully teacher-approved LG 4a.1 families**: **20 core** (8 Easy, 6 Medium, 6 Hard) + **5 approved Extensions**. Each has exactly 12 original Assessment variants, giving 300 V01-V12 records. Goal: add **300 new V13-V24**, resulting in 600 combined teacher-visible variants across these approved families.

**Core IDs (20):**
- Easy: `LG4A1-E01`, `E02`, `E03`, `E04`, `E05`, `E06`, `E07`, `E08`.
- Medium (current status overrides name): `LG4A1-M01`, `M02`, `M03`, `M04`, `M05`, `M06`.
- Hard (current status overrides name): `LG4A1-M07`, `LG4A1-H01`, `H02`, `H03`, `H05`, `H07`.

**Extensions (5):** `LG4A1-H04`, `LG4A1-H06`, `LG4A1-X01`, `LG4A1-X02`, `LG4A1-X03`.
**Warning:** Historical family IDs may contain `H` or `M` even after a teacher-approved difficulty reclassification; preserve those IDs, classify by CURRENT metadata, and never silently demote or reapprove. Exclude archived/draft/unapproved Practice families and all LG 4a.2/4a.3/5a contents.

### LG 4a.1 families needing graphical artwork

- `LG4A1-E03` - Direction of Change from a Graph (line through specified points).
- `LG4A1-E04` - Slope Sign from a Coordinate Graph.
- `LG4A1-M05` - Slope from a Graph with a Fractional Rate.
- `LG4A1-H05` - Identify the Matching Graph (four graph choices vs table).

Current V01-V12 use pre-rendered SVG paths such as `/banks/assets/review_graphs/LG4A1-E03-V01.svg`, generated using the REGISTERED district tool `tools.graph_tool.make_window_graph` discoverable via `memories/Tools/MANIFEST.json`. For new numeric variations, generate accurate **new static SVG** graph files and include them in the transfer under `Algebra1_FourWeek_Tool/banks/assets/review_graphs/`. Never point a changed-numbers Practice question to an old graph. For four-choice items, preserve plausible distractors and exactly ONE correct graph per variant; verify the table, graph points, axes, labels, slope, intercept, answer key, and teacher worked solution independently. Keep complete lines and continuation arrows where appropriate; use readable coordinate scales, static print-safe assets and no browser-runtime graph plotting. Retain all original V01-V12 graph files and references.

### Existing Chapter 3 implementation to reuse, not redesign

The installed Chapter 3 bank now has Practice reserve `practice_variants` with 12 records per approved family for **LG 3.1 (24 families), LG 3.2 (28 families), LG 3.3 (26 families)**. Each has original `variants` 12 + reserved 12. The viewer in `bank_v2.js` uses `hasLG31TeacherPracticeReserve(f)`, `teacherPreviewVariants(f)` and a 24-version Assessment/Practice selector. The helper is **currently restricted to Chapter 3**, despite the legacy `LG31` function name. Generalize narrowly for LG 4a.1 in Assessment mode, without breaking Chapter 3 behavior; the approval API must continue referencing ONLY original assessment variants. Reuse the existing CSS styling; adjust the current page asset query version only if needed for reliable cache refresh. The student Practice Builder is unchanged.

## 4. Implementation contract for NEXT CHAT

1. **Fresh deep dive:** Completely read current Curriculum Philosophy AND amendments, Four-Week task/master handoff, installed Assessment Plans and Demonstrations/Skills & Methods, current Assessment/Practice Bank standards, question QA standard, the Practice-Builder 1+3 variant policy and variable diversity amendment, `curriculum_transfer/3`, current Bank JSON/scope, reviewer UI/CSS, graph renderer/asset consumers, all Quick Check selection/approval paths, and the live Student Portfolio Visual Contract (https://chatgpt.com/space/page_05349ad9e64c8191af409c5245797487). Read current relevant installed files from the connected Drive mirror, not stale handoff snapshots. Capture SHA-256.
2. Confirm every currently approved LG 4a.1 family and original 12 variants, including teacher-approved tier reclassifications; derive count dynamically. This handoff expected 25 total, but the freshest live mirror is authoritative.
3. Build V13-V24 for each approved core and Extension. Mathematically change numerical structure and preferably variable letters across versions without invalidating tables, graphs, proportion, starting value, slope interpretation, sign, units, matching uniqueness or contextual realism. Each complete multipart task is one family. All variants have meaningful parallel difficulty, verified answers and worked solutions.
4. For graph-containing families, use the registered district graph tool; create and include matching new SVG assets with distinct paths and legible teacher/student print output. Verify image paths in produced HTML and available assets in installer.
5. Store extra variants separately as `practice_variants` following the exact current Chapter 3 reserve schema; verify `ordinal=13..24`, immutable unique IDs, `assessment_eligible:false`, `practice_eligible:false`, not-yet-published provenance. NEVER append V13-V24 to `variants` or introduce new assessment eligibility.
6. Extend Assessment teacher viewer only to show the 24 LG 4a.1 versions; use existing 1-12/13-24 tabs and working arrows. Verify answer/solution swap and test transitions 12->13, 13->12, 24->1; preserve LG 3.1/3.2/3.3 and unrelated chapters, review filters, final Approve, local rollback, source-map safety.
7. **Three-pass QA:** content variety, mathematical validity based on actual rendered question expressions and independently recomputed answers, then visual/browser/MathJax/graph and integration regression. Sample print/pdf where relevant. Catch equivalent duplicates across variants and accidental omission of parts. State truthfully what was and was not tested.
8. Package exactly one installable `curriculum_transfer/3` GitHub Transfer ZIP with manifest, proper root aliases, exact live SHA preconditions for all replacements, all new graph files/tests/provenance, and no private student data. Inspect ZIP contents and precondition hashes. Do not modify the connected Drive mirror or GitHub; teacher applies locally. No separate component links.
9. Stop at LG 4a.1; do NOT proceed to 4a.2 or Practice Builder rebuild unless separately requested. Report counts and any issues corrected. Keep teacher review final; no redundant approval round.

**IMPORTANT recent lesson:** When first expanded LG 3.1, versions 13-24 were stored correctly but the teacher only saw 12; a follow-up viewer repair was necessary. Build the teacher's 24-version preview as part of LG 4a.1 initially, not as an afterthought.

## 5. Canonical standards to read next chat

- `memories/Curriculum_Philosophy.txt` and all current amendments.
- `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BANKS_ME_PORTFOLIO_MASTER_HANDOFF_20261212.md` and its full prior task list.
- `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_PRACTICE_BUILDER_VARIANT_POLICY_20261212.md`.
- `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_PRACTICE_VARIANT_VARIABLES_20261212.md`.
- `maps_memories/standards/algebra1_fourweek/ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md`.
- `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md`.
- `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json`.
- `Algebra1_FourWeek_Tool/banks/data/ALG1_CH4A_FAMILY_SETS_V1.json` and `ALG1_CH4A_ASSESSMENT_SCOPE_V1.json`.
- `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json` (existing reserve example).
- `Algebra1_FourWeek_Tool/banks/bank_v2.js`, `bank_v2.css`, `assessment.html`, and installed Quick Check/approval consumers.
- `memories/Tools/MANIFEST.json` for registered graph tool; existing `banks/assets/review_graphs/`.
- Current live Student Portfolio Visual Contract: https://chatgpt.com/space/page_05349ad9e64c8191af409c5245797487 (read for no-regression context; do not edit it).
- `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt` (schema 3).

## 6. Recovered LG 5a.2 curriculum wording - separate from LG 4a.1 task

The teacher's pasted curriculum summary ended at LG 5a.1 and was missing LG 5a.2. **LG 5a.2 is NOT lost from the installed sources**: confirmed verbatim against current `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` and `ALG1_CH5A_ASSESSMENT_SCOPE_V1.json`. The installed 5a.2 Assessment Bank is also intact: 21 teacher-approved core families (7 Easy / 7 Medium / 7 Hard) plus 3 teacher-approved optional Extensions, as of handoff.

### LG 5a.2 - I can use function notation to evaluate functions and find inputs that produce a given output using equations, tables, and graphs.

**Demonstrations of Mastery (4)**
1. Evaluate linear and nonlinear functions from equations using function notation.
2. Evaluate functions from tables and graphs.
3. Solve f(x) = b algebraically for linear functions.
4. Find inputs that produce a specified output from linear or nonlinear tables and graphs, including zero, one, or multiple solutions.

**Skills and Methods for the Practice Bank (9)**
- Interpret f(x) as an output for a given input.
- Substitute positive, negative, and zero input values.
- Evaluate expressions using order of operations.
- Read function values from tables and graphs.
- Distinguish f(a) from solving f(x) = a.
- Use inverse operations to solve linear function equations.
- Find all inputs that correspond to a given output.
- Interpret function values in real-world situations.
- Check solutions using equations, tables, and graphs.

This recovered reference is contextual only. Do NOT rebuild or edit LG 5a.2 as part of the requested 4a.1 variant task.

## 7. Single authoritative next-chat request

The complete copy-ready next-chat prompt lives in the companion file named at the top of this handoff. It explicitly tells the next chat to execute LG 4a.1 V13-24 with live source, graph QA and a single transfer ZIP, without asking the teacher to repeat settled decisions.
