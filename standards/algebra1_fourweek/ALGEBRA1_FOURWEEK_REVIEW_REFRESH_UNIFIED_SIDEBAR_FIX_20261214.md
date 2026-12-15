# Algebra 1 Four-Week — Review & Refresh unified sidebar repair

**Date:** December 14, 2026  
**Scope:** CSS navigation repair only. No student data/grade/assessment mutation.

## Reproduced regression

Following the December 14 Portfolio sidebar unification, the regular navigation changed from `.sidebar > .group` to the new `.sidebar > .nav-children`. The Review & Refresh layout hides `.sidebar > .group`, but did not hide the new direct-child `.nav-children`. Its review-specific `#rrSidebar` was appended AFTER the main navigation, so its assessment selector, student selector, Previous/Next, REFRESH, and report controls appeared below the menu instead of alongside the scanned paper. A screenshot confirmed a visible regular menu next to the numeric score strip and scanned Quick Check.

## Correction

A **review-only** CSS rule hides `body.rr-mode .sidebar > .nav-children` while preserving `.rr-mode #rrSidebar` as visible. The regular navigation is unchanged in every other Portfolio mode; the top `← Portfolio menu` button exits Review & Refresh. The existing eight 0–5/N score cards, original annotated scans, saved teacher score draft, assessment approval, REFRESH semantics and reports are untouched.

## Current installed mirror SHA

`Algebra1_FourWeek_Tool/portfolio/fourweek_me.css` SHA-256 `0d8302374d895024c9ba2b6164c9020ea23b53ca3732c2942986a9fff4845e53`. The installer must fail on mismatch and must not overwrite newer files.

## Deployment

Curriculum Transfer schema 3, `algebra1_fourweek_tool` and `maps_memories` roots. Replace exactly the CSS file; add synthetic navigation regression test and this record. Local only. No Git actions or email sending.

## QA

Run `node app/tests/test_review_refresh_unified_sidebar_20261214.js`. Check syntax/selector invariants for navigation, contextual controls, student switching, REFRESH button and back navigation. Install simulation validates the checksum and post-apply bytes.

## Teacher smoke check

Refresh the existing `http://127.0.0.1:57963/portfolio/index.html#reviewed` view. On the left, expect the Assessment dropdown, Student dropdown, Previous/Next buttons, REFRESH and report buttons. On the right, see the eight numeric score cards and annotated paper. Navigate to another student and back, without changing scores. Click `← Portfolio menu` at the top to return to normal sidebar; do not click REFRESH during this smoke check.
