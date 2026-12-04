# Algebra 1 Shared Question Renderer — canonical architecture (2026-12-03)

Status: ACTIVE. Governs CPM Tools Algebra 1 Practice/Assessment Banks, Modified Lesson Builder, worksheet, stations, task cards, rounds, projection, printed/offline student HTML and later Portfolio consumers.

## Source authority
- Student mathematics, bank answer and worked steps originate only from the canonical banks. Preserve exact IDs, versions, provenance, review state, teacher overrides and teacher-selected variants.
- Rendering is a view-only operation. Never rewrite `CH01.json`–`CH04.json` or a bank variation as a CSS/MathJax repair.
- Relevant existing standards remain authoritative: `ALGEBRA1_BANK_DISPLAY_MATH_PRINT_STANDARD_V13_20261122.md`, `ALGEBRA1_BANK_CONSUMER_CONTRACT_20261122.md`, `algebra1_modified_lesson_mad_lib_20261202.md`, and the November 21 V7 style reference.

## Implementation ownership
- The shared question adapter is `CPM_Tools/banks/algebra1/components/question-content.js`, and shared student content CSS is `question-content.css` beside it.
- Both banks include these shared assets and use the same class `cpm-question-content` as Modified Builder. Lesson `workflow.js` uses the same adapter. Published student activity HTML embeds the exact shared adapter (for offline operation) and the same CSS; it may only arrange questions, not style their internal math differently.
- `bank_v2.css` owns bank cards, filter controls and bank-specific UI. `workflow.css` owns the Modified Builder teacher interface. Approved V7 `01-tokens.css`, `02-lesson.css`, `03-print.css` own lesson page geometry. Shared question-content assets own generic rectangles, tables, systems and multipart question typography. Activity sheets may arrange items in grids or pages, but must not override generic diagram internals.
- Generic rectangles `.ch3-area-figure .ch3-rp-table` must be legible with true table cells; ordinary data tables retain compact data-table geometry. `.ch3-rp-part-letter` must remain on the SAME LINE as its `.ch3-rp-part-content`; no separated a./b./c. blocks. Existing offline MathJax remains the sole math typesetter.
- **Numbered question rule:** Every activity number (`1)`, `01`, `1.`) must appear beside the first instruction, even when the canonical question starts with a block paragraph (`<p>`). Use the shared `.cpm-numbered-question` + `.cpm-question-number` layout, and keep the formula on the next line inside `.cpm-question-content`. Never render a number on an otherwise blank line; never change bank HTML to work around it.

## Required build checklist
1. Read these `maps_memories` standards and current installed Drive-mirrored source **before** changing any Builder/bank/worksheet HTML/CSS.
2. Locate the shared renderer and choose the shared layer for math fixes. Do not append a competing tool-specific patch.
3. Preserve V7 student pages and editable teacher data. For a change involving rendering, test source examples 3-48, 3-81, 3-83 and 3-101 as well as non-area x/y tables, numerical fractions and MathJax.
4. Check actual browser DOM: letter and formula align, area cells have usable width/height, all MathJax renders, answer reveal works, and published activities use the same content styles. A merely successful PDF export is not visual QA.
5. Verify actual Mac export separately; a headless fixture cannot certify the installed Mac's save/print path.
6. Deliver only one local-only schema-3 Curriculum Transfer ZIP with expected-existing SHA-256 checks. Never commit/push/pull remotely.

## Scope and compatibility
This 2026-12-03 consolidation covers the Algebra 1 Practice/Assessment Banks, Modified Builder and activity publications. Older legacy tools and the other courses are not silently migrated. Apply this shared pattern to each of them in a separately tested rollout.
