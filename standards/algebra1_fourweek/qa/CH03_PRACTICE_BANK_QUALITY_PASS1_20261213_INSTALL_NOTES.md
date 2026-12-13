# Chapter 3 Practice Bank — Pass 1 Quality Repairs (2026-12-13)

## Installation

Put the single ZIP into the existing local Curriculum Transfer downloads folder and run the usual Curriculum Transfer launcher. The installer checks the exact original SHA-256 before replacing the bank file. If it fails, **do not bypass the SHA check**; the installed bank changed and the transfer needs rebasing.

No GitHub commit, pull, push, or Google Drive change has been performed. Review in GitHub Desktop afterward.

## Teacher decisions applied

- `LG33-P-L3-06`: Level 3 to Level 2; family/variant IDs and mathematical content unchanged.
- `LG33-P-L1-07`: remains Level 1 exactly as directed, not modified.
- `LG31-P-L3-05`: Level 3 to Level 2; questions unchanged.
- `LG33-P-L3-05`: Level 3 to Level 2; questions unchanged.
- `LG32-P-L3-03`: all 20 questions/answers/solutions changed from misleading signed physical partial areas to a real rectangle with a strip cut away; positive regions, full-minus-removed accounting.
- `LG32-P-L3-07`: all 20 questions/answers/solutions now demand error diagnosis, mathematically correct four-term expansion, and a numerical equivalence check; four mistake patterns.
- `LG33-P-EXP-03`: all 20 Explore variants rebuilt with 10 correct and 10 incorrect purported student solutions; original equations/roots retained; all answers and solutions recomputed.
- `LG33-P-L3-07`: **unchanged** because the sixth reported concern was optional, not explicitly selected.

Existing approved labels, source-anchor texts, historical approval metadata, all 20 stable IDs per edited family, archived families, Assessment families, Practice reserves and Quick Check/evidence scope are preserved. Historical teacher_category and generator level remain as provenance, while current `difficulty`, `practice_category` and `practice_curation.level` implement teacher-authorized new placement. The teacher Practice viewer takes the live level from those fields.

## QA

`python -m unittest discover -s tests -p 'test_ch3_practice_pass1_20261213.py' -v`

7 regression tests pass locally. See the companion QA JSON for source/output checksums and coverage. No browser/printing environment or live Mac app was available here; this package does **not** claim screenshot, print, or full 1,620-variant Pass 2/3 certification. The new student Practice Builder and M&E were not changed.
