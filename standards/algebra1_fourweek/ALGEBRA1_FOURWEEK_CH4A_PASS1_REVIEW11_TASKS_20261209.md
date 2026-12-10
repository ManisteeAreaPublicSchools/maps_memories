# Algebra 1 Four-Week: Chapter 4a editorial Pass 1, Review11 approvals and task register

**Prepared:** 2026-12-09 (America/Detroit); source mirror checked after the 2026-12-09 21:24:13 local transfer.
**Basis:** `ALGEBRA1_FOURWEEK_CH4A1_COMPLETE_HANDOFF_MASTER_TASKS_20261209.md` (full consolidated master, not the superseded partial handoff); `QUESTION_BANK_THREE_PASS_QUALITY_STANDARD_20261206.md`; Review11 exported 2026-12-10T02:26:13Z.
**Scope:** Eight Four-Week Chapter 4a (LINEAR RELATIONSHIPS, not CPM original Chapter 4 systems) lessons, 4a.1.1 through 4a.2.4. This is EDITORIAL Pass 1 only, with basic smoke checks for Pass 2 and 3. No course grading or Python selector changes.

## Installed source and approval outcome

- Verified mirror v12 bank: `20261209-ch4a-lg42-practice-review10-12-variations-approval-pending-v12`, SHA-256 `4138a7e29525117437063ab80149f1ecb55227ba291b39301375c3204b7ab1d4`. The matching Review10 transfer log reports successful installation and post-apply verification.
- Review11 teacher JSON: exactly 29 approvals, 0 Needs Changes, 0 new-family requests; all 29 IDs and their reviewed variation IDs matched the v12 source.
- The replacement v13 bank contains 54 active Practice families: 25 LG4a.1 and 29 LG4a.2, all teacher-approved at the family and variation review gate. LG4a.2 contains 348 approved practice variations (12 per family). The source content, answers, worked solutions, IDs and retired archives remain unchanged by these approvals.
- All 117 Assessment families, including all 30 approved Assessment core families, are byte-for-byte equivalent as parsed objects before/after approval; their approval and eligibility states are unchanged.
- Practice is NOT Quick Check evidence. `assessment_eligible` remains false. The student Practice Builder's new LG/Level integration is a SEPARATE pending task and was NOT implemented by this transfer.

## Pass 1 source coverage (current mirror, actual opened source)

Eight lesson records were inspected per component. `PASS` means editorial/classroom review of the currently available source; NOT independent math certification or final print certification. `REPAIRED` refers only to the listed editorial changes. `N/A` is not a missing review claim.

| Lesson | Warm-Ups / spirals (2 families each) | Launch (3 options each) | Notes (1 record each) | Example/You Try It (3 pairs each) | Practice | Assessment | Smarty Pants (3 options each) |
|---|---|---|---|---|---|---|---|
| 4a.1.1 | PASS | PASS | PASS | REPAIRED: independent YTI data | LG4a.1 25 approved shared | LG4a.1 13 core approved shared; MC/ext pending | PASS |
| 4a.1.2 | PASS | PASS | PASS | PASS | LG4a.1 shared | LG4a.1 shared | PASS |
| 4a.1.3 | PASS | PASS | PASS | PASS | LG4a.1 shared | LG4a.1 shared | PASS |
| 4a.1.4 | PASS | PASS | PASS | PASS | LG4a.1 shared | LG4a.1 shared | PASS |
| 4a.2.1 | PASS | REPAIRED: repeated tank context | PASS | REPAIRED: repeated tank context | LG4a.2 29 approved shared | LG4a.2 17 core approved shared; MC/ext pending | REPAIRED: repeated tank context |
| 4a.2.2 | PASS | PASS | PASS | PASS | LG4a.2 shared | LG4a.2 shared | PASS |
| 4a.2.3 | PASS | PASS | PASS | PASS | LG4a.2 shared | LG4a.2 shared | PASS |
| 4a.2.4 | PASS | PASS | PASS | PASS | LG4a.2 shared | LG4a.2 shared | PASS |

The actual inspected sources include `banks/data/ALG1_CH4A_FAMILY_SETS_V1.json` (54 active Practice, 30 approved core Assessment, 24 optional MC, 16 optional Assessment extensions, plus archives); `banks/algebra1/launches/chapter4a.json` (24 launch options); `banks/algebra1/ex_yti/chapter4a.json` (24 example/YTI pairs); `banks/algebra1/smarty_pants/chapter4a.json` (24 choices); the eight embedded 4a Notes records in `banks/component.html`; `banks/algebra1/warmups/spiral_families.json` (16 4a spiral families and their per-lesson Q3/Q4 links); and the Warm-Up base `data.json`. Chapter 4a teaching resources are teacher-authored and influenced structurally by source CPM Chapter 2, NOT claimed as authentic CPM 4a Review & Preview originals (N/A).

## Editorial repairs in teacher-pending instructional banks

1. `ALG1-EXYTI-4a.1.1-A`: the nonlinear Table Q was identical in the worked Example and independent You Try It. The You Try It now uses y=1,3,7,13 for x=0,1,2,3; its independent differences are 2,4,6. The answer remains: Table P linear; Table Q nonlinear. Kept approval pending.
2. `ALG1-LAUNCH-4a.2.1-C`: replaced another draining-water-tank context with two help-desk waiting lines at different service rates; retained the investigation, 18-minute phase structure and mathematical crossing/depletion times. Kept pending.
3. `ALG1-EXYTI-4a.2.1-B`: replaced the repeated draining-container context with two flyer stacks distributed at different rates. Changed labels, units, prompts, worked reasons and answer text consistently; numeric rate and starting-value calculations unchanged. Kept pending.
4. `ALG1-SMARTY-4a.2.1-C`: replaced yet another water-container context with two ribbon rolls consumed at constant rates, maintaining the constraint that negative remaining lengths have no physical meaning. Kept pending.

These are editorial repairs to four options out of the 24 launch, 24 EX/YTI, and 24 Smarty choices. No other lesson options were changed; none was silently auto-approved.

## Evidence, limitations, and issues reserved for a later decision

- Source comparison checked 286 preserved Chapter 4a family IDs and 3263 distinct historical/active variant IDs. Editorial scans of active Practice and Assessment found no blank prompts, missing answer/solution fields, or exact raw HTML duplication within an active family. The 29 Review11 approved families retained the same 348 question/answer/solution triples. The teacher-approved seven-structure LG4a.2 design is intact.
- One protected LG4a.1 Extension is long (96 student-visible words); its three forms make a coherent constructed challenge. Retained teacher approval rather than shortening it silently.
- Water/tank contexts still occur in already approved Assessment core variants and in two *teacher-pending* Assessment optional families (LG4a.1 MC F11; LG4a.2 Extension F08). They were NOT changed in this transfer because Assessment content and its independent review are protected. If a later teacher review addresses assessment extras, vary these settings instead of reusing a tank family. This is an explicit editorial watch item, not a claim they are newly approved.
- Some already-approved LG4a.1 Explore/Extension/other families contain fewer than twelve versions. The newer default is 12 genuinely valid variants for NEW/reworked families, but these older approved questions were not padded or silently reapproved. Future expansion would be a separate teacher-review change.
- Source-authored Warm-Up tasks are lesson-linked and use the existing Q3/Q4 routing. The current Warm-Up/assembler and student Practice Builder selection were inspected for contracts, but a complete independent assembled-lesson print run is NOT part of this Pass 1; it belongs to the separate integration task / Pass 3.
- Pass 2 remains an independent all-variants mathematical and answer/solution verification across all components. This Pass 1 tested the changed YTI differences, launch waiting-line crossing and physical-domain values, EX/YTI rates and Smarty ribbon crossing independently as universal smoke checks; it is not full Pass 2 certification.
- Pass 3 remains full MathJax, graph/table, desktop/mobile and duplex/print presentation certification for changed components. This pass checked JavaScript-free JSON integrity and a Chromium teacher-review smoke test, not every assembled student lesson or Mac print route.
- Successful isolated Chromium browser test: LG4a.1 `25 approved / 0 pending`, LG4a.2 `29 approved / 0 pending`, Level 1/2/3/Explore/Extension counts, 12-version swap, local review-vs-installed distinction, Review JSON export and no JavaScript exceptions. This does not imply installation on the teacher's Mac.

### Locked question-writing reminders

- Student question states the task only. Don't give away the deciding method (`Do these ordered pairs all lie on one line?` stands alone). Solutions may teach the strategy.
- For graphs, do not name marked points A/B in new Practice; keep useful grid and points. Distinctly label comparative *models* only when needed.
- Avoid recycling water tanks/rental fees as decorative contexts. In situation families each parallel version has a genuinely different scenario; make values physically reasonable.
- Seven core equation-writing structures apply at every 4a.2 numbered level: (1) slope/intercept, (2) graph, (3) table, (4) pairs including intercept, (5) one point plus intercept, (6) increasing situation, (7) decreasing situation. Level 2 additionally has four teacher-requested families. The student response is the equation, without hinty second parts.
- Numbered levels: Level 1 Easy integer slope/intercept, nonzero intercept, no horizontal line, 2-point pair; Level 2 Medium fractional slope, uneven x steps and vertical/zero-intercept tables; Level 3 Hard mixed conditions, integer table/pair y-values and out-of-order x inputs. Explore/Extension ask for genuine construction, counterexample, reverse engineering or comparison.
- Twelve meaningful parallel variations per newly authored/reworked Practice family is the default. Numbers are parallel swaps, never hidden difficulty levels. Do not pad with duplicates.
- LG -> Level 1 / Level 2 / Level 3 / Explore / Extension; Apply is a type/tag, not another tier. Skill IDs may support targeting, not menus.
- Approved Practice stays Practice-only; independent approved Assessment feeds Quick Checks. Never change scans, AI return grading, teacher review, rolling last eight reached eligible items/LG, private reporting, duplex four-question-per-page print, email/manual-send or historical evidence in a bank quality pass.
- Only the teacher installs this curriculum_transfer/3 ZIP and manages GitHub Desktop. Never write/sync GitHub or Drive directly.

## Full consolidated task and reminder register (all 16 retained)

The December 9 complete master handoff remains authoritative for scope and historical details. This register changes only progress labels based on VERIFIED recent transfers and the current in-progress ZIP; an uninstalled ZIP is not an installed feature.

| # | Task | Updated status / next action |
|---|---|---|
| 1 | Chapter 4a.1 Practice rebuild | Completed and installed: 25 teacher-approved families in v12. No unsolicited rewriting. |
| 2 | Chapter 4a.2 Practice rebuild | Completed teacher Review11: 29 approved families, 348 variants; installation of v13 requires this ZIP. No more 4a.2 drafting requested now. |
| 3 | Chapter 5a Assessment and Practice rebuild | PENDING. Two LGs/six lessons; verify domain/range, mapping diagrams, nonlinear examples, open/closed graph endpoints. Teacher review required. |
| 4 | Student Practice Builder bank refresh and LG/Level integration | PENDING. Verify changes propagate; preserve offline swaps, answer steps, print and Notability, CSS, no Assessment-as-Practice. |
| 5 | Adaptive Quick Check per-LG Python difficulty selector | VERIFY before further work. Prior draft vs actual activation unclear; no implementation here. Preserve personalized 8-question paper workflow. |
| 6 | Photomath-style instructional solutions | FUTURE DISCUSSION. Return to a real bank problem and compare teacher-friendly worked steps, not mass rewrite. |
| 7 | Document approved Assessment/Practice bank architecture | PARTIAL: this Pass 1 report records the 5 categories and writing rules; full cross-chapter seven-progressions document remains pending. |
| 8 | GitHub hosting for bank resources/original HTML interactives | DISCUSSED IDEA, not authorized implementation. Public assets only, never student/teacher-private data. |
| 9 | PowerSchool LG weighting taper, Performance Tasks and exams | PARKED DISCUSSION. Equal vs slight declining LG weights; possible 10% task component only a proposal; midterm/final categories vs LG evidence and double-counting. NO formula or grade changes. |
| 10 | Historical Portfolio/contacts/course tool integrations | VERIFY remaining migrations. Keep M&E, duplex scanning, AI Return ZIP, rolling evidence, reporting, historical state and manual email intact. |
| 11 | Modified Lesson Builder 4a/5a and PDF | PENDING verification and source-faithful CSS/legibility fixes. Separate from bank Pass 1. |
| 12 | Physics Chapter 5 grading | Historic pending item; may be active/completed in separate Physics chat. Verify with teacher before marking done. |
| 13 | Next Physics lesson | Marked completed in Dec 9 master history; new Physics lessons only by request. |
| 14 | Algebra 1 classroom lesson build | Historic pending item, distinct from bank work. Verify if still needed. |
| 15 | Algebra 1 classroom grading | Historic pending item, verify current state before treating as due. |
| 16 | AP Calculus notes/teacher/assessment resource and pacing follow-up | Separate task: accurate 5.3/5.1 resource fidelity, HTML/PDF, teacher guide, CA materials and graphs; do not start automatically. |

**Next immediate review hinge:** teacher installs and verifies v13; review this Pass 1 audit and decide whether to proceed to Chapter 4a Pass 2. Do NOT silently execute Pass 2 or Pass 3. The PowerSchool item stays explicitly parked.
