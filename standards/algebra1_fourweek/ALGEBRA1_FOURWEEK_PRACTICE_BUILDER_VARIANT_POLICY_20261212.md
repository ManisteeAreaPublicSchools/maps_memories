# Algebra 1 Four-Week: Practice Builder and Assessment-Derived Practice Variant Policy

**Authority date:** December 12, 2026 (America/Detroit)
**Status:** TEACHER-SETTLED design direction. LG 3.1 numeric reserve is the first pilot. Student Practice Builder changes are NOT part of this transfer; obtain teacher feedback on the pilot before expanding the implementation or locking additional interface details.
**Scope:** Chapter 3, Chapter 4a, Chapter 5a and later Four-Week Learning Goals. This policy supplements and, where newer and directly applicable, supersedes older lesson-first or independently-authored-only Practice Builder plans. Preserve all current Assessment approvals, archived source records and private evidence.

## Why these two banks exist

1. **Assessment Bank** holds teacher-approved, mathematically checked, independent mastery-style question families organized by Learning Goal and Easy/Medium/Hard, plus optional Extensions. The teacher has explicitly welcomed familiar mathematical structures appearing in voluntary Practice and Quick Checks. Reuse approved mathematical task designs; avoid identical numeric versions between use cases.
2. **Practice Bank** holds scaffolds, prerequisite skills, multipart method-building, error analysis, worthwhile Explore tasks, and constructive Extensions. Its five categories remain **Level 1, Level 2, Level 3, Explore, Extension**. Supporting Skills and Methods are the blueprint for targeted additional questions; they are metadata, not an extra navigation layer. Explore invites noticing, testing, conjecture and explanation. Extension invites design, reverse engineering and connections. Practice may draw on and combine mathematical structures of multiple approved Assessment families, with different numeric values.
3. The Practice Bank is especially valuable for intervention groups, instruction, projected classroom problem sets, and discussion. Independent Practice Builder questions should mostly provide the student's chosen level of assessment-aligned work, with a useful scaffold first.
4. No automatic Practice scoring is independent mastery evidence. The existing eight-question formative Quick Check can feel like additional practice, but it remains independently attempted, teacher-reviewed M&E evidence under existing scoring and rolling-history rules. Do not alter that distinction or selection logic without an explicit later task.
5. Authentic CPM textbook Review & Preview is not part of this new Practice-Bank authoring workflow.

## Teacher-settled Student Practice Builder target (FUTURE IMPLEMENTATION)

- Student selects **Learning Goal** and **Level 1, Level 2, Level 3, or Extension**. Explore is available for purposeful teacher-led work, but not a routine level in the default four-question independent selection.
- Default independently generated assignment contains exactly **four complete questions / families** in this order: **question 1 from the approved scaffolded Practice Bank**, then **questions 2, 3 and 4 from three distinct approved Assessment-family mathematical structures**, using their reserved Practice-only numeric variants at the student's chosen level. Keep multipart Practice family parts together as one question.
- Do not silently count a/b/c subparts as separate questions. Prefer distinct source Assessment families. If there are fewer than three distinct eligible Assessment families, handle the shortfall explicitly (message or teacher-approved rule), not by silently changing the student's chosen level, selecting an unapproved family, or reusing the same family indiscriminately.
- For the chosen level, use the same numbered Level 1/2/3 mapping as Easy/Medium/Hard for Assessment-derived tasks. Extension uses approved optional Assessment Extensions with appropriate Practice scaffolds; do not insert a Hard task while pretending it is an Extension.
- Preserve present working Print/PDF, Notability, New Version, Solution and student-access features; the selection UI must be updated from any earlier lesson-first implementation in a separate, explicitly requested Builder work phase.
- The first Practice question should ideally address a relevant Supporting Skill or misconception, but do not quietly introduce AI-generated unreviewed student questions or automatic M&E-driven intervention now. Future student-aware targeting requires separate review.
- Continue using deterministic, teacher-reviewed bank content and validated numerical variations only. No freeform live-generated exercise text.

## 24-variation use boundary

- For each approved Assessment family targeted for expansion, preserve **original versions V01-V12 absolutely unchanged**: IDs, questions, answers, worked steps, verification, teacher approvals and printed-source-map references. These remain available to Quick Checks, Checkpoints and Tests only under their preexisting eligibility rules.
- Create **new V13-V24** as mathematically equivalent, parallel numeric tasks within the same approved structure, with independently checked answers and worked solutions. They are **reserved for Practice**: the future Student Practice Builder, teacher-projected sets, and targeted interventions.
- To avoid changing the existing 12-version Quick Check/approval/renderer contracts, store extra versions in a **separate `practice_variants` array** on each already-approved Assessment family, not appended to its `variants` array. Use immutable unique IDs suffixed `-V13` ... `-V24`; include `assessment_eligible: false`, `reserved_for: practice_only_versions_13_24`, and a clear not-yet-published status. This first pilot does **not** enable student access until the subsequent Practice Builder feature is tested and teacher-reviewed.
- A family may still show 12 in the existing Assessment viewer because that viewer intentionally reads `variants`; do not misrepresent that as 24 Quick Check choices. Later build an explicit teacher preview for V13-V24 as part of the Practice Builder integration if needed.
- Teacher approval of an original family remains FINAL approval of its reviewed mathematical task structure. Do not ask to reapprove the original family merely because new independent numeric Practice versions were added. Review new content and pilot behavior as appropriate before student release; fix any identified mathematical or instructional errors.
- The existing Assessment Bank contains confirmed source answers/solutions but a later **Photomath-style detailed-solution presentation** is planned. Recheck those old solutions when that phase begins; do not claim previous answer keys were comprehensively reviewed just because the family was approved.

## Other use cases (teacher preference, NOT rigid global percentages)

- **Classroom projection / whole class:** favor Practice Bank teaching material, with approximately three Practice questions and one Assessment-derived Practice-reserved question when useful. The teacher can change the mix and may not need Assessment-derived items when the Practice material is strong.
- **Intervention time:** heavily favor Practice Bank scaffolds, focused misconceptions and a concluding independent check when useful. It is not necessary to enforce a fixed 3:1 mixture.
- **Practice Builder:** settled *default* is one Practice Bank item first and three Assessment-derived V13-V24 items, at the student's selected Learning Goal and level.
- **Quick Check:** original reserved assessment versions V01-V12 and existing teacher/grade protections; NOT the new Practice reserve.

## LG 3.1 initial pilot and future workflow

- Source `Algebra1_FourWeek_Tool/banks/data/ALG1_CH03_FAMILY_SETS_V2.json`, live SHA-256 at pilot start `2ad0260f9d2fe2aba238ef87ea05ab6a3430e9e5a0ee3ed2f9c909ca9b243a1f`.
- Exactly **24 teacher-approved Assessment families** were confirmed: **20 core** (7 Easy, 6 Medium, 7 Hard) and **4 optional Extensions** (including the teacher-approved H-A05 Extension). Each had 12 existing Assessment versions. One rejected Extension remains archived and is NOT expanded.
- The first transfer creates **288 new reserved Practice numeric versions** (12 per approved family), mathematically audited independently. Neither the current published Student Practice Builder nor the existing selection/approval code is changed by this phase. The existing original 288 versions remain intact.
- After LG 3.1 MathGPT Practice Bank questions are curated for intervention/scaffolding, **ask the teacher how the first Practice Bank and student Practice Builder pilot went**: scaffold quality, assessment preparation, mix, level selection, usability, solution presentation, and whether the 24-variant boundary worked. Only then finalize cross-chapter software and contract changes; do not prematurely claim student-facing implementation complete.
- Future Learning Goals: read this standard, the freshest Curriculum Philosophy and amendments, actual Assessment Plan and Skills and Methods list, current bank and Practice Builder consumers, existing teacher approvals and standards, and the `curriculum_transfer/3` contract. Reuse strong approved content, preserve historical data and IDs; return a single tested local-only GitHub Transfer ZIP with SHA-256 preconditions. NEVER modify GitHub or synced Drive automatically.

## Non-negotiable regression boundaries

Original 12 Assessment variants, assessment eligibility/approval, LG and difficulty placement, all other Learning Goals, student records, historical personalized source maps, scans, M&E numeric scores/rolling mastery, Quick Check adaptive selector and PDF layout, existing teacher-review controls, and approval rules are not modified by the LG 3.1 practice-reserve step.
