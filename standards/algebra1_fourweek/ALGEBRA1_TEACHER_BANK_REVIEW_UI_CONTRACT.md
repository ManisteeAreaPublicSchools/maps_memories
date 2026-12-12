# Algebra 1 Four-Week — Teacher Bank Review UI Contract

Status: Teacher-approved standard, 2026-12-12.
Scope: Algebra 1 Four-Week Assessment Bank, Chapter 3 and Chapter 4a now; all new Assessment Learning Goals must use this contract. Future Practice review uses corresponding Practice levels without replacing its distinct purposes.

## Stable teacher interface

- Use the same review card controls and order in every Assessment Learning Goal: **Approve**, **Needs changes**, **Reject**, **Move to Practice**, and **Clear**.
- Keep **Approve at difficulty** below the decision row: Easy / Medium / Hard / Optional Extension. The source immutable family ID never changes when a teacher changes the reviewed tier.
- Keep **Changes / comments** beneath the decision and tier controls, with a reference to the selected numerical version and optional additional instructions. Do not put approval-policy paragraphs or generated provenance metadata on the card.
- Keep global filters and ordering: **Needs approval**, **Approved**, **All / archive** (last). Preserve the teacher's manually chosen filter. An empty default queue must not obscure a populated queue.
- Place exactly ONE **+ Add Family** control at the **bottom of each assessment difficulty section**, including Optional Extensions. Do NOT put Add Family inside individual question/review cards. The tier-bottom control opens a teacher-authored family request for that goal/tier, included in AI export but never auto-approved.
- The review controls for all Assessment Goals are implemented by the same `banks/bank_v2.js` markup and one owned stylesheet, `banks/bank_v2.css`. Do not create one-off per-goal button variants, inline style patches, new CSS layers, or parallel event handlers. A change to controls requires explicit teacher direction and regression tests across Chapter 3 and 4a.
- The **Export AI Change Request ZIP** button is the same throughout, providing teacher decisions, new-family requests, current source snapshots and SHA-256 hashes, and explicit instructions to produce ONE curriculum_transfer/3 ZIP. The exported input is never itself an installation package. Export is for AI work, not ordinary approvals.

## Final approval semantics

- The teacher's **Approve** saves directly to the running local bank AND its matching assessment scope, immediately enabling complete approved core families for future personalized Quick Checks. Changing the tier and approving are one verified write. The UI must never display success based solely on browser localStorage; it must receive a successful response and re-read matching bank/scope versions. Optional Extensions remain outside automatic core selection. No separate export or transfer is required for an ordinary approval.
- **Needs changes** alone never approves a revised family. A new question or a materially rewritten question remains a draft for teacher review. A teacher may request minor numeric/visual corrections separately, but the AI does not invent approval on the teacher's behalf.
- **Reject** removes the question from future assessment selection, retaining its original question, variants, answers, solutions, provenance, and historical evidence. **Move to Practice** retires its assessment selection and creates a separate review-gated Practice draft where appropriate.
- Installed approvals are not re-exported. An old saved but unapplied approval/tier change must remain visible until it is actually saved, and must never be mislabeled Approved. Only **Needs changes**, Reject, Move to Practice, and new-family requests need the AI Request export. When the AI returns corrected content, its old decision/comment automatically clears and the revised question returns to **Needs approval**; the current-source revision identity prevents clearing a newly repeated request by mistake.
- Never turn optional Extensions into normal Easy / Medium / Hard automatic selection. Test-only Multiple Choice remains separate.

## Review/transfer regression gate

- Run tests for all five decisions; immediate bank/scope persistence, stale version rejection and rollback; tier changes and approval atomicity; tier-bottom Add Family only (none on cards); new-family export; non-duplicate pending queues; approval/archival and current-tier labels; source/variant ID invariance; optional Extensions selection exclusion; actual one-click browser ZIP and integrity hashes (including WebCrypto fallback) when the browser test environment permits.
- Compare transfer precondition SHA-256 against the **latest installed mirror bytes** of every replacement and fail closed on mismatch. Do not write GitHub or Drive automatically. Teacher installs the one local transfer and uses GitHub Desktop.
- Preserve all existing student Quick Check source maps, scans, teacher-reviewed evidence, grades, and last-eight calculation. A bank UI change is not authorization to modify them.
- Bank content rebuilds must **never redesign the teacher review UI**. UI changes require their own explicit approval and regression pass.

## Graph authority

- A student-facing line graph showing a full linear relationship must display the **line continuing across the plotting window with exit arrows**, not stop at two selected sample points as a misleading finite segment.
- Generate assessment graph images through the currently registered district Graph Tool in `memories/Tools/MANIFEST.json` (`tools.graph_tool`), not custom per-question SVG Cartesian renderers. Preserve point coordinates, grids and labels accurately and retain original printed question identities/historical evidence. The classroom viewer MUST use **static, pre-rendered and mathematically verified SVG graph assets** generated under the current registered district Graph Tool styling. Do not require runtime matplotlib/numpy merely to display a bank question. Keep one explicit static whitelist of vetted graph assets with bounded IDs, and remove obsolete competing dynamic plotting endpoints. Do not expose arbitrary file paths. The original question/variant/answer/solution source IDs remain immutable. If the source plotting tool is unavailable at build time, fail the graph build; do not silently ship blank images.

## 2026-12-12 — Teacher-confirmed direct approval operation (CURRENT, supersedes earlier pending-installation guidance)

- Exactly three review filters in Chapters 3 and 4a: Needs approval / Approved / All / archive. Do not reintroduce Pending installation or new CSS/button variations.
- Teacher clicks **Approve**, which sends only family ID, chapter, selected tier, selected version and current exact bank/scope SHA-256 via a same-origin loopback POST `/api/banks/approve`. The server revalidates an existing complete 12-version Assessment family, writes both installed bank and scope locally, and returns readback versions. A stale/missing/invalid save fails visibly; no false approval.
- No AI export for immediate approvals. The Export AI Change Request ZIP remains for Needs Changes, Reject, Move to Practice, and teacher-requested new families; after a corrected family is installed, clear prior browser notes but leave the revised question unapproved for fresh review.
- The existing `bank_v2.js` and `bank_v2.css` own the UI. One dedicated `app/fourweek_bank_approval.py` module owns the narrow local mutation and is routed by the installed server. Never add parallel client approval logic or styling.
- Preserve exact mathematical content, variant IDs, historical evidence, and all unrelated families. Regression-test the actual Quick Check consumer rule: `category=core`, `status=TEACHER_APPROVED`, `assessment_eligible=true`, per-variant approved eligibility, and sync any existing `difficulty_tier` with the teacher-selected difficulty. `fourweek_quickcheck._bank('3')` additionally requires a version string beginning `2026`.
- Caution: a later Curriculum Transfer based on the old bank must fail SHA preflight after a live approval. Generate future transfers using the current locally mirrored bank; never override a teacher's newly live approval with a stale package.
