# Algebra 1 Four-Week M&E - Scan-Grading Reliability Repair

**New-chat handoff | December 10, 2026 | CURRENT NEXT TASK: Stage 1 only**

## 1. Purpose and firm scope

Repair the existing personalized Quick Check -> scan -> AI grading -> teacher review -> approved Mastery & Evidence (M&E) workflow, **not** the question banks, the Practice Builder, or the scoring philosophy. The teacher reports that AI sometimes misreads correct handwritten work and marks it Red. Approved evidence from the two most recent Quick Checks lacks exact source-map identifiers for personalized bank questions, which prevents a dependable question-to-answer cross-check. A falling last-eight mastery average can also coexist with improved work on the newest paper; that is a report-interpretation issue, not proof of broken arithmetic.

**Execute ONLY Stage 1 in the next chat:** inspect the latest installed mirror; locate the personalized run/source map; connect it to the AI Request and approved-return intake with verifiable identities and safe fallback for legacy scans; add targeted regression tests; deliver one tested GitHub Transfer (curriculum_transfer/3) ZIP. The teacher has experienced model freezes: keep this build narrow, finish/verify it in the current turn, and do not broaden the task. Do not ask again about decisions already recorded here.

**Status of THIS handoff:** documentation and prompt only. No application files or student grades changed, no source-map fix claimed.

## 2. Verified findings from the preceding investigation

1. A real scan-reading error was found: clearly correct handwritten slope work was transcribed as a different answer and given Red. The original scan, exact question, transcription, and rating must be compared, not just the text transcript. **No student grade has been corrected by this handoff.** Earlier conversation contained inconsistent descriptions of the same student's ratings; inspect the original evidence before proposing an individual correction.
2. Both recent teacher-approved personalized Quick Check records showed empty `family_id`, `source_question_id`, and `variant_id` in their `question_catalog`. The records did include LG, printed question identifiers, source PDF information, transcriptions, solutions, and approved ratings. **This confirms missing lineage in approved returns; it does NOT prove the original private source maps were never generated.** Find where the generated Quick Check runs/maps are stored and why the AI request/return path did not bind them.
3. The independent last-eight arithmetic check matched the Python mastery engine for the cases investigated. The misleading progress table can result from older Green results leaving the window while newer results are harder. Keep the calculation, but later separate latest-check performance and rolling mastery in reporting.
4. Scan records can have absent internal assessment dates, so approval timestamp may be used for ordering. This is a follow-up integrity task. It did not change the then-observed computed percentages in the separate date-order replay, but it is not a reason to ignore date provenance.
5. Question difficulty varies substantially among personalized items. Grading a Hard item with Yellow has the same weight as grading an Easy item Yellow under current mastery rules. Do NOT silently introduce difficulty weights or rewrite the scoring contract.

## 3. Nonnegotiable user decisions: preserve

- One paper Quick Check has eight personalized assessment questions TOTAL, selected only from installed teacher-approved **Assessment Banks**, not the Practice Bank. Keep duplex/ADF scanning, private personalized packets, existing QR/page identification where available, AI Request/Return ZIP workflow, and teacher review.
- Teacher authority is absolute: teacher can change **any rating to G, Y, R, or N**, including N despite marks in a response box. The AI recommendation must never block this. No `?` grade or compulsory 'Next flagged question' workflow should be reintroduced.
- `G=100`, `Y=60`, `R=0`; `N` is **excluded** from mastery. The teacher decides when N is appropriate. New scan-grading instructions currently prefer N rather than an unsupported R for illegible/unscorable work, but do not confuse illegible with proven not-reached or remove teacher discretion.
- **Rolling mastery = latest EIGHT eligible scored G/Y/R questions per learning goal**. Initial numeric score after eight. Established status additionally requires evidence from three independent assessments. Historical 15-question language is superseded. Do not alter this rule.
- Approved revisions: corrections create a new revision of the SAME assessment, preserve historical evidence and previous revisions, and never double-count a question. Python alone computes mastery from teacher-approved evidence. Never silently rewrite approved records.
- Current separate Quick Check difficulty policy: Green advances one level, Yellow and Red each descend one level, capped Easy/Medium/Hard and one tier per assessment. Teacher is testing this selector; **do not modify it here**.
- Preserve contacts, reporting, student pages, emails, Practice Builder and all bank content. Chapter 5a is on hold; Practice Builder resumes AFTER scan-grading reliability is fixed.
- Read the current live mirror; do not blindly trust older handoffs' snapshots. GitHub READ-ONLY. No commits, pushes or sync. No direct Drive modifications.

## 4. Source areas to inspect, in this order

Use the connected Google Drive mirror of the teacher's local GitHub workspace. Ground current files by paths and hashes; compare installation logs where necessary.

- `Algebra1_FourWeek_Tool/app/fourweek_quickcheck.py` and `app/test_fourweek_quickcheck.py`: generated run identity, each student's exact printed questions/variants/solutions, persistent source-map and metadata, creation/print output.
- `Algebra1_FourWeek_Tool/app/fourweek_me.py`, `app/server.py`, `app/test_fourweek_me.py`: scan-intake request bundle, self-contained AI Return ZIP, question provenance, assessment identity, teacher review and corrected revision ingestion.
- `Algebra1_FourWeek_Tool/portfolio/fourweek_me.js`, related CSS/HTML: UI selection of scanned document, saved Quick Check run, review entry, and any explicit missing-map warning. Do not add a new complex review step.
- `Algebra1_FourWeek_Tool/app/fourweek_me_mastery.py` and reporting code: READ to ensure no regression; **do not change** mastery/rolling eight in Stage 1.
- `Algebra1_FourWeek_Portfolio/`: **PRIVATE, read-only diagnostic** run/source maps, scans, approved records, revisions. Source maps may live under `quickchecks/runs`; find actual current paths. `Algebra1_FourWeek_Contact/`: PRIVATE roster identity as needed to check identity matching.
- `memories/Curriculum_Philosophy.txt`, latest pilot handoff(s), `Tools/CURRICULUM_TRANSFER_CONTRACT.txt`, relevant bank/request contracts. Current teacher decisions in this file override superseded historical text.

**Privacy:** Do not copy real names, student IDs, scans, graded responses, contact data, or other private Portfolio data into a transfer ZIP, public repo, test fixture, or handoff. Use synthetic data for tests.

## 5. Stage 1 - single targeted implementation

**Goal:** Make the generated Quick Check's original private source map the authoritative identity/answer source whenever its printed packet is scanned and graded.

1. Trace the full path **generate -> saved run/map -> printed PDF -> scanned PDF -> AI Request ZIP -> AI Return ZIP -> teacher review -> approved record**. Document which exact link currently disappears.
2. Use an immutable run/packet identifier and stable `(student, printed question)` identity. Preserve the exact LG, source chapter, assessment bank family/variant, numerical values, original prompt/representation, correct answer, worked solution, question position and page data where available. These are private runtime data, NOT transfer payload.
3. On scan intake, match to the existing saved run when possible using robust run ID/QR/page ID/fingerprint/packet metadata; handle duplex pages out of order and renamed scan files. Verify matched student and printed question, not merely a matching LG or family. Do not guess a numeric variant or invent an answer.
4. Include the authoritative per-student question map/answer key INSIDE the self-contained AI Request ZIP; carry stable IDs through the AI Return, M&E review and approved question catalog. Validate a mismatch and surface a concise, actionable message. Never silently grade against a representative question from another student's paper.
5. **Legacy scans without a known run** must continue to work through the existing manual/AI inspection path with clearly labeled provenance limitations; do not retroactively invent identifiers. If the exact generated run exists but cannot be matched confidently, avoid silent automatic grading and offer a deliberate teacher reconciliation/fallback path. Do not impose an unnecessary request-ID entry screen.
6. Do not add extra approval gates; teacher still reviews and can change any G/Y/R/N. New source-matching checks are a data-integrity safeguard, not a restriction on professional judgment.
7. Limit source edits to what is required for this binding and its regression tests. Do not modify historical student data, old approved revisions, bank JSON, mastery formula, quickcheck selector, Practice Builder, email or other course tools.

**Acceptance tests (synthetic fixtures, real code paths):**
- Two students from the same family with DIFFERENT numerical variants map to their own correct solutions; swapped maps/IDs are detected.
- A full eight-question personalized packet, including mixed LGs and repeated family slots, matches every question across two reversed or reordered duplex pages.
- Run metadata and printed question identifiers survive AI Request -> AI Return -> teacher review -> approved record, including a self-contained return that does not require a retained request ZIP in the review folder.
- Missing/unrecognized run: no fabricated variant; existing legacy grading still works with an explicit provenance warning/fallback.
- Scan grading with ambiguous handwriting may require verification, but teacher overrides G/Y/R/N are NEVER blocked and no `?` rating or 'Next flagged question' reappears.
- Previously approved revision is not counted twice; Python last-eight mastery and the separate quickcheck difficulty selector pass their unchanged regressions.
- A small representative genuine run/scan can be inspected READ-ONLY from the private mirror to confirm source matching; no real private assets in the ZIP.
- Transfer passes `curriculum_transfer/3` manifest, SHA preconditions for any replace, syntax/tests, and exact-source hash checks. Clearly state any unrun full Mac/ADF test.

**Finish condition:** one tested, narrow transfer ZIP + factual short QA notes. Do not proceed to Stage 2 automatically.

## 6. Later stages (NOT part of the next build)

**Stage 2 - grading accuracy and existing-evidence repairs:** Improve comparison of actual handwritten work to the exact printed item, not only AI transcription. Identify candidate mismatches (especially suspicious Reds and Yellows), provide clear teacher-facing scan + prompt + model answer + proposed correction. Do not silently alter approved grades. Teacher-approved changes create revisions of the same assessment; preserve raw scans/old revisions. Review the December 8/9 Quick Checks first. Maintain user preference for minimal review effort, no punitive `?` workflow.

**Stage 3 - report clarity and date integrity:** Show BOTH (a) rolling last-eight per LG and (b) recent-check performance/difficulty and trend, with color-coded increases/declines; show new scores and insufficient evidence distinctly. Never imply a falling rolling average proves a child learned less. Store/recover true assessment paper date, preserve approval timestamp separately, handle undated legacy records without silently overwriting. Test ordering and correction propagation.

**After stages:** return to student Practice Builder integration with approved banks; keep Chapter 5a parked. Preserve the current 16-item project task list rather than restarting unrelated projects.

## 7. Conversation and delivery safeguards

- The user has reported frequent freezes and unreliable large builds. Avoid scope drift, unnecessary explanations, and large unverified claims. Finish Stage 1 before discussing Stages 2/3.
- Do not ask for files accessible in the connected mirror. If a missing input is truly essential, report it precisely; otherwise proceed with available current source.
- New repo files/changes are delivered as exactly ONE `curriculum_transfer/3` GitHub Transfer ZIP, linked at top and bottom of final message. No separate component file cards; teacher applies locally and uses GitHub Desktop. Never write GitHub or Drive.
- Never claim full scanner, AI, or Mac end-to-end testing if only synthetic tests were run.

## 8. Next chat prompt

The companion new-chat prompt is in `ALGEBRA1_FOURWEEK_ME_SCAN_GRADING_RELIABILITY_NEW_CHAT_PROMPT_20261210.md` in the same folder. Read this handoff completely before proceeding. Start with Stage 1 ONLY.
