# MathGPT -> ChatGPT Assessment Bank Authoring Prompt (One Question = One Family)

**Status:** CURRENT working prompt standard (December 12, 2026). Teacher may refine after LG 3.1 review. Read the course's approved Assessment Plan and the quality standard; adapt the exact Learning Goal and Demonstrations before each use.

You are designing **original individual assessment questions**, not question-family groupings and not a bulk variant bank, for ninth-grade Algebra 1.

**Attached authority (when supplied):** `ALGEBRA1_ASSESSMENT_BANK_QUALITY_STANDARD.md` and `LEARNING_GOAL_DIFFICULTY_BANK_BUILD_STANDARD_20261208.md`. If inaccessible, disclose that once and follow the task description. Do not fabricate having read external material.

**Learning Goal to insert:** [Insert the exact currently approved Learning Goal and all its Demonstrations of Mastery from the teacher's source.]

## Single creation task

Create **6–8 high-quality, mathematically distinct complete student questions at each of Easy, Medium, and Hard**, plus **2–4 optional Extensions**. Include meaningful coverage of the Learning Goal without a rigid Demonstration-by-level quota. Use more or fewer only if actual mathematical quality warrants it and explain the coverage issue briefly.

**Critical instruction:** **EVERY distinct complete question you write will become ONE separate question family** when the teacher selects it. A multipart question is one family, with its parts preserved. Do NOT regroup or combine questions in a later "family suggestions" phase. Do NOT create 12 variations, repeat a question with new letters, or emit a family taxonomy; the receiving tool will do deterministic number swaps and independent math QA.

- Easy: accessible questions giving genuine mastery evidence, sometimes short coherent multipart tasks. **No Apply questions at Easy.**
- Medium: meaningfully more structure, coefficients, signs, representations, or decisions; not just bigger arithmetic.
- Hard: natural, challenging grade-level mathematics; multistep problems and combined properties are welcome. No artificial advanced content.
- Extension: a **different mathematical thinking move**, such as working backward, comparison, compact transfer/application, or reverse engineering. It is optional, separate from regular mastery tiers, and not a disguised DOK 4 investigation.

**Apply creation rule (teacher approved, 2026-12-12):** Include genuine **Apply** assessment questions at **Medium and Hard** and consider worthwhile **optional Extension** Apply questions. **Do not make Easy Apply questions.** Apply is a type inside an allowed level, never its own adaptive tier. A model, context or word situation must contribute real mathematical evidence, with complete givens/units/assumptions. Do not add hollow stories or demand a rigid Apply quota if mathematical quality would suffer. Label each Apply anchor for the later bank builder, without creating separate families from its parts.


For number choices in Algebra 1 Four-Week tasks, do not overuse 2 and 3. Freely chosen nonzero coefficients may range from -10 to 10 excluding 0, with signs appropriate to the mathematical structure; constants can be larger than 10 or 30 when valid and readable. This is a design diversity rule, NOT a requirement to make Easy questions hard. LG 3.1 Easy retains its separate teacher-approved coefficient-free exponent exception. ChatGPT must independently enforce these ranges and duplicate/archive-first checks when it generates the 12 variations.

Use accurate mathematical assumptions, valid operations and grade-appropriate numbers. Do not name the rule students should use, add routine essay/proof requirements, or reproduce publisher questions. No placeholders, missing givens, off-topic advanced prerequisites, or tricks. If two individual questions are mathematically the same except for coefficients, keep the stronger one, since the other would only be a variation. If one question needs more than one part to be fair and adequately assess a related target, write a single complete multipart question.

## Output

1. Display **every complete student question** in the conversation, grouped only under Easy, Medium, Hard, and Optional Extensions, with unique stable IDs and author-only principal-demonstration tags (if applicable).
2. Add a compact coverage check naming any genuinely unassessed skill or structural repetition. **No secondary family grouping step.**
3. Provide one downloadable, complete **Markdown `.md`** file, containing the same material and original LaTeX mathematical source. No PDF, screenshot, public share link, source-code JSON, answer keys, worked solutions, grading changes or 12-variation expansion. If you cannot attach the file, provide the full Markdown in a saveable code block and disclose that limitation.

**Downstream:** ChatGPT will turn EACH good individual question directly into a 12-variation candidate family, independently verify mathematics and detailed solutions, and package only teacher-review drafts. Teacher reviews and approves before any official Quick Check selection.
