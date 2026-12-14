# Algebra 1 Four-Week — Variable-Length Practice Appended to Portfolio, Duplex Rule

**Scope:** code-only Curriculum Transfer /3, private December 11 test. Do not publish, email, edit approved grades, or change any student folder permissions during installation.

## Settled design

- The existing three-page Progress Portfolio stays intact and remains the mathematical/reporting authority.
- Immediately after page 3, append the approved-bank personalized Help Guide. **Practice has NO fixed page count.** Keep mathematical notation, tables, each question and its supporting hints/ASK prompts readable; students work on separate paper.
- The existing Help Guide ranks up to four active LGs using each student's latest 32 approved question positions; N and held results are not counted as zero. Only teacher-approved Practice Bank families and eligible versions may be used. No teacher answer keys in student PDFs.
- Duplex packaging is per student: after the Progress Portfolio + all actual practice pages, insert exactly one blank page **if and only if** the student packet has an odd page count. Next student begins on a new front sheet. Do not pad each section or each fixed-number block.
- Applies to Review & Refresh teacher-only Documents TEST report output, the individual selected-student report preview, and the combined all-student duplex PDF. The one-page LG summary and all-student LG summary are unchanged.
- Render practice through the installed *local* MathJax bundle and a managed PDF worker. No external CDN, no dummy questions, no publish or email side effects. MathJax and PDF text must render before output is accepted; fail closed if Chrome or registered asset is unavailable. A private, content-addressed PDF cache avoids repeated render costs.
- Every Practice page gets the current student's name and class in its repeated print header. The Practice HTML/MathJax test and private answer keys are preserved separately, not sent to a student.

## QA and current limits

- 21 synthetic Python regression tests passed after adopting variable-length packet expectations; the previous pure three-page renderer, one-page LG summary, all-student LG report and score-trend contracts remain under test.
- Tested dynamic Practice lengths 0,1,2,3,4,5,9 pages and mixed-student duplex ordering.
- Rendered representative **actual teacher-approved bank questions** (20 questions, four LGs, 79 typeset math expressions) to a four-page practice test using local MathJax SVG and the available PDF QA engine. Visually checked mathematical notation, nested multipart questions, tables, page headers, page breaks, no teacher answers. Combined with a synthetic three-page Progress Portfolio: 3+4+1=8 pages.
- The separate production macOS Chrome headless print pathway could not be executed in this non-macOS test container. **It must be confirmed locally in TEST before teacher approval and before any Drive publication or email.** The renderer returns an error rather than silently substituting unformatted math or publishing incomplete output.

## Remaining items

1. Run December 11 AI Return ZIP through 0–5/N teacher review/approval, then Review & Refresh in Documents TEST and verify every student's packet pages and maths. No change to current scoring formula.
2. If the local Chrome MathJax print refuses to render, capture the private teacher-side error and repair that pathway before publication. Do not publish partially generated practice.
3. Only after teacher approval, manually copy student-facing annotated assessments and completed Portfolio+Practice PDF from each temporary student folder to the pre-existing corresponding private Google Drive student folder. Match stable student ID, official name, period; no batch permission changes, no teacher keys, and **never publish November 20 work**.
4. The email composer still needs a **private runtime folder-URL index** wired from existing Drive; all 78 live folder URLs have been verified externally, but student IDs/links are **not bundled into Curriculum Transfer** under the privacy contract. The manual folder-link fields and central practice URL UI still need removal after secure runtime indexing is completed. The Practice Builder public URL is already known, `https://tnezki.github.io/algebra/student_practice_builder/index.html`. Send-to-self remains part of the separate Apps Script sender. No email send or sender change in this package.

## Source roots / contract

- Confirm current `algebra1_fourweek_tool` hashes through Drive before installing; all REPLACE entries use verified exact SHA-256.
- `maps_memories` handoff stores code decisions only, no roster/contacts/grades/IDs/Drive folder links.
- Local-only transfer; user alone controls GitHub Desktop. No automatic push, sharing, Drive copy or email send.
