# Algebra 1 Four-Week Pilot — NEW CHAT HANDOFF

**Prepared:** 2026-12-06  
**Purpose:** Let a new conversation resume immediately without trying to reconstruct several hours of decisions.  
**Required first companion read:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md` (this transfer creates it).

## First action in a new conversation

1. Read this handoff and the Big Picture companion **in full**, then read the locked December 5 grading/progress policy and relevant bank contract. Use connected Google Drive mirror for the *live* source tree.
2. Confirm briefly that you understand the **current step**: **Chapter 3 Question Bank inspection**. Do not ask to reapprove the curriculum, folders, practice boundary, grader or work order.
3. Inspect live `~/GitHub/Algebra1_FourWeek_Tool/banks/` (mirrored to Drive). Compare with original `~/GitHub/CPM_Tools/banks/` only where needed. Look at **Practice**, **Assessment**, **MC**, **Extensions**, **CPM Review & Preview**, **family IDs**, **variants**, **answers**, **approval status**, **LG mapping**, **CSS/MathJax**, and previous Chapter 3 QA notes.
4. Report the most important concrete Chapter 3 issues and recommendations **one at a time**, referencing source files; teacher has said Chapter 3 needs a little repair but has not specified the defects yet. **DO NOT implement fixes or start Chapter 4a/5a banks before teacher reviews the findings.**

## Essential settled decisions

- **One discussion topic at a time**. The teacher gets lost when presented with many parallel topics. No reflexive clarifications about previously settled matters.
- **Practice is strictly practice, never graded Portfolio evidence.** This includes personalized practice and student site practice. Do not reopen this discussion.
- **Work order**: (1) Chapter 3 bank audit/fixes, then structurally matching 4a/5a banks; (2) translate/regrade historical Portfolio data to verified per-question evidence; (3) only then improve Assessments picker/Builder; (4) connect new Python grading and Learning Progress reporting. Never reorder #2 and #3.
- **Curriculum**: Ch 3 (3 LGs) instruction done but reassessed; Ch **4a** linear relationships (8 new lessons, 2 LGs); Ch **5a** functions (6 new lessons, 2 LGs). All seven intended PowerSchool reporting goals. Do not confuse 4a/5a with original textbook Chapters 4/5.
- **Grading**: pilot-specific **15 reached questions** per goal, at least **3 independent assessments** before eligible, G=100/Y=60/R=0, N excluded, last 15 reached for numeric average, full history retained. General locked December 5 simulator uses 25/20/15 by introduction timing; pilot's 15 is a **teacher-specified local override**, not global replacement. Do not revive obsolete November per-Quick-Check color aggregation or grade transition ladder.
- **Bars**: reporting artifact; teacher is verifying half-bar behavior. Never derive grades from bars or invent automated half-bar changes. Do not invent numeric-to-letter cutoffs.
- **Historic evidence**: original scanned work from earlier Chapters 1/2/3 and last week's linear-relationships assessment can be reviewed/regraded after seven pilot LGs are set (they are). Keep source provenance, explicit assessment identity, duplicate protection, teacher-reviewed inclusion; no silent migration.
- **Do not reinvent tools**: original CPM Tools modules copied. App starts and has Dock icon. Eight selected modules are Planner, Assessment Plans, Modified Lesson Builder, Visuals & Printables, Assessments, Question Banks, Mastery & Evidence, Course Setup. Feature-specific fixes later, not wholesale rebuilding.
- **Assessment Plans**: UI now shows only Ch 3/4a/5a. Ch 3 preserved; 4a/5a contain approved I Can lessons. An expanding/I Can improvement transfer was issued; don't assume the latest exact transfer was installed without checking. The teacher showed the three-chapter sidebar and a Chapter 4a view.
- **Storage**: separate sibling folders under `~/GitHub/` named `Algebra1_FourWeek_Tool`, `Algebra1_FourWeek_Portfolio`, `Algebra1_FourWeek_Contact`. Portfolio and Contact contain private data, NOT GitHub public repos. Finished lessons remain in Drive `~Curriculum/__MAPS_Courses/Algebra 1/`; public agenda, practice/personal pages live in existing `~/GitHub/algebra/` published by teacher via GitHub Desktop. `maps_memories` is policy/memory source. No assistant GitHub writes.
- **Delivery**: When files are eventually changed, provide one fully QA-checked GitHub Transfer ZIP, Local Only, exact curriculum_transfer/3 manifest; link at both ends. No individual source file cards unless teacher specifically requests.

## What has already happened this chat

1. Teacher approved separate four-week app and blank-state future semester curriculum; three new sibling folders installed.
2. Copy-first app transfer initially failed due to overbroad JavaScript rewrite; small repair installed; app successfully opened in browser (screenshot). Dock app launcher/icon installed.
3. Assessment Plans transfer added Ch 3/4a/5a, teacher confirmed new sidebar screenshot. A second transfer opens supporting skills and lessons by default and makes all 14 new 4a/5a lesson descriptions start `I can`; exact installation after that transfer not confirmed.
4. Teacher decided **bank before Portfolio**. Assistant incorrectly proposed assessment picker changes right after banks; teacher corrected: **historical Portfolio translation comes before picker repairs**.
5. Teacher explicitly pointed out drift from creating Quick Checks outside the working system. Intended future workflow is approved Assessment Bank -> Builder selects identifiable reviewed questions -> scan and review actual assessment -> private Portfolio evidence -> Python grade and report. Personalized practice is not evidence.
6. Teacher asked to solidify the philosophy and memory with this Big Picture record and start a new chat before running out of conversation context. This transfer **only creates documentation** under maps_memories. No app, grades, banks, or private student data change.

## New chat ready-to-paste instruction

> Read `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md` and `ALGEBRA1_FOURWEEK_NEXT_CHAT_HANDOFF_20261206.md`, then the December 5 locked grading handoff and the Algebra 1 bank consumer contract. We are at **Chapter 3 Question Bank inspection**, BEFORE historical Portfolio translation and BEFORE Assessment Builder changes. Practice is strictly practice. Inspect the latest mirrored pilot bank and original source/QA files, report concrete issues one at a time, and do not change files yet. Do not reinvent tools or reopen settled decisions.

## Key file references to locate

- `maps_memories/standards/portfolio_grading/ALGEBRA1_GRADING_AND_LEARNING_PROGRESS_LOCKED_20261205.md`
- `memories/Curriculum_Philosophy.txt`
- `ALGEBRA1_BANK_CONSUMER_CONTRACT_20261122.md` (find via Drive title; exact folder should be verified)
- `CPM_Tools/banks/data/ALG1_BANK_CONSUMER_CONTRACT_V1.json`
- `Algebra1_FourWeek_Tool/banks/` and `CPM_Tools/banks/` (read original, edit pilot only when approved)
- `Algebra1_FourWeek_Tool/data/fourweek_assessment_plans.json`
- `Algebra1_FourWeek_Tool/assessment_plans.js`
- `CPM_Tools_2/pilot/rolling.py` and source snapshot named by December 5 handoff

**STOP POINT FOR NEXT CHAT: inspect Chapter 3 bank; no other implementation until discussed.**
