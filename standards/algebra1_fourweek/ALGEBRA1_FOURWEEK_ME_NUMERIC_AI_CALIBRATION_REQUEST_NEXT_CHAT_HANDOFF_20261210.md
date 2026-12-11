# Algebra 1 Four-Week M&E: 0-5/N AI Request Calibration - NEXT CHAT HANDOFF

**Date:** December 10, 2026 (evening, US Eastern)
**Project:** NEW BUILD / Algebra 1 Four-Week Mastery & Evidence (M&E)
**Status:** Decisions and next implementation scope documented. This handoff itself makes NO application changes.
**Next task:** Strengthen the AI Request generator and the narrow associated numeric-return/review contract so the teacher can generate one self-contained request and run two fresh, independent grading tests (ChatGPT and Claude). Preserve all other behavior.

## 1. Begin here; do not restart the philosophy discussion

The teacher has tested the new 0-5 + N process-based scoring scheme against 24 first-hour students and their eight-question personalized paper Quick Checks. The teacher has also supplied five photographed/annotated *real scoring examples* and explained the meaning of scores 0, 1, 2, 3, 4, and 5. These are authoritative calibration guidance from this discussion, not permission to hard-code student information into repository files. The teacher wants to improve the request instructions, run two FRESH grading conversations, compare outcomes, and refine based on observed evidence.

The 0-5 scoring structure is SETTLED: simple, fast to use, and easy to defend to students. Do NOT replace it, introduce half points, reinterpret as G/Y/R, or redesign mastery. One specific N interpretation DOES need correction: **unreadable handwriting must NOT be automatically treated as N**. See Section 4.

The teacher is TESTING. Do not lecture about not approving AI results, assume they will import old returns into the gradebook, or treat these comparison ZIPs as final grades. The goal is reliable instructional recommendations and meaningful teacher/AI disagreement review, NOT exact replication of every teacher mark or automatic approval.

## 2. Verified installed state and artifact history

The teacher has installed the Complete self-contained AI Request/Return update, and the later rebased MathJax update. The earlier first MathJax transfer failed a SHA guard because it expected an older `app/server.py`; a corrected rebased package was supplied and current Google Drive mirror contents subsequently matched its payload hashes. For any NEW code edit, re-inspect the latest mirror and use exact latest SHA-256 guards. Do NOT reuse an old base hash or package files as `create` when already installed.

Installed architecture and relevant files, all under `Algebra1_FourWeek_Tool`:

- `app/fourweek_me.py`: scan-grade `build_request` and full request ZIP, source matching, legacy return compatibility, source maps; numeric request guide and JSON schema are emitted here. Source-linked Quick Checks generate the numeric request; non-source-linked legacy assessment workflows remain separate.
- `app/fourweek_me_numeric.py`: independent teacher numeric pilot, `RUBRIC`, session/scan snapshots, 0-5/N score validation; DOES NOT write mastery.
- `app/fourweek_me_numeric_return.py`: strict numeric return schema, import validation, isolated AI recommendation storage, identity joining, reveal-and-compare. Current `SCHEMA = 'algebra1-fourweek-me-return-numeric/2'` and historical numeric `/1` accepted for compatibility.
- `portfolio/fourweek_me.js` + `.css`: Scan Evidence request page, independent teacher 0-5/N workspace, import numeric AI Return, blind reveal, comparisons; MathJax local renderer for question, transcription, bank solution, and AI worked solution.
- `app/server.py`: endpoints/routing for above.
- `app/fourweek_quickcheck.py`: saved *immutable* student-specific printed questions, numerical variants, correct answer, worked solution, packet code, printable paper; do NOT change question selection.
- `app/fourweek_scan_match.py`: scan-to-saved-run code matching; support teacher manual selection where print code detection fails.
- `app/fourweek_me_mastery.py`: legacy last-eight G/Y/R/N calculation; READ/TEST ONLY. Do NOT change.
- Tests: `app/test_fourweek_me_numeric_return.py`, `app/test_fourweek_me_numeric_pilot.py`, `app/test_fourweek_source_link.py`, `app/test_fourweek_me.py`, `app/test_fourweek_scan_match.py`, `app/test_fourweek_quickcheck.py` and any other installed grading tests. Reuse/focus tests rather than modifying unrelated systems.

Current verified Google Drive mirror SHA-256 at last inspection (only an orientation check; reverify at start of next chat):

- `app/server.py` = `128f261e18976dadec24e6c26a1350fc6731cdeaf6a48829bbc67c1b98dd173d`
- `app/fourweek_me.py` = `eb6b5beef3bd3fedb19965ba29c4182010fb5c55fa303dccafcd9f5817f15301`
- `portfolio/fourweek_me.js` = `c7be43cead06cd37f1cf1d0ee26e779798162da04f5b7ff432c4d1ece6bdb006`
- `app/fourweek_me_numeric_return.py` = `0ed991ec8e006f3a62c6e9719057f1a771e7f010ac375eadf6a98aee59e4ccdc`
- `app/test_fourweek_me_numeric_return.py` = `b7d69d7619f8b29d21d5870a5551bc703b8769e7f0a6ef5bca40fe7317fe41ba`

Note: A source-mapped `Scan & Grade` request currently contains unchanged `REQUEST.json`, `grading_context.json`, `PRINTED_QUICKCHECK_SOURCE.json`, original `evidence/` scan(s), `PRINTED_QUICKCHECK_PAPER.pdf` when the saved print is available, `READ_ME_AI_INSTRUCTIONS.txt`, and a machine-readable `NUMERIC_AI_RETURN_SCHEMA.json`/contract. Verify exact current member names in code/tests rather than assume. The request should be FULLY self-contained; do not require a grading-model prompt in addition to the request ZIP.

The earlier pilot's documentation is `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_ME_0TO5_TEACHER_CALIBRATION_NEXT_CHAT_HANDOFF_20261210.md`. Preserve its source-map, history, and restricted scope safeguards but SUPERSEDE its old N interpretation and its "next task" instructions with THIS handoff. The newer code already implements teacher numeric scoring and a versioned AI return; DO NOT rebuild those from scratch.

## 3. Approved, SIMPLE process-based 0-5 rubric - preserve the levels

- **5 - Entire targeted skill demonstrated.** Appropriate method, carried through successfully; minor arithmetic slip may be acceptable when the mathematical method is clearly correct. For a table/conceptual problem, clearly demonstrated patterns/relationships may suffice without spelling out every mental step.
- **4 - Most of process correct.** Appropriate method and most needed reasoning/operations, with a meaningful error or unfinished portion. Consider structure and intent, not simply a final wrong value.
- **3 - At least one meaningful correct mathematical step.** Reasonable method with genuine, correct mathematical progress but not successfully completed.
- **2 - Useful attempted step, unsuccessful progression.** Reasonable approach with a useful step, but an error prevents meaningful correct progress.
- **1 - Relevant approach attempted.** A relevant technique or setup is visible but without a meaningful correct step.
- **0 - No demonstrated relevant mathematical understanding.** A visible response that is unrelated, in the wrong requested form with no valid demonstrated connection, unsupported guess, or method not meaningfully addressing the target.
- **N - No response / not attempted / genuinely missing response.** Not a number and excluded from the denominator. **Do not automatically assign N just because an attempted answer is hard to read**. See Section 4 for the distinction and review workflow.

**Teacher's tie-breaker:** Only when genuinely on the line between 2 and 3, choose **3**. Do NOT globally round 0/1, 1/2, 3/4, or 4/5 upward.

**Score the target asked for, not merely any nearby correct observation.** E.g., identifying the slope alone may not demonstrate the starting value when the prompt asks for starting value. Explain the credit in terms of the actual required skill.

**Question-design caveat:** The teacher accepted "any nonzero base to the zero power is 1" as full evidence on one poorly designed multipart zero-exponent item even when the `0^0` portion was not addressed. That is an explicit teacher/item-level judgment and a motivation to improve bank questions later; do NOT generalize it into permission to ignore subparts on well-designed items. DO NOT rebuild assessment banks in this task.

## 4. Unreadable handwriting: confirmed change, precise implementation intent

The current software and AI guide still say "N is blank, missing, OR unreadable." The teacher explicitly rejected that grouping on December 10. The real classroom example: a handwritten standalone value may have been the correct -9, but the teacher could not read it reliably; she scored 0 to reinforce legible mathematical communication and encourage students to challenge/justify a score with visible work. No work was shown to help disambiguate. That does NOT mean every rough-looking answer deserves a 0.

**Implement a consistent, teacher-reviewable policy, without changing the 0-5 scale:**

1. N means no assessable attempt because nothing was written / response missing, NOT "writing is difficult to decipher". Continue excluding true N from numeric totals. Treat genuinely missing scan/pages/ambiguous identity as unresolved intake, not fabricated student absence or a guessed score.
2. For *visible attempted work*, inspect legible mathematical steps and award 0-5 based on demonstrable target understanding. If there is a written answer but the essential characters cannot be verified, do not hallucinate a correct interpretation or award 5 on a guess. Grade only verifiable evidence and flag the uncertainty for teacher review with scan page and question ID; a response with no verifiable relevant mathematics may be provisionally 0, as the teacher's example illustrates. The teacher can revise after a student explains the work.
3. Separate "transcription ambiguous / low confidence" from "mathematics incorrect" in the reason/unresolved review, ideally without gratuitously expanding the strict numeric/2 JSON schema. If a schema change is truly needed, version it explicitly and keep old numeric returns working. No silent conversion of N to zero on historical records.
4. Update all request wording, pilot rubric description, UI hints, and focused tests together so no contradictory "unreadable is N" instructions remain in the numeric lane. Leave old legacy G/Y/R data alone.

A remaining nuance, if encountered: the teacher's one example specifies how *she* scored an unreadable single answer; do not assume a blanket policy of 0 for any illegible work that includes otherwise correctly demonstrated process. Choose the actual evidence-based score and clearly surface uncertainty.

## 5. Teacher-authored calibration examples to include in every NEW numeric request

The teacher supplied five photos of actual student work for scores **0, 1, 2, 3, 4** and a sixth for **5**, explaining each. These photos are in the preceding project chat, along with detailed prose; they are student-private and MUST NOT be copied into repository source files or Curriculum Transfer ZIPs. The next chat should encode the **teacher's reasoning** in a neutral, anonymized calibration section of the request (and optionally support local private exemplars), preserving the distinction between an actual exemplar and an illustrative paraphrase. Do not invent exact transcriptions/numbers not seen in the source photos. Here are the teacher's explanations (faithfully paraphrased):

- **0: Wrong form and unsupported numbers.** Student wrote numbers such as -2 and 2 without showing where they came from; response did not take the form asked by the question, and there was no meaningful relevant step to justify credit. "Where did those numbers come from?"
- **1: Attempted distribution.** Student visibly tried to multiply across terms, a reasonable approach, but no meaningful mathematical step was completed correctly. Credit the recognizable strategy, not a fictitious correct result.
- **2: Equation-solving attempt.** Student drew a balance line and tried inverse operations (a useful approach), but applied them in the wrong order, derailing mathematical progress. The presence of inverse operations counts; the execution does not justify 3.
- **3: Generic-rectangle expansion.** Student made the correct rectangle setup and found most terms correctly (meaningful correct steps) but introduced an early negative-sign error and failed to combine like terms. This exceeds 2 because correct progress is demonstrated, but not 4 because execution is not mostly successful.
- **4: Equation solution mostly successful.** Student chose appropriate solving techniques, used the proper inverse operations mostly in correct order, with an early -1-related error and a needed parenthesization issue for the written multiplication. Strong method, imperfect execution.
- **5: Table rate of change.** Student's markings explicitly show how x and y change. They did not spell out the sentence "same rate of change for each increase in x by 1," but the pattern/response makes it clear they understood and performed the relevant reasoning mentally. Do not deny 5 solely for omitted boilerplate when the target mathematical idea is demonstrably correct and the prompt does not demand a fuller explanation.

**Presentation in the generated request:** concise structured "Teacher-calibrated 0/1/2/3/4/5 scoring examples" with question category, visible evidence, reason, and contrast to adjacent levels. The AI MUST still independently read the actual scans, the student's personalized question/solution, and the student response, and decide rather than search for a close-sounding exemplar. Do not use the calibration examples as extra scored students or copy their IDs into result data. Never presume the AI is permanently trained by seeing a request.

## 6. First-hour triple comparison - baseline to beat in fresh chats

The teacher graded 24 first-hour two-page student packets (48-page `teacher_graded.pdf`). ChatGPT and Claude each graded the SAME original saved personalized assessment from a fresh self-contained 0-5/N request (69 total scanned students, 552 questions per AI). Match identities at the per-student/per-question level. Student-private attachments and generated `first_hour_0to5_comparison.csv` belong in the conversation/private local evaluation, NOT in transfer packages.

**First-hour comparison:**

- 24 students x 8 printed questions = 192; **189** had comparable readable teacher marks; THREE marks were uncertain and not guessed.
- Exact teacher match: ChatGPT **113/189 = 59.8%**; Claude **110/189 = 58.2%**.
- Within one point (including exact N agreement) ChatGPT **88.9%**; Claude **90.5%**. Numeric-only mean absolute difference about **0.63** ChatGPT and **0.61** Claude.
- Teacher N cases **30**; both AIs matched **28/30**. Teacher zero scores **18**; ChatGPT matched **3**, Claude **6**. Both frequently awarded some credit where teacher saw no demonstrated target progress.
- Lowest exact agreement for LG 4a.1 (linear relationships): ChatGPT **21/46**, Claude **24/46**. Needs focused attention to distinguishing target slope vs starting value vs interpretation and explanations.
- For the **158 common numeric questions** where all three produced a 0-5 value, overall **teacher 515/790 = 65.2%**, ChatGPT **538/790 = 68.1%**, Claude **485/790 = 61.4%**. This is a calibration benchmark, not an official student grade average.
- Example failure modes: a word "less" read as "greater" in a handwritten explanation; confusing a standalone ambiguous -9 with another number; overcrediting an adjacent skill; undercrediting an accepted valid pattern where reasoning was shown implicitly; assigning N where visible work existed; confusing badly designed multipart item with an official universal rubric exception.
- Neither AI was an unequivocal winner. The teacher explicitly acknowledges that roughly 10% of her own scores may be arguable or inconsistent; use teacher scores as calibration/feedback, not error-free ground truth. Students should be able to present additional mathematical evidence to challenge an initial score.

Caution: these statistics describe pre-calibration first-hour testing. Do not claim a new prompting strategy improved accuracy until an equivalent fresh unseen sample is scored. Keep calibration examples from a previous run separate from held-out evaluation work as much as feasible; avoid using the same responses as both exemplars and test evidence.

## 7. Next chat implementation, intentionally narrow

1. **Inspect fresh installed code/source maps through connected Google Drive mirror.** Confirm latest files and hashes, especially MathJax rebased changes, before edits. Read THIS handoff completely.
2. Trace the complete path: printed Quick Check generation/frozen source map -> scan matching -> `fourweek_me.build_request` -> the embedded AI instructions and numeric schema -> strict return ZIP validation -> isolated numeric recommendation storage -> blind teacher reveal/comparison. Preserve original scan/printable PDF and identities. The grading request must be fully self-contained; the teacher's sole external grading instruction should be to process the ZIP.
3. Embed the approved six anonymized scoring-calibration descriptions, the 2/3 tie-breaker only, strict target-skill emphasis, faithful transcription/legibility uncertainty rules, and the non-generalizable poorly-designed zero-exponent example caveat, into the REQUEST ZIP guide/related context.
4. Correct numeric N wording/handling in the request, stored RUBRIC, and numeric teacher UI. If a private uncertainty flag can be carried via existing `unresolved[]` plus the six existing question fields, prefer minimal schema-compatible changes; if impossible, implement explicit version and backward-compatible validation. Never hallucinate a score for a missing scan or invent student responses.
5. Keep original question, correct saved answer and worked solution, question ID, student ID, printed page/packet/learning goal and scan page references tied to each numeric judgment. Reuse existing strict source validation and `transcription_html`/`solution_html` MathJax support. AI explanations should identify the **exact observed work** that satisfies or fails the rubric. A correct bank answer is NOT evidence of student work. Display scan, original question, student transcription, bank answer/solution, AI reason and score clearly for teacher review.
6. Add synthetic focused regression tests: all rubric levels and exemplars, blank -> N, attempted-but-ambiguous -> NOT automatically N, visible but irrelevant -> 0, correctly demonstrated process with minor arithmetic slip -> possible 5, 2 vs 3 boundary preference, adjacent-vs-target skill, MathJax-safe JSON/HTML, ID and scan-page validation, schema compatibility, and a complete synthetic request-to-return round trip. Preserve legacy request/returns and isolated teacher scoring and no mastery writes.
7. Deliver **ONE tested Curriculum Transfer schema 3 ZIP** for the exact files changed, with correct verified existing SHA guards (learn from the earlier failed stale-hash transfer). No component downloads, no Git writes/commits/sync. Include succinct install/test notes and distinguish synthetic tests from unverified physical Mac scanning.
8. Teacher installs the ZIP using `Apply Curriculum Transfers - Local Only.command`, generates a **new** AI Request ZIP from the current scan, and sends identical requests to **two fresh independent conversations** (ChatGPT and Claude). They should receive no additional detailed grading instructions. The teacher compares results to an independently graded sample. Do NOT write the AI grading or begin unrelated Stage 2/3 work in the tool-improvement chat unless explicitly asked.

Out of scope: changing scoring to half steps, converting numeric scores to G/Y/R, last-eight Python mastery, 3-assessment threshold, current Quick Check difficulty selection, bank selection/questions, printable layout, lesson builders, historical grades, teacher overrides, guardian emails, automatic approval, new student-facing score reporting, and broad cleanup. Keep existing scan and teacher review paths intact.

## 8. Transfer/installation/privacy rules

- User's local GitHub workspace is mirrored to Google Drive; use the mirror for latest installed application files. GitHub is NOT the source for every local app.
- User alone manages GitHub Desktop. No GitHub writes, pushes, pulls, or automatic repository sync.
- `curriculum_transfer/3`: `TRANSFER_MANIFEST.json` plus `payload/<approved-root>/...`. Approved alias `algebra1_fourweek_tool` -> `Algebra1_FourWeek_Tool`, paths such as `app/fourweek_me.py` or `portfolio/fourweek_me.js`. Approved alias `maps_memories` -> `maps_memories` for THIS handoff file. Use `replace` only with verified current SHA-256; use `create` only for a truly absent file.
- The transfer package MUST NOT contain student names, IDs, contact records, private PDF scans, graded answer samples, or local Portfolio data. This handoff uses generic descriptions/aggregate metrics only. If teacher wants the real annotated photos embedded in a private request, they must remain locally private, not checked into repository code.
- Previous failure: the first MathJax transfer expected `server.py` SHA `e66acad...` but Mac had `128f261...` from the immediately preceding transfer; the corrected rebased package did not overwrite server.py. Verify all guards before packaging.
- Tests synthetic only; no claim that physical scan and MathJax performance are verified on the teacher's Mac.
- One authoritative GitHub Transfer ZIP download link at the very top and bottom of response; all explanation between. If only delivering handoff, package under `maps_memories` with schema 3.

## 9. COPY-READY NEXT CHAT PROMPT

Read `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_ME_NUMERIC_AI_CALIBRATION_REQUEST_NEXT_CHAT_HANDOFF_20261210.md` **completely**.

We are continuing our Algebra 1 Four-Week M&E 0-5/N AI grading CALIBRATION TEST. The 0-5 scoring scale is settled: **do not redesign it**. The teacher has now scored first-hour assessments and supplied six annotated teacher examples for scores 0 through 5. Strengthen the existing self-contained numeric AI Request so it embeds the teacher's six anonymized process-calibration examples, the 2-vs-3 borderline rounding-up preference, target-skill grading guidance, and faithful handwritten transcription instructions. **N must no longer automatically mean unreadable handwriting**: reserve N for genuinely blank/missing attempts; flag visible but ambiguous handwriting for teacher review and score only verifiable mathematical evidence.

Inspect the latest installed application and exact printed source-map pipeline through my connected Google Drive mirror. Preserve scanned papers, each student's exact personalized questions and solutions, all student/question/assessment IDs, the 0-5/N return contract, HTML/MathJax display, blind independent teacher scoring, and numeric AI comparison. Add focused regression tests for the revised guidance and compatible return import. Keep legacy G/Y/R/N grades and workflows unchanged.

Do **not** touch last-eight mastery, the 3-assessment threshold, current Quick Check difficulty selector, approved banks, historical grades, reporting, or unrelated tools. Do not synchronize GitHub. Build and test the narrow update, then deliver **one** correctly rebased `curriculum_transfer/3` GitHub Transfer ZIP. The goal is that I can install it, generate one fresh self-contained AI Request ZIP, and send it to separate new ChatGPT and Claude grading chats with no extra instructions.
