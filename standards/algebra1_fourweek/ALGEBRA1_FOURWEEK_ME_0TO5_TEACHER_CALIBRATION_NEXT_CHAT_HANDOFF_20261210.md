# Algebra 1 Four-Week M&E — 0–5 + N Process Rubric and Clean Regrade Pilot

**Dec 10, 2026 — Next-chat implementation handoff — NEW teacher decision; supersedes prior G/Y/R/N-only grading instructions for this pilot.**

## 1. Goal — tightly scoped

The teacher wants to try a teacher-calibrated **numeric 0–5 plus N** scoring process instead of relying on the inconsistent AI G/Y/R judgments. Adapt the **existing** Algebra 1 Four-Week Mastery & Evidence (M&E) tool for this experiment, make the new process-based rubric visible and usable during review, and provide a **surgical way to remove ONLY the two identified recent scan-grading assessments** so the same original papers can be rescanned and graded afresh. The teacher expressly accepts losing those two existing grading records. Do **not** reset the entire pilot, delete unrelated evidence, or automatically touch Google Drive or GitHub.

**Current task in the new chat:** Implement and test the minimum practical numeric scoring + rubric + exact-two-record cleanup in M&E. Return one `curriculum_transfer/3` GitHub Transfer ZIP. Do not expand into OCR fixes, the Modified Lesson Builder, question-bank rebuilding, Quick Check difficulty logic, unrelated reporting, or permanent AI training infrastructure.

**Status of this handoff:** documentation only. No app code or private grade data was changed or deleted by creating this handoff. A new chat must inspect the latest installed mirror first.

## 2. Locked 0–5 + N process-based rubric (approved wording)

**5 — Did they demonstrate the entire targeted skill?**
Uses an appropriate method, carries it through successfully, and demonstrates the targeted skill. **A minor arithmetic slip is acceptable when the mathematical process is clearly correct.**

**4 — Did they complete most of the process correctly?**
Uses an appropriate method and completes most of the process correctly, but makes a meaningful error or leaves an important part unfinished.

**3 — Did they complete a meaningful step correctly?**
Uses a reasonable approach and completes at least one meaningful mathematical step correctly, but does not successfully carry the process through.

**2 — Did they take a useful step?**
Attempts a reasonable approach and takes a useful step toward solving the problem, but makes an error that prevents meaningful correct progress.

**1 — Did the student attempt something reasonable?**
Identifies or begins a relevant approach but does not complete a meaningful mathematical step.

**0 — Did the response demonstrate no relevant understanding?**
Provides an unrelated response or work that demonstrates no relevant mathematical understanding of the task.

**N — Was there no assessable response?**
Blank, missing, or unreadable response. **N is not zero**, is excluded from the numerical denominator, and the teacher may choose N when appropriate. A clearly visible but irrelevant answer is 0, not N.

### Interpretation and scoring safeguards

- **Score demonstrated work**, never infer an unwritten correct step. Transcribe what is actually on the page *before* comparing it with the printed correct answer. A mathematically correct model solution is not evidence that the student wrote it.
- An isolated arithmetic slip can still earn **5**, but a conceptual error or consequential method error should not be waved away as a minor slip.
- A correct final answer without shown work can earn **5** if the question does not require work, explanation, or a particular representation.
- Grade graph, table, explanatory, and conceptual tasks on their relevant *meaningful steps*, not solely algebraic manipulations.
- Don't subtract for the same propagated mistake repeatedly within a question. `3` requires at least one genuinely correct, meaningful mathematical step; `2` may include an attempted useful step that goes wrong.
- Treat the values as **proficiency scores**, not mechanically as a percentage test grade: `4` signifies mostly successful work; it need not mean a student has only 80% understanding. The teacher purposely rejected 4.5 to keep the rubric manageable.
- Keep scoring per printed item; for eight scored questions the maximum is 40, but N means the count of scored questions varies. Do not silently turn N into 0 or a low grade.

## 3. Why the experiment is necessary

Recent grading of the same personalized Quick Check scan was compared across the prior M&E AI grading, an independent ChatGPT fresh chat, and Claude. In a 69-student / 552-question comparison, ChatGPT and Claude agreed on **443 (80.3%)**, disagreed on **109 (19.7%)**, and part-credit/transcription errors were found. Direct comparison: Claude assigned a lower scored rating on 73, higher on 31, and 5 involved N versus a scored rating. A targeted handful of disagreements favored Claude, but these are NOT statistically representative accuracy claims. Neither is reliable enough as an automatically approved authority.

**Instructional decision:** Teacher will grade independently and compare their judgments to AI, with a straightforward process rubric that models can be calibrated to. This is a test of consistency and fidelity, NOT a claim that an AI has been permanently trained or that its historical G/Y/R/N grades are correct.

The AI Request from the source-linking repair already includes the scanned PDF plus `PRINTED_QUICKCHECK_SOURCE.json` (all personalized original prompts/numbers/answers/worked solutions) and `grading_context.json`. It **does not** include a separate clean printable original PDF. The exact saved run/source-map hash must be verified; printed code auto-OCR remains unreliable on some copier scans, and teachers may have selected a run manually. Do not change that workflow as part of this numeric pilot.

## 4. EXACTLY two approved assessments authorized for removal

Validated by reading current private M&E approved records in the teacher's connected Google Drive mirror. The teacher explicitly authorizes clearing these two from **active M&E** (and permits losing their prior grading history):

1. **December 8 Quick Check scan**
   - Assessment: `ALG1-ME-20261210-fa8c25ef99364952`
   - Approved record: `Algebra1_FourWeek_Portfolio/Mastery_Evidence/assessments/ALG1-ME-20261210-fa8c25ef99364952.json`
   - Source scan filename: `quickcheck_20261208151731437.pdf`
   - Source fingerprint: `d5d18202d5f3ad71521e3b4ce6ccb5c2cfc431b620b7410191c49151bbe7d278`
   - Latest approved revision at inspection: **2**, **71** student packets / **568** questions.
2. **December 9 Quick Check scan**
   - Assessment: `ALG1-ME-20261209-923b8835dfcc4f19`
   - Approved record: `Algebra1_FourWeek_Portfolio/Mastery_Evidence/assessments/ALG1-ME-20261209-923b8835dfcc4f19.json`
   - Source scan filename: `qc_20261209151724627.pdf`
   - Source fingerprint: `b27fc35e5ec085ab67f1cc02fd9622d1eaee8299ad230ef9d0b6f00d5f53954a`
   - Latest approved revision at inspection: **1**, **69** student packets / **552** questions.

**Never infer the target by only `last two` or approval timestamp.** The new chat must re-read these exact files and verify the assessment ID and source fingerprint, including whether a newer revision exists, before acting. There are at least SIX other approved assessments in the folder; preserve ALL of them. The new ChatGPT/Claude return ZIPs are *not* extra approved assessments to count/remove.

**Safe deletion scope:** remove these two assessment identities from active `assessments`, their matching M&E `revisions` and `returns`, and any source-fingerprint-matched M&E request/pending references that would make the same scans classify as duplicates/corrections. Avoid orphaned or double-counted evidence. Make it an explicit, precisely scoped local maintenance action or UI flow (with verification/preflight and exact affected IDs), not the broad `reset_pilot_evidence()` endpoint. If a safety snapshot is cheap, make one, but do not impose lengthy recovery work—the teacher accepts losing these two records. **Do not delete** original printed Quick Check runs/source maps, assessment-bank data, student roster/contact, PDFs stored outside M&E, or other assessments. Do not delete private records through the Google Drive API; the teacher's local app/runtime owns this operation after they install the transfer and invoke the action.

**Acceptance:** afterward the active M&E assessment register and Python mastery projection omit these two assessments, all other approved records/grades remain identical, and rescanning the same papers produces **new** assessment evidence rather than an accidental third or fourth duplicate. Record exactly what was cleared and what was preserved.

## 5. Workflow to implement/test with the new rubric

The teacher plans to **scan the original unmarked student papers BEFORE manually grading them**. Then:

1. Upload the same original scan into M&E, linking the correct saved printed Quick Check source map and personalized answers. Do not use a filename/date guess if code recognition fails.
2. Teacher assigns **0, 1, 2, 3, 4, 5, or N** to each printed question. Show the approved question-level rubric near the buttons/selector. Prefer a quick keyboard-friendly review similar to the current single-question controls. Keep teacher authority and editable scores absolute; no compulsory flagged-question workflow.
3. Allow teacher scores to be recorded **independently** from the AI scoring so an AI recommendation does not anchor the teacher. Ideally capture the teacher's initial blind judgment before revealing model scores. If a full blind UI is too large for this focused build, implement a straightforward teacher-only numeric review mode that can be compared to separately generated AI recommendations.
4. Keep request/return personalized source-map and scan identities unchanged. When adding numeric AI return support, adapt the schema with explicit versioning and strict `0..5 | "N"` validation; retain backward-compatible import/display of historical G/Y/R/N records **without silently translating them**. If full numeric return transport is beyond the smallest safe patch, make teacher-entry usable first and identify the exact remaining transport gap.
5. For evaluation, compare teacher scores against each AI score by the same `(printed run, student packet, printed question)` identity: exact-match %, within-one-point %, signed mean point difference (AI minus teacher), distribution/confusion matrix, N disagreement count, and a short disagreement-review queue with original scan + prompt + answer. No student-private data in repo artifacts or ZIP transfer.
6. Initial teacher calibration: hand-score roughly **20–24 varied responses**, use ~12 as *exemplars* for that run and hold ~12 back as a **blind test**; on future runs start with ~8–12 representative examples if that proves worthwhile. Examples given to the AI are calibration context for that request, not persistent model training. Do NOT claim permanent training or a reliable accuracy gain without measuring the held-out set. A full exemplar library is **future work**, not part of the narrow next-chat code change.
7. Teacher review/approval must remain in charge; AI never writes grades without teacher confirmation. Corrected return for the same assessment must never create duplicate approved evidence.

## 6. Legacy mastery compatibility — one explicitly UNSETTLED issue

Current established M&E mastery is **Python-owned**, rolling **latest EIGHT** eligible **G/Y/R** question judgments per learning goal, weighted `G=100, Y=60, R=0`; `N` excluded. Status additionally requires evidence from three distinct assessments. This system was verified and should not be casually rewritten. Current Quick Check difficulty progression (Green advances, Yellow and Red descend by one, capped) is separate.

**The user has NOT yet chosen how 0–5 maps to rolling mastery or difficulty changes.** Therefore the next build should put 0–5 + N into a **clearly identified numeric pilot / teacher-scoring lane** that does NOT silently convert `5/4/3/2/1/0` into G/Y/R/N, overwrite historical G/Y/R records, create 0 scores for blanks, or change current G/Y/R mastery or difficulty selectors. Preserve existing mastery evidence and historical projections. After teacher testing, discuss only the numeric-to-mastery integration decision; do not invent one. This is a temporary compatibility boundary, NOT a decision to abandon the new scale.

## 7. Existing code and data to inspect in the *live mirror* first

- `Algebra1_FourWeek_Tool/app/fourweek_me.py`: request creation, `review_return`, `_classify`, `approve_return`, `revise_approved`, private assessment/revisions/returns, existing broad pilot-reset code; add safe targeted cleanup and numeric review support without breaking legacy.
- `Algebra1_FourWeek_Tool/portfolio/fourweek_me.js` and CSS: present scan intake, source-map selector/warning, `G/Y/R/N` teacher review, corrections and review navigation. Integrate rubric near grading controls; avoid a different app.
- `Algebra1_FourWeek_Tool/app/server.py`: existing M&E endpoints and known JSON contracts.
- `Algebra1_FourWeek_Tool/app/fourweek_me_mastery.py` and Quick Check difficulty selector: READ/REGRESSION ONLY; leave behavior unchanged.
- `Algebra1_FourWeek_Tool/app/fourweek_quickcheck.py`, private Portfolio `quickchecks/runs`: retain frozen personalized questions, packet code, correct answer/solution; source-run linkage already repaired but scanned footer OCR may fail.
- Private `Algebra1_FourWeek_Portfolio/Mastery_Evidence` data: inspect only to verify the **two** assessment IDs, revisions, and content hashes. Never put student identifiers, scans, graded questions, or names into a repo/transfer package.
- Existing tests `app/test_fourweek_me.py`, `app/test_fourweek_source_link.py`, `app/test_fourweek_scan_match.py`, `app/test_fourweek_quickcheck.py`; account for whichever are actually present in the installed mirror.
- `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_ME_SCAN_GRADING_RELIABILITY_NEXT_CHAT_HANDOFF_20261210.md`: earlier handoff, now superseded on scoring by THIS rubric and cleanup decision. Preserve other safeguards.
- `memories/Tools/CURRICULUM_TRANSFER_CONTRACT.txt` and actual `_curriculum_transfers/approved_roots.json`. `Algebra1_FourWeek_Tool` is a direct sibling of `algebra` in the workspace. **Correct transfer alias for app code: `algebra1_fourweek_tool`, with paths `app/...` and `portfolio/...`; never `algebra/Algebra1_FourWeek_Tool/...`.** For this handoff document the alias is `maps_memories`, path `standards/algebra1_fourweek/...`.

No GitHub/Drive writes. Return ONE tested `curriculum_transfer/3` GitHub Transfer ZIP, linked at the very top and very bottom of the final answer. Existing-file replacements must use verified current SHA-256; new files use `create`. No extra component cards.

## 8. Tests and completion criteria

- All seven teacher scores 0..5,N selectable, saved and reopen unchanged, with rubric text faithful to Section 2; 5 can tolerate clearly isolated arithmetic slips; N blank is excluded; irrelevant work is 0.
- One correctly completed question without mandated working earns 5. Distinct 2,3,4 scores survive validation and round trip.
- Old G/Y/R/N records and existing correction reviews still load; numeric pilot results cannot accidentally feed old mastery mapping.
- Two synthetic approved IDs removed via targeted local action, others preserved, no duplicate evidence, old source run/answer key still present; hard reject wrong ID/source fingerprint or broad cleanup.
- Same original scan after targeted cleanup reimports as new, not correction; private source map intact, eight personalized questions remain linked.
- Teacher-only ratings can be recorded without AI and are kept separate for later blind comparison. Only teacher approval can make evidence authoritative.
- Current rolling-eight mastery, course reports, bank content, Quick Check selection, PDF generation and contact workflows pass unchanged regression checks.
- Scripts/tests run in container using **synthetic student data only**; installer path & manifest validated. Distinguish synthetic tests from untested Mac physical scan steps.

## 9. Next chat prompt

Read the companion file `ALGEBRA1_FOURWEEK_ME_0TO5_TEACHER_CALIBRATION_NEW_CHAT_PROMPT_20261210.md` in this directory. Do the focused build in that chat, not a fresh philosophical debate.
