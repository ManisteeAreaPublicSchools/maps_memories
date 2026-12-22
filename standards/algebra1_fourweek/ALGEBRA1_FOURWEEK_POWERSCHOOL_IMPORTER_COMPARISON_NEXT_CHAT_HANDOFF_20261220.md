# Algebra 1 Four-Week - PowerSchool template importer and grade comparison handoff

**Recorded:** 2026-12-20 (America/Detroit)  
**Status:** NEXT TASK, NOT IMPLEMENTED. Documentation-only handoff; no application, student, grade, PowerSchool, or Drive data changes.  
**Authoritative installation target:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_POWERSCHOOL_IMPORTER_COMPARISON_NEXT_CHAT_HANDOFF_20261220.md`

## 1. Teacher's explicit next task and intended outcome

At the next development session, implement BOTH of these inside the existing Algebra 1 Portfolio **PowerSchool tab/right-hand pane**:

1. **Permanent PowerSchool PST template importer repair**, accepting authentic PowerTeacher Pro CSV exports regardless of their downloaded filename, while validating their actual contents against the current private roster and approved Learning Goal catalog. Do not produce a temporary nine-file rename patch. Improve the normal import/export experience for future eligible assignments.
2. **Spreadsheet-style PowerSchool grade comparison/approval view**, showing each student's current PowerSchool assignment grade beside the M&E grade proposed for import, plus **current semester grade versus projected semester grade**, when a verified current gradebook snapshot and accurate semester calculation policy are available. Never invent a baseline or projection when missing.

Teacher wants to review the impact BEFORE downloading/importing to PowerSchool. No direct PowerSchool posting or grade changes. Keep the existing Portfolio navigation. This is one coordinated task, not two separate interface destinations.

The teacher explicitly asked: "is the importer repair a patch or a fix to make it easier to import export templates?" The required answer/implementation direction is **a durable importer design correction**, built around verified PowerSchool file contents, not manually renaming nine specific CSVs. It will support future files of the validated PST family, not claim universal compatibility with unknown PowerSchool exports.

## 2. Current actual user-supplied source CSVs - inspect before coding

Nine genuine PowerTeacher Pro export CSVs were uploaded in the current project conversation (available as attachments; seek the exact files in the conversation/Project or user's Drive mirror; do NOT ask for re-upload while accessible). They are NOT permissible transfer-payload data because they contain real student identifiers/names. Their **filenames only** may be quoted in documentation.

| LG | 25-row export | 23-row export | 30-row export | Original due date |
|---|---|---|---|---|
| 4a.1 | `4a1Lg_pst.csv` | `4a1Lg_pst (1).csv` | `4a1Lg_pst (2).csv` | 2026-12-18 |
| 4a.2 | `4a2Lg_pst.csv` | `4a2Lg_pst (1).csv` | `4a2Lg_pst (2).csv` | 2026-12-19 |
| 4a.3 | `4a3Lg_pst.csv` | `4a3Lg_pst (1).csv` | `4a3Lg_pst (2).csv` | 2027-01-08 |

Actual attachment check on 2026-12-20: each file has seven PowerTeacher Pro header rows and `Student Num,Student Name,Score` column headings, the indicated count of unique student IDs, blank score cells, `Score Type: GRADESCALE`, assignment name `4a.1 LG` / `4a.2 LG` / `4a.3 LG` as appropriate, and class metadata `Algebra I A`. Do NOT infer class hour from filename suffix, row count, order, or class label; identify the hour with exact ID/name matching against the authoritative private roster. Prior roster counts suggest 25=1st, 23=3rd, 30=6th, but treat that mapping as a claim requiring roster verification.

The observed UI error was: `Import failed: Use one LG_<chapter>_<goal>_<class>_Hour_PST.csv PowerSchool template.` The nine legitimate CSVs fail the importer's *filename* gate, before their metadata can be validated.

## 3. Existing application architecture (refresh from current Google Drive mirror)

Last inspected implementation, not an instruction to trust stale copies:

- `Algebra1_FourWeek_Tool/app/fourweek_powerschool_workspace.py`: `_identity(name)` uses strict `FILENAME` regex `LG_(3|4a|5a)_<goal>_(1st|3rd|6th)_Hour_PST.csv`; `_rows` requires exact assignment title `Learning Goal <lg>`; `_parse_import` verifies official roster, strips score data, fingerprints upload; `preview_import` and `apply_import` protect private templates, make history backups; `export` calls approved numeric mastery.
- `Algebra1_FourWeek_Tool/portfolio/fourweek_powerschool.js` and `.css`: existing import, export and imported LG list in the regular right-hand PowerSchool pane.
- `Algebra1_FourWeek_Tool/app/server.py`: existing `fourweek-powerschool-templates`, `fourweek-powerschool-import-preview`, `fourweek-powerschool-import-apply`, `fourweek-powerschool-workspace-export` routes. Review latest installed router before change.
- `Algebra1_FourWeek_Tool/portfolio/portfolio.js`, `portfolio/index.html`, `portfolio/portfolio.css`: host/navigation; keep visual contract.
- `Algebra1_FourWeek_Tool/app/fourweek_me.py`, `fourweek_me_reporting.py`, mastery/manual-evidence/report modules: authoritative 0-5/N rolling-last-eight scoring, minimum evidence gates, and established percentage-to-letter mapping.
- Existing synthetic PowerSchool tests, including `app/tests/test_fourweek_powerschool_workspace_20261215.py` and `app/tests/test_fourweek_powerschool_export.py`, plus current tests not named here. Check all latest tests.

The existing private Google Drive Desktop template library is `~Curriculum/__MAPS_Student_Data/PowerSchool Export Templates/`, with `ready_blank_scores/`. Nine original Chapter 3 templates (LG 3.1, 3.2, 3.3 x 1st/3rd/6th) are already installed and must be preserved. Do NOT overwrite teacher-created/previously imported templates without explicit conflict preview, revision backup and approval.

## 4. Permanent importer design acceptance criteria

- Parse authentic PowerTeacher Pro CSV assignment header and student rows **before** deriving a canonical private key; normalize only documented/safe assignment name variations (`4a.1 LG` and `Learning Goal 4a.1`), including valid currently approved chapter/goal identifiers. Preserve teacher's original assignment title, date, teacher, class, points, score type, and row order as appropriate in future export.
- Derive class period from the verified **private official roster and the full consistent student ID/name set**, not parenthesized filename numbering or file count. A wrong, unknown, duplicate, missing, ambiguous, or cross-period identity must produce a detailed safe error, not a silent guess. A class label shared across periods does not prove period.
- Accept multiple individual CSVs and one flat ZIP using existing safety limits and zip-slip checks. Detect duplicate goal/period assignment collisions and inconsistent assignment dates/metadata; preview conflicts and stop before any write. Clear imported Score cells (templates are not evidence imports); do not import unapproved grades.
- Generate internal canonical storage names only **after** content verification, with collision-safe identity; remember the original PowerSchool metadata. Make import repeatable/idempotent for the same valid template, with verified backups on replacement.
- Provide per-file validation feedback: original filename, detected LG, verified period, due date, student count, status and exact rejection reason. One bad file must not leave a partially changed template set; preserve atomic behavior and fingerprinted preview/apply.
- Retain Chapter 3 exports and new Chapter 4a templates, and make the same validated format work for future approved LGs without new filename hacks. Never invent templates for unconfigured goals.
- Export still produces PowerTeacher Pro-compatible CSV rows per LG/class, one reviewed ZIP. No API posting and no incorrect roster/period merges. Use current approved M&E only, `Too Soon to Grade` => blank (never zero), teacher-approved N excluded, historical grades untouched.

## 5. Spreadsheet-style comparison in the existing PowerSchool tab

Implement a separate **Compare Grades** section/view *within* the current PowerSchool page (normal Portfolio right pane), not an unrelated route or separate spreadsheet artifact. Prefer one table per class or filters: All / 1st / 3rd / 6th Hour, Learning Goal and changed-only. Show a clear freshness timestamp and source for each baseline.

For each verified student and eligible assignment, show at minimum:

- verified roster name/ID in the PRIVATE teacher app;
- period, LG, PowerSchool assignment title and due date;
- **current posted PowerSchool assignment grade** (from a separate verified PowerSchool gradebook or score snapshot, not guessed from blank templates);
- **proposed M&E grade** from existing Python-approved mastery; optionally percentage and letter when genuinely defined;
- change indicator (up, down, no change, new/blank, Too Soon), with safe sorting/filtering;
- a way to inspect planned updates, exceptions and unreportable grades before confirming export.

**Semester impact**: display old semester grade beside verified projected semester grade for each student, with delta, only if a genuine current PowerSchool gradebook snapshot plus assignment/category weighting, points, marking-period boundaries, existing exclusions, and all other relevant gradebook rules are accessible and reconciled. A PST assignment template with blank scores DOES NOT provide the current posted scores or semester grades. When inputs are missing or ambiguous, say `Current PowerSchool data not imported` or `Semester projection unavailable - grading policy not verified`; NEVER fabricate values or infer a semester formula from M&E alone. A dry-run preview must not alter any saved scores. If necessary, first implement secure import of a real PowerSchool gradebook snapshot and validation of official calculations; teacher approves any assumptions before numerical semester projections are enabled.

The grade comparison should be read-only until explicit teacher review. Export ZIP only after teacher action, and summarize number of changed/unchanged/blank assignments. The teacher manually imports to PowerSchool and reviews its native preview; local software never posts remotely.

## 6. Locked student safety and evaluation rules

- Preserve approved 0-5/N grading, last-eight scored questions per LG, source independence/minimum evidence, Level 3 record-only exclusion, manual evidence, teacher corrections, archived Quick Checks, snapshots, revisions, and Drive links. No recalibration, grading-policy modifications or period mixing.
- Maintain current approved letter grade mapping including `I`, not F; do not turn Too Soon or N into zero; no invented assignment/date, no auto-posting or retroactive grade changes.
- Student-specific CSV rows, student IDs/names, grades, roster exports and baseline snapshots are PRIVATE local runtime data, never GitHub or Curriculum Transfer payload. Synthetic fixtures only in repository tests.
- Read current Curriculum Philosophy and amendments, actual Assessment Plans / approved Demonstrations of Mastery, current Portfolio Visual Contract, Dec 9 master 16-workstream list and newer handoffs before code changes. Full source deep dive is mandatory, not based on this note alone.
- Read current `curriculum_transfer/3` contract and latest installed mirror files; only a single schema-3 GitHub Transfer ZIP for actual repository changes, without direct GitHub writes, commits, push or pull. Teacher syncs manually via GitHub Desktop.

## 7. Proposed development and QA sequence at next session

1. Read this complete handoff and nine real user-supplied CSVs; verify installed code & tests via mirror, not previous ZIPs. Confirm period mapping using official roster privately.
2. Write an acceptance matrix for all nine source files and future naming variations; check the date 2027-01-08 for LG 4a.3 is intentionally preserved.
3. Implement canonical content-derived template identity and assignment-title normalization without relaxing student matching. Preview/apply/round-trip tests using sanitized synthetic replicas, including collisions, partial batches, tampering and duplicate imports.
4. Inspect how the teacher can export **current** posted PowerSchool scores and semester grades, and whether official grading policy can be determined. Prefer an explicit safe snapshot import and understandable validation over guessing.
5. Implement spreadsheet-style comparison in the existing PowerSchool tab. Add unit, browser/UI, and synthetic end-to-end tests for current-vs-proposed values, Too Soon/N/blank, different periods, and accurate/unknown semester projections.
6. Run source-hash preflight, Mac/Python compatibility regression, current 3.1-3.3 template export regression, and validate one schema-3 GitHub Transfer ZIP. Report exactly what is verified synthetically versus on the teacher's Mac. No private data in transfer.

## 8. Separate paused topic - DO NOT IMPLEMENT in this PowerSchool task

A recent Quick Check design conversation proposed **SIX total questions**, with Q1-Q2 focusing on the lowest LG percentage and Q3-Q6 for randomized/coverage review; continue Level 1/Level 2 progression, no auto Level 3, rolling last-eight unchanged. This is DISCUSSION ONLY, not a Quick Check builder change and not a four-question plan.

## 9. New chat instruction

Use the companion `ALGEBRA1_FOURWEEK_POWERSCHOOL_IMPORTER_COMPARISON_NEXT_CHAT_PROMPT_20261220.md` as the copy-ready start. This handoff has no changes to student data or live application code.
