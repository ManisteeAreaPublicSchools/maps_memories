# Algebra 1 Four-Week Practice — Direct Teacher Approval (2026-12-13)

**Teacher decision:** Practice Bank review shall match Assessment Bank's direct approval workflow. The previous browser-only review/export/import path caused unnecessary repeated approval. No second approval after teacher has approved content.

The Practice review toolbar uses **Needs approval**, **Approved**, **All / archive**. Each active Practice family offers **Approve**, **Needs changes**, **Reject**, and **Clear**, with **Approve at level** (Level 1, 2, 3, Explore, Extension) and optional comments. Move to Practice is Assessment-only and is not relevant to an already-Practice family. The same existing `bank_v2.js` and CSS own review controls.

**Approve:** same-origin local POST `/api/banks/practice-approve`. A dedicated method on `fourweek_bank_approval.py` validates family and all 12 or 20 variants, selected reference version, five Practice tiers, exact installed SHA-256, no archived/reactivated family, and all variants explicitly excluded from Assessment. Atomic local bank update changes Practice approval/tier metadata only; Assessment scope, Quick Checks, grades, scans, printed evidence, and original question/solution IDs are untouched. The browser reloads the bank and SHA readback before treating approval as saved. No second transfer or AI Request is required to approve.

**Needs changes/Reject/Add Family:** these are review requests, not hidden edits to the bank. Export through a single **Export AI Change Request ZIP**. Archived families stay read-only, and the `All / archive` tab lazily loads their cards when the archive section opens. Existing review notes use a stable localStorage namespace across bank versions.

**LG 3.1 migration:** the uploaded `Algebra1_Ch03_Practice_Teacher_Review(1).json` gave explicit final Approve decisions for all 27 new LG3.1 MathGPT families (7+7+7+3+3), 20 variants each, and no changes requested. These approvals are installed with this transfer. The prior 53 LG3.1 Practice families remain archived with exact original content, IDs and historical approvals. The 81 LG3.2/LG3.3 review entries from the upload are carried as nonapplied handoff notes for future builds and must NOT be auto-approved or discarded.

**Future LG3.2/3.3 Practice rebuilds:** use the same workflow and this approved viewer, local API and bank metadata; archive old families rather than deleting them; preserve already installed approvals; import any new teacher review from its exported JSON and treat one complete MathGPT anchor as one family. No per-goal redesign of the controls or duplicate approval stage.

**Installing:** put the single ZIP in `_curriculum_transfers/downloads/` and apply it with Curriculum Transfer — Local Only. Restart the Algebra 1 Four-Week app to load updated server endpoint; reload Practice Bank LG3.1 and verify Needs approval (0), Approved (27), All / archive (80). No GitHub or Google Drive writes by ChatGPT.
