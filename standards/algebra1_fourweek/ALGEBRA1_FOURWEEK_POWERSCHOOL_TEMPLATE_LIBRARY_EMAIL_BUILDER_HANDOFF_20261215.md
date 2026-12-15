# Algebra 1 Four-Week: PowerSchool Template Library + Email Builder navigation

**Date:** 2026-12-15  
**Scope:** local-only PowerSchool PST workspace and safe blank templates; does **not** alter grades or connect to PowerSchool.

## Teacher directions completed

1. Rename `Email Progress Reports` to `Email Builder` in the Portfolio sidebar and screen title.
2. Place `Email Builder` above `Mastery Summary`, with new `PowerSchool` button between them.
3. Clicking `PowerSchool` opens in the **regular right-hand pane**, preserving the normal Portfolio navigation left.
4. Include template import (CSV/ZIP), reviewed import confirmation, blank template export, and approved current mastery grade export.
5. Automatically include every *reportable* learning goal with an installed PowerTeacher Pro assignment template. No assignment/date is invented for a goal without a template. Future template import expands eligible LGs.
6. Retain the **nine** supplied PST templates: LG 3.1, 3.2, 3.3 x 1st, 3rd, 6th Hour. Teacher said "eight" in a later message; source ZIP contains nine distinct valid PST CSVs. Original header metadata/due dates are preserved:
   - LG 3.1: 2026-11-20
   - LG 3.2: 2026-12-04
   - LG 3.3: 2026-12-11
7. For the transferred seed files, strip all student rows completely. They are **metadata-only template definitions**, not student data. This is necessary because the current `curriculum_transfer/3` contract prohibits student names, student numbers, and scores in transfer ZIPs.
8. On the first visit to PowerSchool, the local Python tool reads the existing authoritative private roster and creates the nine **complete blank-score student CSVs** under the teacher’s **local Google Drive** Data Folder, `~/Google Drive/My Drive/~Curriculum/__MAPS_Student_Data/PowerSchool Export Templates/ready_blank_scores/` (with supported alternate Drive for Desktop mounts). The transfer seeds eight-row assignment definitions under the approved local staging root; the application copies these safely into the actual Google Drive folder on first use.
9. Future uploaded templates are validated against the current private roster, and all Score column values are explicitly removed. Imported files are saved privately with history backups, not shipped through GitHub, and never automatically posted.

## Locked grading and data policy

- Grading authority remains the existing Python 0–5/N rolling-last-eight system. No new weights, cutoffs, or percentages. Use the established email/reporting `letter_grade` mapping, including `I` rather than `F`.
- `Too Soon` => **blank score**, never zero. Unreportable class/goal templates are not included in populated grade downloads but remain available via **Export Blank Templates**.
- All template CSVs use the official ID-keyed roster. Never match by nickname, silently modify student identity, or mix class periods.
- No PowerSchool API integration, automated posting, or change to previously posted grades.
- Teacher reviews the current assignment name/date/class and each import preview in PowerTeacher Pro.
- No student-specific data is in the Curriculum Transfer payload; it is generated within the private runtime from the student's current private roster.

## Current transfer file paths

Replacements (SHA-protected):
- `Algebra1_FourWeek_Tool/portfolio/index.html`
- `Algebra1_FourWeek_Tool/portfolio/portfolio.js`
- `Algebra1_FourWeek_Tool/app/server.py`

Creates:
- `Algebra1_FourWeek_Tool/portfolio/fourweek_powerschool.js`
- `Algebra1_FourWeek_Tool/portfolio/fourweek_powerschool.css`
- `Algebra1_FourWeek_Tool/app/fourweek_powerschool_workspace.py`
- `Algebra1_FourWeek_Tool/app/tests/test_fourweek_powerschool_workspace_20261215.py`
- `Algebra1_FourWeek_Tool/app/tests/test_fourweek_powerschool_menu_20261215.js`
- Nine seed metadata CSVs under the local staging root `Algebra1_FourWeek_Portfolio/Mastery_Evidence/powerschool_templates/`; the app migrates them to local Google Drive on first use
- This handoff.

## How to operate after installation

Run **Apply Curriculum Transfers - Local Only**, then **relaunch the working Algebra 1 Dock icon once** (Python server changed), and refresh Chrome with Command+Shift+R. Open **PowerSchool**. First use creates the nine blank-score CSVs in the private data subfolder, with all current official student IDs. No upload is required for LG 3.1–3.3. Use **Export Blank Templates** for blank scores, or **Export Current Mastery Scores** to build reviewed grade-filled PST CSVs. Both actions require a confirmation checkbox and do not alter PowerSchool. Import additional PST ZIPs/CSVs as you create more learning-goal assignments.

## Verifications

- Actual PowerSchool ZIP source contained nine 3-column PST CSVs, 25+23+30 student rows per LG. Every seeded metadata file preserved original seven assignment header lines plus the column headings and contained no student rows, names, IDs, scores, or private evidence.
- Synthetic Python tests: imported score clearing, duplicate/unknown identity refusal, preview confirmation/proof, blank full-row materialization, grade export, Too Soon blank, date preservation.
- JavaScript route/menu contract and interactive Chromium layout using synthetic data at three desktop widths.
- Transfer manifest schema 3 with SHA256 preimage hashes and approved local roots, exact local-only installation simulation before delivery.

**One-source rule:** treat connected Drive mirror as latest installed source, not earlier delivered ZIPs. Previous failed transfer packages are not authoritative. No Git writes are performed by the package.
