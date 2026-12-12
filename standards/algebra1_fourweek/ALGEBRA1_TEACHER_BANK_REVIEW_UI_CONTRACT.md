# Algebra 1 Four-Week — Teacher Bank Review UI Contract

Status: Teacher-approved standard, 2026-12-12.
Scope: Algebra 1 Four-Week Assessment Bank, Chapter 3 and Chapter 4a now; all new Assessment Learning Goals must use this contract. Future Practice review uses corresponding Practice levels without replacing its distinct purposes.

## Stable teacher interface

- Use the same review card controls and order in every Assessment Learning Goal: **Approve**, **Needs changes**, **Reject**, **Move to Practice**, and **Clear**.
- Keep **Approve at difficulty** below the decision row: Easy / Medium / Hard / Optional Extension. The source immutable family ID never changes when a teacher changes the reviewed tier.
- Keep **Changes / comments** beneath the decision and tier controls, with a reference to the selected numerical version and optional additional instructions. Do not put approval-policy paragraphs or generated provenance metadata on the card.
- Keep global filters and ordering: **Needs approval**, **Pending installation** (only when populated), **Approved**, **All / archive** (last). Preserve the teacher's manually chosen filter. An empty default queue must not obscure a populated queue.
- Place exactly ONE **+ Add Family** control at the **bottom of each assessment difficulty section**, including Optional Extensions. Do NOT put Add Family inside individual question/review cards. The tier-bottom control opens a teacher-authored family request for that goal/tier, included in AI export but never auto-approved.
- The review controls for all Assessment Goals are implemented by the same `banks/bank_v2.js` markup and one owned stylesheet, `banks/bank_v2.css`. Do not create one-off per-goal button variants, inline style patches, new CSS layers, or parallel event handlers. A change to controls requires explicit teacher direction and regression tests across Chapter 3 and 4a.
- The **Export AI Change Request ZIP** button is the same throughout, providing teacher decisions, new-family requests, current source snapshots and SHA-256 hashes, and explicit instructions to produce ONE curriculum_transfer/3 ZIP. The exported input is never itself an installation package.

## Final approval semantics

- The teacher's **Approve** is final for the reviewed question family at the selected tier; when the tier differs, **reclassification and approval are ONE atomic installation operation**. Do not move the question and then ask for a second approval. The export records `decision=approve` and `approved_difficulty`; the transfer makes the corresponding source category/difficulty and all installed approval and eligibility flags agree.
- **Needs changes** alone never approves a revised family. A new question or a materially rewritten question remains a draft for teacher review. A teacher may request minor numeric/visual corrections separately, but the AI does not invent approval on the teacher's behalf.
- **Reject** removes the question from future assessment selection, retaining its original question, variants, answers, solutions, provenance, and historical evidence. **Move to Practice** retires its assessment selection and creates a separate review-gated Practice draft where appropriate.
- Previously installed approvals are not re-exported as pending; a completed tier move is not an invitation for a second approval. Preserve pending browser feedback across source version updates.
- Never turn optional Extensions into normal Easy / Medium / Hard automatic selection. Test-only Multiple Choice remains separate.

## Review/transfer regression gate

- Run tests for all five decisions; tier changes and approval atomicity; tier-bottom Add Family only (none on cards); new-family export; non-duplicate pending queues; approval/archival and current-tier labels; source/variant ID invariance; optional Extensions selection exclusion; actual one-click browser ZIP and integrity hashes (including WebCrypto fallback) when the browser test environment permits.
- Compare transfer precondition SHA-256 against the **latest installed mirror bytes** of every replacement and fail closed on mismatch. Do not write GitHub or Drive automatically. Teacher installs the one local transfer and uses GitHub Desktop.
- Preserve all existing student Quick Check source maps, scans, teacher-reviewed evidence, grades, and last-eight calculation. A bank UI change is not authorization to modify them.
- Bank content rebuilds must **never redesign the teacher review UI**. UI changes require their own explicit approval and regression pass.

## Graph authority

- A student-facing line graph showing a full linear relationship must display the **line continuing across the plotting window with exit arrows**, not stop at two selected sample points as a misleading finite segment.
- Generate assessment graph images through the currently registered district Graph Tool in `memories/Tools/MANIFEST.json` (`tools.graph_tool`), not custom per-question SVG Cartesian renderers. Preserve point coordinates, grids and labels accurately and retain original printed question identities/historical evidence. The classroom viewer MUST use **static, pre-rendered and mathematically verified SVG graph assets** generated under the current registered district Graph Tool styling. Do not require runtime matplotlib/numpy merely to display a bank question. Keep one explicit static whitelist of vetted graph assets with bounded IDs, and remove obsolete competing dynamic plotting endpoints. Do not expose arbitrary file paths. The original question/variant/answer/solution source IDs remain immutable. If the source plotting tool is unavailable at build time, fail the graph build; do not silently ship blank images.
