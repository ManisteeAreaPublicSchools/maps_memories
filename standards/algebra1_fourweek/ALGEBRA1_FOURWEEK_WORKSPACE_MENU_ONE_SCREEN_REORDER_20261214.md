# Algebra 1 Four-Week — One-Screen Workspace Menu and Requested Module Swaps

Date: December 14, 2026
Status: teacher-installable Curriculum Transfer, schema 3; no private student content.

## User direction

The Algebra 1 Workspace landing menu should fit entirely on one ordinary desktop viewport without vertical scrolling. The user authorized a substantial visual redesign and specified two swaps in order: (1) Assessment Plans with Mastery & Evidence, then (2) Assessments with the newly positioned Assessment Plans.

Result, left to right and top to bottom:

| Left | Right |
|---|---|
| Planner | Mastery & Evidence |
| Modified Lesson Builder (Pilot) | Visuals & Printables |
| Assessment Plans | Question Banks |
| Assessments | Course Setup |

## Verified current source and change boundaries

- Source: connected live Google Drive mirror of `Algebra1_FourWeek_Tool/ui.js` (expected SHA-256 `71d596fedbad6a80812fad1dd3f581fd8d4da5df673c99dabfdb7bfcafb0ddbb`).
- Source: connected live Google Drive mirror of `Algebra1_FourWeek_Tool/ui.css` (expected SHA-256 `aa5ec71ea3f2473a35685d334cf38ba6b8660479f83e28183a5e1f9076e98df9`).
- `ui.js`: explicitly order the *visible Algebra 1* module cards while preserving their original IDs, destinations and click behavior. Clear compact menu CSS scope when leaving the page. Update the outdated M&E description to reflect working student email reports.
- `ui.css`: a landing-page-only responsive viewport-filling two-column / four-row grid, reduced header/card padding and redundant availability badges hidden. Preserves the accessible card title and detail. For mobile screens (720px and narrower) or very short windows (570px and shorter), return to normal scrolling so controls are never trapped or cut off.
- No `app/server.py`, Portfolio interface, approved grades, mastery logic, assessment data, email contacts, or Google Apps Script files are touched.

## Visual and functional QA

- Node syntax check for `ui.js`: PASS.
- Isolated Node regression `app/tests/test_course_menu_onescreen_20261214.js`: PASS, confirming exactly eight tools, exact swap order, preserved module navigation targets, compact-grid breakpoints, and scope removed/restored on navigation.
- Headless Chromium static UI layout inspection (all eight module tiles visible and browser document does not scroll): PASS at 1440×900, 1365×768, 1280×720, 1080×680, 960×650, 760×800, 1365×600, 960×600, 1280×571, 960×571 and 760×571. Tile clipping checks on the smaller desktop cases: PASS.
- Expected mobile fallback: 390×844 and 720×768 use natural vertical scrolling rather than clipping.
- This is synthetic layout testing. Mac Chrome and actual server wiring should be smoke-tested by teacher after installation.

## Install and smoke check

1. Place the single GitHub Transfer ZIP in `_curriculum_transfers/downloads` and run `Apply Curriculum Transfers - Local Only.command`.
2. Verify `Finished: 1 applied, 0 failed` and `Post-apply verification: PASS`.
3. Open the usual CPM Tools main page, `http://127.0.0.1:57963/`, and hard refresh using Command+Shift+R.
4. Confirm all eight Algebra 1 menu buttons appear without scrolling on desktop and in the approved order above.
5. Confirm `Mastery & Evidence`, `Assessment Plans`, and `Assessments` still open their original modules. Do not edit any student grade for this test.
6. Only the teacher may commit/push reviewed changes through GitHub Desktop. Curriculum Transfer runs local-only.

If installation reports a SHA mismatch, do not force the file overwrite. The installed sources diverged from the verified mirror; re-read current files and produce a rebased transfer.
