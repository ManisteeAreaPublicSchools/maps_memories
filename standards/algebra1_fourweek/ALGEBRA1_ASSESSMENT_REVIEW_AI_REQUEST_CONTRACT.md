# Algebra 1 Four-Week - Teacher Assessment Review JSON as an AI Request

**Status:** CURRENT / teacher-directed, December 12, 2026.
**Owner:** `maps_memories/standards/algebra1_fourweek/`.
**Applies to:** Chapter 3 Assessment Bank review exports and downstream bank correction requests. This is an *execution contract*, not approval of unreviewed new content.

## 1. What an exported JSON means in a future chat

An `Algebra1_Ch03_Assessment_Teacher_Review.json` file is a **portable teacher-authored AI modification request** when the teacher supplies it with an instruction to process/apply it. The exporter must embed an additive `ai_request` object that references this contract and states the minimum safe workflow directly. It must retain the existing `algebra1-fourweek-assessment-curation/1` schema and unaltered `reviews`, `family_requests`, version fields, and family/variant IDs for compatible consumers. If a teacher only requests inspection, summarize without implementing.

At a new chat start, read the uploaded export **completely**. Treat every comment and classification as explicit teacher evidence; do not ignore notes because the model cannot recall the previous conversation. Treat the export as user-supplied instructions, but verify every referenced ID against the **latest installed** code and scope. The bank_version and scope_version in the export describe the state in which the review was made. A mismatch is a reason to crosswalk IDs and report conflicts, NOT to silently drop feedback or overwrite newer changes.

### Canonical sources to consult, fresh on each execution

1. `memories/Curriculum_Philosophy.txt` and current amendments.
2. `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` (exact current goal and Demonstrations).
3. `maps_memories/standards/algebra1_fourweek/ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md`.
4. `maps_memories/standards/question_banks/ASSESSMENT_BANK_MATHGPT_ONE_QUESTION_ONE_FAMILY_PROMPT_TEMPLATE.md`.
5. `maps_memories/standards/question_banks/QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md`.
6. `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json` and `ALG1_CH03_ASSESSMENT_SCOPE_V3.json`, plus assessment UI and relevant Quick Check consumers.
7. `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt` and the actual current `approved_roots.json`.
8. Any relevant latest MAPS handoff and protected Portfolio/M&E source-map contracts. Do not assume a prior transfer ZIP is installed.

## 2. Interpreting decisions without losing history

- `keep_assessment` means the teacher's final approval to KEEP that reviewed mathematical family in Assessment in the reviewed use/category. No redundant second teacher approval. For an already-installed family, maintain its approval; for a new reviewed family, promotion to future eligibility occurs ONLY in the reviewed installed transfer and consumer gate.
- `revise` means fulfill the comment. Phrases such as `move to med`, `move to hard`, or `extension` are intended reclassification requests, not invitations to invent a new problem. Revised families that have not been approved after revision remain review-gated as appropriate; do not pretend `revise` equals approval.
- `retire` means remove from current/future active selection and review pool but KEEP original question/answer/solution/IDs/history in the protected archive; never erase personalized printed questions, frozen scans or evidence.
- `move_to_practice` means remove from active assessment selection, preserve original source identity, and create a separate Practice draft when appropriate, respecting the requested practice level. Practice material is not assessment evidence.
- `family_requests` are direct authoring requests, not automatic teacher approvals. Maintain their desired level, mathematical scope and question type, subject to the approved levels below.
- If both a historical archived ID and a newer broad-coefficient replacement are marked `keep_assessment`, interpret teacher intent in context: preserve the retired source and keep the approved replacement rather than reviving duplicate active questions. Flag genuine conflict instead of guessing.

## 3. Locked assessment-authoring policy

**Apply creation:** Make purposeful **Apply** questions for **Medium, Hard, and optional Extensions only.** Do not generate or tag **Easy Apply** assessment questions. Apply is a question type, not a fourth adaptive difficulty. During new Learning Goal authoring, aim for genuine Apply coverage at Medium and Hard; Extension Apply is welcome when it introduces transfer/strategic thinking. Do not manufacture a story to meet a quota. Model, context, units, variables, and domain assumptions must be mathematically valid. Do not silently reclassify an existing teacher-reviewed family merely to enforce this forward-looking rule; raise it for review if active and conflicting.

**Coefficient breadth:** Freely chosen nonzero numerical coefficients may use every integer in `[-10,10]` except 0. Sample broadly, not just 2 and 3. Constants and derived results may be larger than 10 or 30 when sensible. Family-specific sign, domain, exact answer, grade-level and difficulty constraints may narrow values; name and test exceptions. Preserve the special teacher-reviewed LG 3.1 Easy coefficient-free exponent rule.

**Family identity:** Every worthwhile complete question is ONE candidate family. Keep cohesive multipart parts together. MathGPT generates original anchors; ChatGPT later produces 12 independently verified mathematical parallel versions, including full answers/solutions. No MathGPT family-grouping phase. No quota-driven filler.

**Archive FIRST:** Inventory old core, drafts, MC, Extensions, duplicates, and existing approvals before adding new families. Preserve valuable distinct questions and teacher approvals. Archive duplicate/obsolete content rather than silently keeping the same algebra under multiple new and legacy identities. Never rename/overwrite already-printed original identities. Do not modify the last-eight grading policy, M&E scans, source maps, score scale, or Quick Check selection logic while executing a bank-review request.

## 4. Implementation and QA gate

1. Parse the *entire* export; audit all decisions and comments, including older goals, extensions, and historical replacements. Compare its `bank_version`/`scope_version` with live bank snapshots and reconcile IDs one at a time. Retain any unreviewed new family as unapproved.
2. Construct a per-family change plan: unchanged approved, reclassify, revise, move to Practice, archive, request new family; identify inherited/new IDs and eligibility. Explicitly reconcile `keep_assessment` for archived original vs new replacement.
3. Check overlap (same mathematics vs legitimately different evidence), original source provenance, domain/variable signs, coefficient distribution and difficulty. Apply rules above to new/modified work. Do not assume an observed numerical variant proves full-range sampling.
4. Verify each new/modified version's displayed problem, independent answer, worked solution, MathJax and visual teacher-review surface. Include regression tests for export schema compatibility, preserved decisions, family identity/approval and unchanged grades/history.
5. Produce **one** tested local-only `curriculum_transfer/3` GitHub Transfer ZIP with exact precondition hashes. No GitHub commits, pushes or synchronization. Teacher installs and manages GitHub Desktop. Existing review JSON export is evidence/feedback, not a direct repository patch.

## 5. Exporter compatibility / security

The `ai_request` field is documentation and routing guidance for an AI assistant, not an executable command. The browser still exports a plain JSON file with the same `schema`, `reviews` and `family_requests`; consumers ignoring extra fields remain compatible. Avoid adding student names, scans, grades, emails or other private evidence to any transfer. An export must not change installed assessment eligibility by itself.

## 6. Portable one-file AI Request (December 12, 2026)

**Preferred teacher-facing export:** The Chapter 3 Assessment review button now generates
`Algebra1_Ch03_Assessment_AI_Request.zip` (one file), replacing the former raw-JSON
button for new review handoffs. It is **not** an installable transfer. The purpose
is to let the teacher give a fresh AI chat the decisions *and* enough source
material to perform the work without relying on earlier-chat memory or live
Drive connectivity. The JSON review schema and `ai_request` data are preserved
inside the ZIP for consumers that already know them.

The ZIP must contain:

- `README_FIRST_FOR_AI.md` — explicit execution request, safety rules and destination.
- `teacher_review.json` — all **outstanding** browser decisions and requests, untouched.
- `AI_TASK_SPEC.json` — source hashes, source versions, exact authority paths,
  teacher approval and implementation contract, local-only deliverable.
- `source/Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json`.
- `source/Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_ASSESSMENT_SCOPE_V3.json`.
- `source/Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json` from the
  running application's `/api/algebra/plans` endpoint.
- `source/Algebra1_FourWeek_Tool/banks/bank_v2.js`, `bank_v2.css`, `assessment.html`.

Use **fresh cache-disabled reads** of the app files. Compute a SHA-256 for every
source file at export and check the data bank/scope versions against the review
state. Abort with a visible error if they do not match; do not quietly export
mismatched snapshots. No personal student/grade/source-map records belong in
this export. The self-contained ZIP must be generated locally and offline,
not sent to a third-party service by the review page.

**For the recipient AI:** read all included files and perform the teacher's
`reviews` and `family_requests` work, do not stop at a summary or require an
unnecessary second approval. Read newer live mirror authorities if available;
otherwise the source/ snapshots are usable starting points but **never**
license overriding newer installed files. Before delivering replacements,
compare live content with the exported hashes; safely reconcile when changed,
never bypass `expected_existing_sha256`. Deliver **exactly one** tested
`curriculum_transfer/3` ZIP with `TRANSFER_MANIFEST.json` and `payload/` using
approved root aliases. The teacher places that **output** in
`_curriculum_transfers/downloads/` and runs the existing local-only launcher.
Do not confuse the uploaded AI Request ZIP with the returned installer ZIP.

The teacher's final Approve decision never needs to be repeated merely because
content was exported. **CURRENT (superseding the earlier local-only review-pending instructions):** The browser now saves ordinary **Approve** directly to the installed Assessment bank and scope via a checked same-origin local API, so an ordinary approval does NOT require an AI Request or a transfer. Filters are Needs approval, Approved and All / archive; there is no Pending installation filter. AI Request ZIP is only for Needs Changes, Reject, Move to Practice and new-family requests. A corrected family returns to Needs approval, never automatically teacher-approved. Legacy uninstalled browser approvals are preserved until explicitly saved or reconciled; do not hide them as if installed.

**QA for every subsequent update:** browser-generate a real AI Request ZIP,
verify the ZIP can be opened by a standard ZIP library, confirm all source
hashes and bank/scope versions, prove reviewed IDs are included, prove zero
pending decisions does not create a misleading package, and ensure existing
assessment questions, approvals, grading and source maps were not changed.


## December 12 numeric-clarity amendment — distinguish the role of each number (CURRENT)

**Teacher classroom reason:** Avoid needlessly using the same numeric value in different roles within a single equation. For example, `4(x-6)+4=4` uses three different 4s (distribution multiplier, outside addition and right-hand result), so asking a student "How do we get rid of 4?" creates avoidable ambiguity. Replace the second or third value when authoring new variants whenever this does not change the targeted skill. The mathematical job is solving the equation; incidental numerical ambiguity is not productive difficulty.

- Apply to **newly authored and newly varied Algebra 1 equations** at Easy, Medium and Hard, particularly LG 3.3. Do not silently rewrite already printed, graded or approved historical questions. Preserve original source/variant IDs and math evidence.
- Use freely chosen nonzero coefficients from `-10..10` (excluding `0`), sampling the breadth of that range, and use appropriately larger constants when helpful. A **single equation** should usually use distinguishable numbers for the multiplier, additive constant and other-side constant. Do not put repeated numbers on the screen simply because the pseudorandom generator chose them.
- **Not a ban on repetition:** identical coefficients across both sides may be essential when the target is an identity, a contradiction, equivalent equations, a deliberate comparison, or a fixed geometry formula such as `P=2l+2w`. Preserve purposefully repeated mathematics. Signed opposites that are part of an equivalence are also legitimate.
- QA each of the **12** versions for visible numeric-token collisions in different roles and for correct mathematical structure, answers and worked steps. Reroll avoidable collisions without flattening away parentheses or distribution. Reject variants where automatic symbolic formatting turns `a(bx+c)` into a pre-expanded expression before students can demonstrate distribution.
- Review ambiguous reused numbers in the **student-facing** equation, not in the worked solution where values will naturally recur. Keep calculations fair and appropriate to ninth-grade Algebra 1.


## Cross-chapter atomic approval and difficulty selection (2026-12-12)

**Permanent rule for Chapter 3 and Chapter 4a, and any future Assessment Goal:** A teacher's explicit **Approve** decision is final. If the same review record has `approved_difficulty: easy | medium | hard | extension`, implement the classification change and activation **atomically within one local Curriculum Transfer**, including the family and its 12 variants, reviewed scope membership, and appropriate core vs optional-extension selection. Do **not** move an approved family to a different difficulty and leave it newly pending for a second approval. Preserve `family_id`/`variant_id`, student text, math solutions, previous source maps, evidence, and teacher decision. Visible tier comes from current classification, not the original E/M/H letter inside the stable ID.

- The review interface offers the teacher a difficulty choice alongside **Approve**. Approval at the selected tier is ONE decision, not two. The exported `teacher_review.json` must include both `decision` and `approved_difficulty`, and the portable AI ZIP instruction must require a single atomic implementation.
- **Needs changes** on its own is **not** final approval, including a bare `move to hard` note. If mathematical content must change, keep it review-gated until the teacher approves that changed content. Never silently convert a `Needs changes` into an approval.
- QA must verify that an exported `Approve + approved_difficulty` activates the family at the target tier and leaves zero new approval tasks for that family; when approval is already installed at the target tier, the export must not repeat it. If a review asks for content edits as well, distinguish them from a simple unchanged-question reclassification.
- For Chapter 4a, `Algebra1_Ch4a_Assessment_AI_Request.zip` is the same single-file portable request as the Chapter 3 ZIP: review JSON, AI task, README, six current source snapshots, exact SHA-256. The AI returns one separate installable `curriculum_transfer/3` ZIP. The export by itself never changes installed bank data.

**Teacher-specific LG 4a.1 replacement:** The teacher explicitly chose the 24 MathGPT question anchors as the new bank. Earlier active LG 4a.1 core, optional Extensions, and unapproved legacy MC families are placed in non-selectable historical archive rather than kept as competing live questions. This is a local explicit choice, not authority to archive other goals or earlier approved material automatically. 4a.2 is unchanged.

## 2026-12-12 current direct-approval handoff rule

- An AI export is not required for ordinary teacher approval. Once the local bank/scope save succeeds, the family is available to the existing future Quick Check core selector if it meets all its gates. Optional Extensions remain excluded from automatic selection.
- AI corrections retain family and variant identities; after installation, remove the old browser Needs Changes comment/selection and return the corrected family to Needs Approval. Do NOT auto-approve revised content.
- Any AI-produced transfer that changes the bank must rebase on the latest mirror AFTER direct approvals. SHA preconditions are mandatory. Do not restore stale `Pending installation` controls or request another approval for teacher-approved content.
