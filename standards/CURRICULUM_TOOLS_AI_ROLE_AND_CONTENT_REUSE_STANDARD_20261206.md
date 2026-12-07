# Course Tool AI Role and Approved-Content Reuse — Locked Design Standard

**Recorded:** December 6, 2026  
**Status:** LOCKED DIRECTION / DESIGN AUTHORITY; implementation must be verified in each actual tool  
**Scope:** Algebra 1 Four-Week Tool, next-semester course builds, and future course-level teacher tools when the course framework does not explicitly require a different arrangement.  
**Pilot companion:** `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_BIG_PICTURE_20261206.md`, Section 8A.

## 1. Intended operating model: local tools for routine work, AI for judgment

After a course tool is fully built, a teacher should not need AI for routine worksheet assembly, daily lesson generation, personalized practice, warm-ups, assessment packaging, number swaps, answer keys, scoring arithmetic, or report preparation. Repeated work is an application/Bank/approved-template responsibility. Teacher control remains intact.

**This is a future operating requirement, not a claim that every current component already works.** Record actual integration and QA status for each course separately. A student-facing online website may require internet access to receive content; "offline-first" means no generative AI service is necessary to produce or select routine approved content, not that an online website is magically offline.

## 2. Existing canonical content first — HARD

The Course Framework/Assessment Plans owns what is taught and assessed. The canonical, reviewed Banks and approved templates own reusable content. Deterministic JavaScript/Python tools may select, reorder, adapt the display, and instantiate **explicitly permitted** numeric/context parameters while preserving the family learning job, mathematical correctness, answer, difficulty, source provenance, and identity. Existing registered graph, MathJax, layout, and print tools must be reused where applicable.

A Bank contains meaningful authored families and validated variant rules; it need not list every finished numeric version in advance. A safe deterministic instantiation of a teacher-approved family remains reuse of already-created content. If a new question changes the reasoning, evidence job, representation demand, or unvalidated parameters, it is **new content**, not a silent swap. Route it to authoring and review before ordinary use.

**New content is first a candidate.** AI may propose novel families and materials, but neither a content review screen nor automated correctness QA grants teacher approval.

## 3. Practice Builder and Personal Practice — HARD, explicit decision

**The Practice Builder and the Personal Practice website both pull from already-created, teacher-approved Practice Bank content.** That includes existing authored families, already validated versions, and only deterministic, rule-bounded number swaps that preserve the approved mathematical task. Both experiences may select questions for different taught skills, student needs, practice repetitions, or teacher-declared purposes; they must preserve learning-goal/skill provenance and appropriate prior-teaching eligibility.

**No AI call is required or allowed as a hidden routine question writer during ordinary Practice Builder creation or Personal Practice sessions.** Do not improvise replacement problems merely to make content appear fresh. If the approved bank lacks an appropriate family, expose a missing-content need for later teacher/AI authoring and review, rather than silently publishing an unreviewed item.

**Practice is strictly practice.** The Practice Builder, Personal Practice, practice worksheets, stations, task cards, projected practice, student games, and similar practice activities do **not** automatically or implicitly produce scored Portfolio evidence. Personalization does not turn practice into an assessment. Student identity and private Portfolio data must never be published merely because content is served through a public GitHub Pages site.

The teacher/website workflow may publish approved practice content to student-facing pages; hosting, synchronization, and access-control mechanics are separate implementation responsibilities. Do not require a live generative model to personalize or deliver a routine question.

## 4. Daily instructional assembly and assessment creation

**Local deterministic assembly from approved material:** warm-ups and cumulative spirals, Notes/Examples/You Try It, worksheets, task cards, stations, rounds, projection sets, study resources, student practice, formatted diagrams/graphs and answer keys, as appropriate to the specific course. Course-specific source selection, taught-skill sequencing, and teacher choice override generic rotation.

**Assessment Builder:** use teacher-approved Assessment Bank families and their verified equivalent forms, retaining exact source IDs, variant IDs, assessment-run IDs, answers, and review/eligibility flags. A newly authored AI question does not become official graded evidence until it is reviewed and explicitly admitted by the course's assessment workflow. Practice-family inclusion never implies assessment eligibility.

## 5. Grading and Portfolio — separation of responsibilities

**AI's principal recurring role:** interpret scanned handwritten student work, evaluate mathematical reasoning against the real question and rubric, propose question-level evidence and helpful feedback, and signal uncertainty or ambiguous scans for teacher review. Preserve the original assessment scan, student-work provenance, question identity, and audit trail. AI may assist; it does not unilaterally create or publish a student's official grade.

**Teacher's role:** approve canonical material, review/override questionable evidence, set instructional priorities, and explicitly control official sharing/publishing/export.

**Python/local rules' role:** after evidence has passed the course's approval and review gates, apply that course's **already-approved deterministic** G/Y/R/N scoring, reach/eligibility definitions, rolling windows, progress calculations, and reporting logic. AI does not decide weights, thresholds, grade transitions, or when an unreviewed response is counted. No cross-course numeric threshold is specified here: those belong to each course's current grading authority.

**Portfolio-driven retrieval:** the local application should use verified history to select review priorities among previously taught skills, assemble eligible questions from existing Banks, and prepare reports. AI can help interpret broader classroom patterns when explicitly requested; it should not be needed for daily selection or calculation. Privacy and teacher disclosure gates apply to all reporting channels.

## 6. Legitimate AI uses after the system is complete

AI is appropriate for: designing **new** question families, contexts, lessons, labs, simulations, and novel instructional approaches; semantic/pedagogical quality passes on candidate material; investigating unusual learning barriers and recommending reteaching options; interpreting actual handwritten assessment work; and helping maintain, repair or extend the tools. Teacher review, exact source identity, and approved transfer/repository promotion remain necessary.

An explicitly teacher-requested custom material may use AI even if a local template also exists, but that is an exception by teacher choice, not the default engine for recurring artifacts.

## 7. Anti-drift test before implementing a feature — HARD

1. **Reuse first.** Can the existing framework, approved Bank family, validated variant rule, template, and deterministic renderer perform the job accurately? If yes, do that locally without an AI dependency.
2. **Judgment boundary.** If the job needs novel curriculum design or genuine interpretation of non-machine-readable student reasoning, use AI assistance with appropriate teacher review; distinguish candidate work from approved work.
3. **Protect the evidence boundary.** Practice remains practice; assessment requires independent evidence eligibility, stable provenance, and reviewed actual student work. AI cannot manufacture evidence.
4. **Protect data.** Keep contact details, scans, Portfolio records and student grades in authorized private systems. No automatic publication of private information to student/public websites.
5. **Verify reality.** Describe a connection as operational only after testing it end-to-end. A planned or copied module is not a finished working integration.

## 8. Authority and implementation note

This standard records the agreed role boundary. It **supplements**, rather than replaces, `memories/Curriculum_Philosophy.txt`, the live canonical question-structure authority, current Course Framework/Assessment Plans, Bank Consumer Contract, and the course's specifically locked grading/Portfolio rules. Do not override a more recent explicit teacher decision or modify course-specific grading math by generalizing a pilot example.

For the December 2026 Algebra 1 Four-Week pilot, historical scan/Portfolio translation and production grading/report integration are still planned work; approved bank content and review displays alone are not proof of full operation. Future implementation should report the actual tested status separately.
