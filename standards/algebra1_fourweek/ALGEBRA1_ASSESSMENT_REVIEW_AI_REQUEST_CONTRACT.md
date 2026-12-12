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
