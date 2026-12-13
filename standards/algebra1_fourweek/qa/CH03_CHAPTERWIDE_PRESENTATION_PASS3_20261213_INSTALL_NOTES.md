# Chapter 3 Pass 3 — Installation and QA (2026-12-13)

Transfer: curriculum_transfer/3. Run the usual local-only Curriculum Transfer launcher from `_curriculum_transfers/downloads/`. The four REPLACE entries require exact pre-install SHA-256 checks and create backups. No files are written to GitHub or Drive by the assistant.

## What changed
- Assessment Bank defaults every difficulty accordion to closed; closed optional sections remain closed. Manual expansion within a learning goal survives review-filter redraw.
- Assessment Plans default the existing Demonstrations of Mastery and Lessons accordions to closed, and add a third closed dropdown **Skills and Methods for the Practice Bank** beneath the two. The list comes from `fourweek_assessment_plans.json`, with no new curriculum data or approvals.
- Print remains content-complete by temporarily opening all panels, then restoring on-screen state.

## Preserved
All assessment/practice data, bank and variant IDs, correct answers, grades, teacher approvals, Quick Check eligibility, personalized source maps, historical records, Launch, Notes, EX/YTI, Warm-Up and Smarty Pants sources remain untouched.

## QA
Compiled JavaScript syntax and regression tests passed. Full source static scan found no missing text, missing answers or solutions, unbalanced MathJax delimiters or duplicate IDs within inspected active/optional/reserve variants. Offline Chromium rendered 1,058 MathJax nodes across 75 representative student/teacher cards, with zero MathJax errors or page-wide overflow at desktop/mobile widths. The Assessment Plans Chromium test verified closed defaults, third panel content (including all nine 5a.2 methods), print-time opening and restoration. A 2-page letter print PDF included all 5a.2 content.

**Limitations:** The actual installed app could not be opened from this restricted runtime; a full browser end-to-end check of the bank viewer, all graph/file assets, and physical printing remains for installation QA. The isolated rendering sample is not a claim of visual proof for every numeric variant. No district Graph Tool was run.

## Post-install teacher checks
1. Assessment Plan Chapter 3 and 5a, including Section 5a.2: all three panels closed on load; third dropdown reveals the current Skills and Methods and prints fully.
2. Assessment Bank Chapter 3 LG 3.1/3.2/3.3: all tiers closed initially. Open Easy, change review filter, verify pane remains open and answer/solution expands.
3. Practice Bank retains five collapsed levels; test existing assessment teacher review controls and original printed Quick Check behavior.

No Pass 1/Pass 2 rebuild, data change or teacher reapproval is included.
