# LG 5a.2 Assessment-derived teacher-only Practice reserve, December 2026

## Install/source policy

This transfer was prepared from the verified **installed LG 5a.1 post-transfer bank**. Its four SHA-256 replacement preconditions match that exact installed state in the connected Google Drive mirror, not the older pre-LG5a.1 snapshot. If your installation has not applied LG 5a.1 yet, install that completed transfer first. The installer will correctly reject a stale/different source instead of overwriting it.

## Changes

- 24 teacher-approved LG5a.2 families, 12 new V13-V24 parallel versions each (288 total), stored separately in `practice_variants`.
- All original V01-V12 questions, answer keys, solutions, teacher approvals, family IDs, variant IDs and assessment eligibility unchanged. Entire earlier LG5a.1 practice reserve unchanged.
- New records are teacher-preview only: `assessment_eligible=false`, `practice_eligible=false`, not in Quick Checks or Student Practice Builder.
- 72 verified SVGs for E05, M06, H03, H04, H05, H07. Generated using `memories/Tools/MANIFEST.json -> Tools/graph_tool.py` canonical worksheet `make_window_graph` for grids and curves, with domain-aware finite segments and filled included endpoints. No Graph Tool source or weight/label styling changes. Graph URL whitelist explicitly includes the new 72 only; no directory auto-serving.
- Mathematically meaningful function-evaluation, table lookup, all-input, linear inverse, fractional slope, nonlinear graph, comparison, and extension structures preserved.

## Verification

The independent parameter verifier passed **2,496 assertions** for all 288 new versions and records 72 deterministic randomly sampled questions (3 per family). All 2,160 MathJax expressions compiled with zero errors. The teacher-viewer regression ran 460 assertions preserving LG5a.1 and 5a.2 preview, original Assessment approval references, and isolation of chapter/goal gates. A real Chromium test with production bank CSS loaded 24 sample cards and six SVGs through the actual static whitelist; 360 rendered MathJax nodes; no desktop/mobile overflow or script errors. All 72 SVG assets have SHA-256 and SVG parse validation. The transfer is simulated locally with exact hashes and installed regression tests.

No Google Drive files or GitHub branches were written; teacher installs locally using Curriculum Transfer / 3 and restarts the local application to refresh static routes.
