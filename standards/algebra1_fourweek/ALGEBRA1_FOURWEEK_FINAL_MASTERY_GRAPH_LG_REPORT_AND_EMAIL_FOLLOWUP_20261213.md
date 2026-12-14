# Algebra 1 Four-Week — Current Mastery and Progress Report Final Design

Date: 2026-12-13. Install via curriculum_transfer/3, local only. No student data in this transfer.

## Agreed teacher design

- Current Mastery replaces 78 separate student accordions with a sortable, scrollable table. It has frozen LG headers and student-name column, alternating lightly shaded rows, a class filter, student search, and all seven active learning goals. Each cell shows TOTAL eligible scored question count followed by the authoritative rolling-last-eight numeric percentage (`8 -> 90%`). Display `Too Soon` instead of a percentage below the eight-score gate. N is excluded; a genuine zero is scored. Keep the separate three-assessment established-status rule. The table's header click sorts by numeric percent with Too Soon at the bottom.
- Progress charts remain in the approved three-page Student Portfolio but now use INDEPENDENT per-LG assessment axes, not calendar weeks. The first *actual reportable* percentage appears directly on the y-axis, not at y=0 unless the true grade is zero. With two or more points, the LG's last assessment lands at the far right and the intermediate assessment points are evenly spaced. Even an unchanged score creates a new dot if that LG receives scored work in a new approved assessment. One assessment yields one point for that LG, not one per question. N-only/unassessed goals do not fabricate points. No vertical gridlines, x numbers, week labels, or right-edge percent tags. Horizontal 0,25,50,75,100% guides remain. Every point is a filled circle; connect only when there are two or more.
- Current numeric percentage is displayed BEFORE the matching LG's colored legend swatch, not at the right endpoint. No score changes.
- In Review and Refresh, add the `Learning Goal report` button between `View student report` and `All reports · duplex`. Its single-page PDF is the existing exact Learning Goals / LG / NOW / CHANGE two-column table, with a shaded banner showing the verified student's name and period. It reuses the existing NOW/CHANGE calculations; no second computation.
- Individual Progress and LG report previews are frameless images in the right pane (not embedded Chrome PDF toolbar). Keep Open/Print PDF and Download PDF controls. The class-wide duplex button produces the unchanged four-page-per-student PDF (three report pages and one blank back), sorted by period and name, and makes it available to open/print/download; no student folder publication.
- In Recent Quick Checks, December 8, 9, and 10 receive local links ONLY when the exact selected student's current annotated PDF passes original private PREPARE and SHA checks. Missing, outdated, or mismatched files remain `NO LINK`. November 20 must NEVER link or publish student work and is excluded from numeric evidence under the teacher's current imported historical policy. The duplicate December 8 legacy representation is never an additional numeric assessment.
- Preserve historical approved R/Y/G only as private audit material (not in active mastery), approved 0-5/N grades, rolling last eight, original source mapping, teacher review, December 1 source discrepancy hold, Student Portfolio history, and email permissions. Never send email from this feature.

## QA and boundary

Synthetic tests: existing Review and Refresh / managed PDF tests plus dedicated progress/chart/links report test. Full report and LG report rendered to images, visually reviewed. Browser test of sortable 78-student table, frozen headings and student names, class/search filters, three report controls, frameless pages, PDF open/download enabling, and duplex action passed with synthetic data. Source files loaded from latest installed Google Drive mirror and hashes verified against current authorized transfer roots.

No changes to student-specific private files. The installer only replaces local source code and creates this handoff and one synthetic regression test. Reports are generated on demand; no Google Drive upload, email, or student permission operation.

## Remaining separate work

Teacher still plans to discuss final report copy/layout and graph presentation after installing and reviewing, then advance to guardian/student email delivery only after approved QA of recipient access and links. No automatic emailing or Drive publication is enabled by this transfer.
