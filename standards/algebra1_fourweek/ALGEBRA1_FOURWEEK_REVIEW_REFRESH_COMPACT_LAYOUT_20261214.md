# Algebra 1 Four-Week — Review & Refresh vertical compact layout

**Date:** December 14, 2026  
**Scope:** Visual CSS density only; no scoring, student data, Python, email, or PDF generation changes.

## Reason
Teacher requested that the Review & Refresh area become more vertically compact. The current teacher UI has generous gaps between assessment and student selectors, navigation, scope/REFRESH controls, and report buttons, while eight top score cards were held to large square aspect ratios. The paper preview needs more vertical room.

## CSS-only change
- Shorten spacing and vertical padding **only** under `body.rr-mode #rrSidebar`.
- Shorten the eight pinned numeric score tiles to 96px on desktop and 92px under 780px, while retaining question/LG labels and visible + / - / N controls with 22px targets.
- Preserve the previous unified-sidebar fix, the two-column layout, original annotated two-page paper scroll, report actions, scores, and student switching.
- Do not modify assessment selection, save/refresh, scoring calculations, G/Y/R historical evidence, 0-5/N mastery, private records, or Google Email Sender.

## Source and installation
Latest observed mirrored live CSS file: `Algebra1_FourWeek_Tool/portfolio/fourweek_me.css`. Expected pre-install SHA-256: `be0ded38d30a60617bb7a72ab5f26ad2539f05bf05dff0e54bdc29361bd385d5`. Replace is guarded by exact checksum and must abort on mismatch. Existing local user may apply via **Apply Curriculum Transfers - Local Only**. Review the change in GitHub Desktop before any manual commit/push. New regression test: `app/tests/test_review_refresh_vertical_compact_20261214.js`.

## Smoke check
Reload `http://127.0.0.1:57963/portfolio/index.html#reviewed` (Chrome Cmd+Shift+R). Confirm Assessment, Student, Previous/Next, REFRESH and three report buttons are visible without scrolling as much; eight score cards occupy a shorter horizontal strip and the paper begins sooner. Test changing selected student and returning without clicking REFRESH or changing any grades. `← Portfolio menu` exits correctly.
