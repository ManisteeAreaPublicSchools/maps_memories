# Algebra 1 Four-Week Assessment Bank — Review Workflow Fix Ledger

**Recorded:** 2026-12-12
**Status:** Current operational QA companion to `ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md` and `ALGEBRA1_ASSESSMENT_REVIEW_AI_REQUEST_CONTRACT.md`.
**Owner:** `maps_memories/standards/algebra1_fourweek/`.

## Purpose

This ledger is a durable checklist, not a chat recap. For every new Assessment Learning Goal and review-transfer implementation, re-read the *installed* bank, the teacher's latest exported review, the current Assessment Plan, and these standards, then verify every invariant below. Do not call a future build complete merely because the MathGPT anchors received 12 versions or the page renders.

## Known failure modes and permanent preventions

| Failure discovered | Required prevention | QA location |
|---|---|---|
| New MathGPT families duplicated old active families | Inventory existing approved/core/drafts/extensions and teacher decisions first; archive genuine duplicates while preserving originals, before adding new review families. | `ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md` and bank regression tests |
| Numeric versions repeatedly used 2 and 3 | Sample freely chosen nonzero coefficients from -10 through 10 excluding 0 when structurally valid; allow larger reasonable constants, check distributions; keep LG3.1 Easy exception. | numeric-variation math QA |
| Apply type appeared in Easy | New Apply Assessment questions belong only in Medium, Hard, optional Extensions; not a fourth difficulty. | quality and prompt standards |
| Per-card deployment/status paragraphs obscured questions | Put long policy in metadata/standards, not repeated cards. Keep essential actions visible. | browser rendering tests |
| Reclassified family retained visible Easy/Medium/Hard code from its source ID | **Never rename historical IDs.** Strip source-code prefix from teacher-visible heading, show *current* difficulty/category and stable descriptive title. Keep original IDs in DOM metadata, bank JSON, and exports. | `banks/tests/test_lg32_browser_review.cjs` |
| "Needs changes: move to med" remained even after the question was moved | Recognize completed simple tier changes based on installed classification; remove them from outstanding review requests, but never infer new approval. | `test_lg32_browser_review.cjs` and Chromium UI check |
| Installed approvals were mixed with new requests | Distinguish `Needs approval`, `Changes to export`, `Approved`, and `All / archive`; default to needs approval. Export only outstanding changes; installed approvals remain final without a second decision. | `test_assessment_flat_tiers.cjs`, `test_ch03_assessment_ai_request_contract.cjs` |
| Browser reviews were keyed only to one bank version | Preserve a stable local review-draft namespace and legacy fallback; compare installed metadata to pending edits instead of blindly re-seeding old approvals. | `test_lg32_browser_review.cjs` |
| Curriculum Transfer failed because the package used outdated existing-file SHA-256 preconditions | Fetch every destination file from the latest installed Google Drive mirror, compute exact source-file hashes for **all** replace entries, cross-check the entire manifest against those bytes, and fail package generation if any differ. Never use earlier uploaded test copies as authoritative. | transfer manifest preflight before ZIP release |
| Teacher could not tell which questions needed attention | Provide compact counts and one actionable status tag; archive and test-only MC stay outside the default queue. | Chromium interaction verification |

## Required next-bank preflight

1. Confirm exact current Learning Goal and Demonstrations from installed Assessment Plan; read the Curriculum Philosophy and latest amendments.
2. Read current Assessment Bank Quality Standard, bank-building progression standard, and MathGPT one-question-one-family template.
3. Inventory prior core, drafts, optional Extensions, archived IDs, existing approvals, and latest teacher review export; **do not rely on a past ZIP being installed**.
4. Run archive-first duplicate triage. Preserve good distinct approved questions and all historical source identities.
5. Author new questions and 12 comparable variants only when warranted, with numerical/domain/invariant and math checks. Apply only at Medium/Hard/Extension for new Assessment authoring.
6. Show **current** difficulty labels in teacher UI; never mutate family IDs or variant IDs for reclassification.
7. Run all current Chapter 3 Assessment browser and math tests. Test actual review interactions: approval pending vs installed; clear unresolved vs fulfilled moves; export requests; migration of local notes across bank versions; archive/reference access.
8. Ensure only still-unreviewed candidates require teacher approval. A teacher's **Approve** is final content approval; export/install deploys it rather than prompting for a second approval.
9. Verify Quick Check selection eligibility, printed source maps, answers, scans, and grades stay unchanged unless a separate explicitly approved task changes them.
10. Return exactly one verified `curriculum_transfer/3` ZIP with exact existing SHA-256 checks; **never write to GitHub automatically**. Before packaging, read the current mirror bytes of **every** `replace` destination, not cached/stale files. Check all existing-file SHA-256 preconditions in a single preflight and stop on any mismatch.

## This transfer (2026-12-12)

- **Scope:** Chapter 3 Assessment review UI and standards/tests only.
- **Displays:** descriptive title, current level, concise review status; old source-ID letters no longer shown as the title.
- **Review queue:** Needs approval / Changes to export / Approved / All and archive.
- **Metadata:** source IDs retained untouched; export schema remains `algebra1-fourweek-assessment-curation/1` with embedded `ai_request`.
- **Bank changes:** none. No new question, approval, family migration, source-map change, or grade change in this ZIP.
- **Validation:** Node regression tests + full locally mocked Chromium browser interaction; real student deployment not performed here.

## Corrected package preflight (December 12, 2026)

The first review-workflow transfer failed atomically on a stale browser-test hash. Additional preflight found outdated hashes for a second browser test and the Assessment Bank Quality Standard. The corrected transfer checks **all seven** replaced-file hashes against fresh Drive-mirrored bytes and merges the current Apply/AI-request contract forward. A SHA mismatch must fail safely, never bypass the installer safeguard.

## Nonempty review landing (December 12, 2026)

**Bug:** The review page opened `?chapter=3&goal=3.1` with a blank "Needs approval (0)" panel despite 24 installed approvals. This was a UI-default error, not missing assessment records.

**Required behavior in every future build:** Preserve explicit Learning Goal deep links. Whenever the user enters a Learning Goal, choose the first nonempty review state in this order: Needs approval, Changes to export, Approved, All / archive. Do not silently change a filter the user explicitly clicked within that goal. When opening Chapter 3 Assessment without a `goal` query parameter, choose the first goal with an unfinished review; otherwise keep the first goal and choose a nonempty review state. Never treat a zero-count filter as missing bank data.

**Regression requirement:** Test deep-link LG 3.1 (0 pending / 24 approved), LG 3.2 pending (6 drafts), default chapter entry, goal switching, explicitly selected zero-result filters, export counts, and immutable IDs. Preserve all bank/approval/grade/source-map bytes.

## Portable review-to-AI-to-install workflow (December 12, 2026)

**Teacher intent:** Click ONE export control, hand the resulting file to any AI
chat, receive ONE tested local-only Curriculum Transfer ZIP back, put it in the
normal transfer inbox, install once, and see applied review decisions. The
teacher does NOT repeatedly approve already-approved content.

**Root issue:** A plain review JSON contained useful `ai_request` guidance, but
an AI chat without the connected Drive mirror did not have the bank/HTML/source
bytes necessary for safe edits. Exporting decisions was mistakenly described as
publishing them, causing repeated approval and export confusion.

**Permanent behavior:** The Chapter 3 Assessment button exports a self-contained
`Algebra1_Ch03_Assessment_AI_Request.zip` containing the teacher's original JSON,
current bank/scope/plan/UI snapshots, source checksums, and explicit AI task and
installer instructions. The AI Request ZIP is NOT an installer ZIP. The recipient
AI must produce a separate `curriculum_transfer/3` ZIP with exact SHA-256 checks.
The teacher installs only the returned transfer. New approval decisions are
final; after installation the UI reads the installed bank, not old pending notes.

**UI:** Keep Needs approval prominent, Approved accessible, All / archive last.
Only show Pending installation (formerly Changes to export) if nonempty. The
exporter must not fabricate an action when there are no pending changes.

**Regression:** Generate and inspect an actual ZIP in Chromium; verify all six
source files and SHA-256, teacher decision/variant IDs and original bank/scope
version, output instructions and destination. Test empty queue and checksum
mismatch paths. Source data, approvals, IDs, source maps and grades remain intact.

## LG 3.3 repeat-number and pre-expanded-expression prevention (December 12, 2026)


## December 12 numeric-clarity amendment — distinguish the role of each number (CURRENT)

**Teacher classroom reason:** Avoid needlessly using the same numeric value in different roles within a single equation. For example, `4(x-6)+4=4` uses three different 4s (distribution multiplier, outside addition and right-hand result), so asking a student "How do we get rid of 4?" creates avoidable ambiguity. Replace the second or third value when authoring new variants whenever this does not change the targeted skill. The mathematical job is solving the equation; incidental numerical ambiguity is not productive difficulty.

- Apply to **newly authored and newly varied Algebra 1 equations** at Easy, Medium and Hard, particularly LG 3.3. Do not silently rewrite already printed, graded or approved historical questions. Preserve original source/variant IDs and math evidence.
- Use freely chosen nonzero coefficients from `-10..10` (excluding `0`), sampling the breadth of that range, and use appropriately larger constants when helpful. A **single equation** should usually use distinguishable numbers for the multiplier, additive constant and other-side constant. Do not put repeated numbers on the screen simply because the pseudorandom generator chose them.
- **Not a ban on repetition:** identical coefficients across both sides may be essential when the target is an identity, a contradiction, equivalent equations, a deliberate comparison, or a fixed geometry formula such as `P=2l+2w`. Preserve purposefully repeated mathematics. Signed opposites that are part of an equivalence are also legitimate.
- QA each of the **12** versions for visible numeric-token collisions in different roles and for correct mathematical structure, answers and worked steps. Reroll avoidable collisions without flattening away parentheses or distribution. Reject variants where automatic symbolic formatting turns `a(bx+c)` into a pre-expanded expression before students can demonstrate distribution.
- Review ambiguous reused numbers in the **student-facing** equation, not in the worked solution where values will naturally recur. Keep calculations fair and appropriate to ninth-grade Algebra 1.

**Anchor correction:** The MathGPT LG33-H03(b) was originally `7-2(3m-1)=9-6m`, which is another identity, not a contradiction. The new teacher-review draft corrects the right side to `10-6m`. All LG 3.3 drafts require teacher approval, including this repaired anchor. Earlier unapproved LG 3.3 core/optional Extension families were archived before adding the 26 distinct anchors; original historical questions, answers, solutions and IDs remain untouched.

## Offline Assessment AI export regression (December 12, 2026)

**Failure:** The deployed `Export AI Change Request ZIP` button stopped at `Offline AI ZIP writer or checksum support is unavailable.` The earlier browser smoke exercised the review UI but **did not click the actual export button**. The exporter depended on the separately loaded helper script and on browser `crypto.subtle`, neither of which was assured.

**Durable correction:** The Chapter 3 Assessment ZIP writer is packaged with its existing bank script and does not depend on an additional script URL. Integrity hashes still use SHA-256; where WebCrypto is unavailable, the code uses an independently verified offline SHA-256 fallback. **Never skip source hashes or weaken installer preconditions.**

**Required QA before every exporter release:** Open Assessment on the actual loopback HTTP origin, choose a teacher decision, click Export, capture the resulting ZIP, verify it opens and all source SHA-256 values match the bytes included. Repeat with WebCrypto disabled and with the legacy helper absent. Also verify empty exports are blocked and existing Approve/Needs changes state is not lost. A page render alone is not export QA.

## LG 3.3 final two approvals + bank page freshness (December 12, 2026)

**Teacher review source:** `Algebra1_Ch03_Assessment_AI_Request(1).zip` exported from installed `20261212-lg33-teacher-approved-24-two-hard-reclassifications-v2`. The entire request contains exactly two outstanding `keep_assessment` decisions with comments `move to hard`: `LG33-MATHGPT-M06` and `LG33-MATHGPT-M07`. Both had already been reclassified to Hard but left pending. Approve is a final teacher decision; this transfer activates both in the existing Hard pool, preserves all 12 exact original question/answer/solution/variant IDs each, and does not require a second approval. LG3.3 is now 22 teacher-approved core (7 Easy, 6 Medium, 9 Hard), 4 optional Extensions, and zero new core drafts awaiting approval. No grading or historical print/source-map work changed.

**Regression maintenance:** Updated the installed prior LG 3.3 teacher-review test from 20 approved / 2 pending to 22 approved / 0 pending, preserving its 312-variant coverage and historical ID checks. Other preexisting browser tests with brittle hardcoded old asset versions are a separate outstanding maintenance issue; do not mistake their old `?v=` assertions for live-browser failures.

**Refresh investigation:** The installed `Algebra1_FourWeek_Tool/app/server.py` already responds to whitelisted static HTML/JS/CSS/JSON with `Cache-Control: no-store`. Therefore the need for Shift-Command-R should not be blamed on an absent no-cache header. Existing browser tabs do not automatically execute new JavaScript after local file replacement. The assessment/practice bank viewer now checks the installed bank scope, its script, HTML and stylesheets upon window focus / return to a visible tab. It reloads only when a difference is detected. There is no periodic network polling. Initial activation of the updated viewer still requires a normal page reload in an already-open tab. Tests verify the source hash/ID/approval changes and the focus detection hook. Future UI edits should continue bumping the HTML asset `?v=` cache key as a separate defense.

## Chapter 4a.1 review1, shared teacher controls, canonical graph service (December 12, 2026)

Teacher AI Request `Algebra1_Ch4a_Assessment_AI_Request.zip` contains 17 `approve` decisions and 7 `needs_changes` decisions. Of the approvals, LG4A1-H04 and H06 are finally approved as optional Extensions, and LG4A1-M07 is finally approved at Hard: tier move and approval MUST be installed atomically. No second approval. Seven edited families remain unapproved review drafts after corrections; add one new, unapproved 12-variant Easy family on slope meaning in a context (`LG4A1-E08`). User asked for **+ Add Family** at the review card and in the currently open tier. New requests are captured in the portable AI ZIP; they are not automatically approved.

User's graph correction: full continuous lines with proper exit arrows, not finite segments between highlighted points. Current source `LG4A1-E03`, E04, M05, H05 must use registered `memories/Tools/MANIFEST.json -> tools.graph_tool`. Do not introduce a competing hand-coded Cartesian renderer. Local app server's restricted `/banks/assessment-graph.svg` route resolves the installed bank's graph parameters and delegates to `graph_tool.make_window_graph`; restart local app server once for the new route. If the canonical module is missing, fail instead of fabricating a graph. Original historical source family/variant IDs and original printed evidence untouched.

The permanent UI contract `ALGEBRA1_TEACHER_BANK_REVIEW_UI_CONTRACT.md` applies to Chapters 3 and 4a. Card controls: Approve / Needs changes / Reject / Move to Practice / Clear / + Add Family; selected difficulty is independent and included in final approval; same four filters and portable export; no redesign during future bank builds. Current math QA and portable export tests must pass; local Mac runtime deployment remains teacher-operated.


## Chapter 4a.2 — MathGPT replacement bank and original graph authority (December 12, 2026)

Teacher uploaded `ALG1_LG4A2_MathGPT_Anchor_Questions.md` with 24 complete mathematical anchors (7 Easy, 7 Medium, 7 Hard, 3 optional Extensions). Every unique good complete anchor becomes exactly one candidate Assessment family, retaining cohesive parts as one family. This teacher-directed rebuild archives the 17 previously approved active LG4a.2 core Assessment families, 8 old optional Extensions and 12 old MC teacher-review families as historical `diagnostic_only`, disabled for future selection, while retaining immutable original family/variant IDs, question text, answers, worked solutions and original approved status in archive metadata. Preexisting historical diagnostic records and all Practice families remain protected. ALL 24 new MathGPT families are unapproved review candidates, 12 distinct numerical versions each = 288, with authentic answers and worked solutions. No new family becomes Quick Check eligible without teacher approval.

Preserve the current universal teacher Assessment review interface: same chapter and goal navigation; Needs approval / Pending installation / Approved / All archive; same Approve, Needs changes, Reject, Move to Practice, Clear, + Add Family controls and difficulty selector; same one-file portable AI Request export. Do not change the UI merely while building 4a.2. Approve+selected difficulty remains final and atomic; Needs changes keeps mathematical revisions teacher-pending.

MathGPT E04 original spec used a point above the declared y-axis window and repeated slope and intercept numeral 2; corrected candidate V01 uses a readable window and slope 2 with intercept 1. The original MathGPT source text is preserved on the family. The LG4a.2 graph-bearing families E04, M02 and H06 render full continuous lines with exit arrows via the existing app's restricted `assessment-graph.svg` route and registered `memories/Tools/MANIFEST.json -> tools.graph_tool -> make_window_graph`; the canonical renderer is not replaced by an improvised SVG plotter. The graph route's strict family-ID whitelist extends only to these three new reviewed families. Negative LaTeX fractions in graph point parameters are parsed safely.

Regressions: independently audit all new family/variant categories, answer equations, context/point/table arithmetic, original past evidence identities, legitimate fractional slopes, 12 unique versions, H07 single-choice key, and graph input bounds; run the prior LG4a.1 approval/variation tests unchanged except the expected LG4a.2 active approved count, now zero. Validate one-click approval with selected tier and portable ZIP output in a real Chromium review session, including the offline source checksums. The browser test and graph render-route simulations use a Graph Tool test substitute; actual registered renderer must still be checked on the teacher's Mac. Exact transfer source hashes follow the current installed 4a.1 review transfer, which was observed in the Drive mirror on 2026-12-12 at 23:02 UTC. This transfer deliberately does not alter grading, M&E, Practice, Portfolio or historical source maps.

## 2026-12-12 — LG 4a.1 review 2: eliminate repeated controls, replace broken dynamic graph display (one clean implementation)

- Teacher explicitly removed `+ Add Family` from every question card. The single entry point now sits at the bottom of each Easy/Medium/Hard/Optional Extension section. Removed card button creation and its delegated event handler from the existing `banks/bank_v2.js`, not hidden via another CSS override.
- Shared Assessment review-control CSS is owned by existing `banks/bank_v2.css`, using the same `.bank-assessment-review` class across Chapter 3 and Chapter 4a. No extra per-question/per-chapter CSS patch layers or new competing style sheets.
- The dynamic `/banks/assessment-graph.svg` route was fragile: it required the Mac server Python to import matplotlib/numpy for EVERY graph request, and earlier tests used a fake graph tool rather than the actual runtime. Removed the dynamic route and obsolete helper after building 120 stable graph images. The existing safe STATIC whitelist serves bounded, checked SVG files for all reviewed graph families in LG 4a.1 and LG 4a.2 without runtime plotting dependencies. No invalid graph silently disappears through a mocked route.
- Imported review ZIP `Algebra1_Ch4a_Assessment_AI_Request(1).zip` and processed 8 teacher decisions: final approved E01, E08, H07, M02; revised but still pending H01, H05, M01, M05. Varied x-inputs across all versions of E01/H01/M01, preserved mathematical linearity/nonlinearity, and kept historic questions/IDs/grades/source maps untouched.
- The earlier bank UI contract was revised IN PLACE to reflect the new teacher instruction, replacing contradictory card-level Add Family/dynamic-graph language. This ledger describes work but is not a second implementation authority.


## 2026-12-12 — Chapter 4a.2 teacher review (4): implement exported corrections, stop repeat requests

- Export source `Algebra1_Ch4a_Assessment_AI_Request(4).zip` contains five `needs_changes` decisions and one new Easy-family request. These are correction/new-authoring requests, **not teacher approvals**.
- Graph labels correction is applied to **every one of the 12 versions** for `LG4A2-E04`, `LG4A2-M02`, `LG4A2-H06`: continuous mathematical line with exit arrows, point markers without coordinate text, unit grid, numbers on axes only at multiples of five. Update the 36 pre-generated SVG assets and their existing provenance ledger; never add a competing plotter or runtime endpoint. Visual PNG QA of E04, M02, and H06 and SVG hashes required.
- `LG4A2-E05` is reclassified Easy -> Hard as an **unapproved draft** because the teacher selected Needs Changes, not Approve. `LG4A2-M05` has 12 independently verified noninteger fractional slopes from two non-intercept points and remains pending teacher inspection.
- The `+ Add Family` teacher request ID `RQ-mxl150rg-54v7v6` is implemented as new `LG4A2-E08`, 12 distinct integer-slope two-point versions, one point not an intercept. The newly authored family is pending review and not Quick Check eligible.
- Browser request reconciliation MUST remove *exactly* a fulfilled family request when the installed new family carries the same stable request ID (`source_anchor_id` / `teacher_review.request_id`). No guessing by similar descriptions; unrelated requests stay. The prior Needs Changes note is resolved when its exact comment matches the source's `revision_implemented_pending_teacher_review` metadata at a newer installed version. The revised question then appears under Needs Approval, not as another AI task.
- Current 4a.2 installed-approval inventory before this transfer: **15 core + 4 optional Extensions** (earlier assistant reports of 16 core incorrectly counted the Hard family H02 after it moved into Extensions). These 19 approved families and LG4a.1's 20 approved core + 5 optional Extensions remain unchanged. No historical archive or printed Quick Check source map changes.
- Final QA: mathematical identity, graph window bounds, 12-version uniqueness, answers/worked solutions, exact binary SVG source SHA preconditions and provenance, responsive review-note reconciliation, schema-3 transfer integrity. No automatic GitHub/Drive writes.
