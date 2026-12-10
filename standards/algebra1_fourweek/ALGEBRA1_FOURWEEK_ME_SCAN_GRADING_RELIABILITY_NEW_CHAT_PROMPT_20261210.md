# New chat: Fix Algebra 1 Quick Check source-map matching (Stage 1 only)

Read `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_ME_SCAN_GRADING_RELIABILITY_NEXT_CHAT_HANDOFF_20261210.md` **completely** and follow its locked decisions.

Our M&E Quick Check scan/AI grading is not dependable enough: a correct handwritten answer was read incorrectly and graded Red, and the latest two approved personalized returns have blank family/source-question/variant IDs. The independent **last-eight G/Y/R mastery arithmetic** checked out; DO NOT change the scoring rules.

**Work on Stage 1 ONLY:** inspect the latest installed Algebra1_FourWeek_Tool code and PRIVATE Portfolio source maps through my connected Google Drive mirror; trace generated paper -> saved exact personalized source map -> scan -> AI Request -> AI Return -> review -> approved evidence. Repair the missing exact per-student question/solution/variation linkage in the existing flow, rather than adding patches or a new grading UI. Add focused synthetic regression tests, including distinct numerical variants, reordered duplex pages, missing-run fallback, teacher overrides, and corrected-revision identity. Preserve legacy scan support.

Do not modify the teacher's approved grades/data, the current Quick Check difficulty selector, banks, Practice Builder, current reports, or **latest EIGHT** mastery window. Do not reintroduce `?` ratings, required flagged-question workflows, or restricted teacher G/Y/R/N overrides. Use the source map as an integrity check, not a grading override.

Keep scope narrow because long builds have been freezing. Complete the working, verified Stage 1 fix in this chat and return **ONE tested `curriculum_transfer/3` GitHub Transfer ZIP** (top and bottom link), with accurate test limitations. No automatic GitHub or Drive writes. Do not start Stage 2/3 without my instruction.
