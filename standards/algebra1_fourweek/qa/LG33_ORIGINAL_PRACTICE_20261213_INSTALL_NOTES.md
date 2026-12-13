# LG3.3 MathGPT Original Practice Bank — 27×20

SOURCE: `ALG1_LG33_Original_Practice_Bank_MathGPT (1).md`
SHA-256: `0d26c0e2d0a39d64f003e31fedb992b280440b38339a7742b8fe2bebc6bd1a88`

This transfer adds **27 original teacher-review Practice families** from the MathGPT Markdown, exactly **20** versions per family (540), with question text, answers, and worked solutions. Each complete multipart question remains one family. Categories: Level1 7; Level2 7; Level3 7; Explore 3; Extension 3.

Archives **81 prior LG3.3 Practice families** without deleting their original questions/variant identifiers/answers/solutions, or historical teacher-review decisions. Sixteen historical families were already deliberately hidden and remain hidden; the rest are read-only teacher archive. Teacher review shows Needs approval (27), Approved (0), All/archive (92). The teacher's one-click Practice Approve action is the existing tested installed endpoint and needs no second approval. New questions are not made eligible for Assessment or Quick Checks or student use.

**Source correction:** LG33-P-L3-03's MathGPT sample unintentionally has two identities and no unique-solution equation. The generated 20 versions use exactly one of each solution classification, and the original source is retained unchanged in provenance.

**Preservation:** All other original families (including active/approved LG3.1 and newly teacher-approved LG3.2, Assessment families, Quick Check source IDs, private grading evidence, and history) remain byte-for-byte structurally identical. The transfer replaces ONLY `banks/data/ALG1_CH03_FAMILY_SETS_V2.json`, based on SHA-256 `6244bc39f336491db77a0da0f5d202ce2b68ef0d2907264ee006af627a7aff8c`. It does not touch the viewer, application server, student practice assembler, assessment scope or grading.

**QA:** 7853 independent math/data checks (all pass), 162 spread-spectrum selected variants; 4920 MathJax expressions compiled without errors; 492 MathJax-rendered elements on 27 sample family cards; desktop and mobile no overflow; real local-browser review and one-click Approve readback passed. A regression test is included and executed in a virtual installation.

**Install:** Use `curriculum_transfer/3` local-only installer. If you approved more LG3.2 questions *after this package's source snapshot*, the SHA-256 precondition will reject the transfer. This is intentional to protect those approvals: rebase the package rather than bypassing checksum validation. After installation refresh Practice Bank, Chapter3, LG3.3.
