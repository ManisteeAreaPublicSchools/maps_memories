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
