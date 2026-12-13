# Chapter 3 — Full Chapter-Wide Editorial Pass 1 (2026-12-13)

This is the canonical **full chapter**, not only the Practice Bank. All nine lessons were inspected across the live available Warm-Up, Launch, Notes, EX/YTI, Practice, Assessment (including MC and Extensions), Smarty Pants, canonical original CPM R&P, and assembly-source boundaries.

## Applied changes

1. **3.2.3 Launch A:** the student generic rectangle no longer repeats the exact EX/YTI example; new verified product `(x+4)(x²+3x+2)` expands to `x³+7x²+14x+8`, value 72 at x=2. Original EX/YTI untouched.
2. **3.3.2 Launch A and C:** removed slope-identification asks that prematurely introduced the later Chapter 4a focus. Retained same formulas, table and equivalent-equation reasoning.
3. **3.2.2 Notes, in both CPM_Tools and FourWeek mirrors:** explicitly distinguish signed algebraic partial products from physically negative area.
4. **3.2.3 and 3.2.4 Notes:** correct the assertion that all powers must be present after like terms; cancellation is possible. Lesson 3.2.4 EX/YTI B gives a counterexample (its cubic coefficient cancels).
5. **3.2.2 Warm-Up B:** eight number swaps no longer portray negative partial products as literal region areas; student directions, title and only explanatory teacher step text changed. Answers, family/instance IDs, original fingerprints, numerical forms, linked optional extensions and selection remain identical.

## Issues not automatically changed

- **3.1.1:** Launch B and Smarty B both ask students to design a valid exponent-card set plus an impostor. Use them as alternatives instead of pairing both in the same assembled lesson; do not archive a valid optional task without teacher decision.
- **3.2.1 authentic CPM Review & Preview:** no original spiral family exists for that lesson in the installed `CH03.json` source. Not fabricated. May require verifying the exact publisher source.
- **Lesson order:** the accepted assembler default EX/YTI before Launch remains unchanged, although some Launch facilitator notes assume inquiry first. Reordering should be teacher-chosen, not silently deployed.
- **Browser/print:** requires follow-up visual Pass 3 and local Mac confirmation; not certified in this Pass 1.

## Teacher review, installation, safety

Install the single ZIP through the existing `_curriculum_transfers/downloads/` and **Apply Curriculum Transfers - Local Only.command**. Every REPLACE checks the exact current SHA-256; a mismatch means rebase instead of bypass. Four source files change; one regression test and two QA files are CREATE-only.

Run regression tests from the FourWeek app root with `python -m unittest discover -s tests -p 'test_fourweek_ch03_chapterwide_pass1_20261213.py' -v`.

All 81 approved Practice family records and all Assessment/Practice-reserve bank contents are untouched. All pending teacher review statuses and canonical original CPM R&P are unchanged. No private student data included. No GitHub commit, pull, push or direct Google Drive update. **Stop after Pass 1**, await teacher review before Pass 2.
