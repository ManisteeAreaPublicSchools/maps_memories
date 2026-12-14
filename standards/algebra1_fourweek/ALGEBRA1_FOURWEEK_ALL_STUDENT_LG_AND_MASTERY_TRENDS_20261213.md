# Algebra 1 Four-Week — All-Student Learning Goal Report and Mastery Trend Symbols

Date: 2026-12-13. Read with current curriculum authorities and installed source files. Schema `curriculum_transfer/3`, LOCAL ONLY. No private student records or generated PDFs are included in this package.

## Teacher-approved corrections

1. In Review and Refresh, **Learning Goal report** is now one combined, teacher-private PDF containing **every active student**, not a one-student file. Source student selection in the left sidebar does not filter it. Order by class period, then verified roster last/first name, then student ID for deterministic ties.
2. Each student retains the exact existing two-column LG/NOW/CHANGE table with the compact **shaded** identity header `Student Name  |||  Period  |||  MM-DD-YY`. Lay out **four complete student tables per letter page** (up to four; no table may cross any page break). No standalone report banner or `LEARNING GOALS` title above these class-report tables. The right pane shows the actual combined pages **frameless**, with working Open/Print PDF and Download PDF controls. An individual `scope=goals` endpoint is retained for backwards compatibility, but the teacher button uses `scope=goals-all`.
3. Existing `View student report` remains the approved three-page student Progress Portfolio; `All reports - duplex` remains the entire class of those three-page reports plus a blank fourth side per student. Do not substitute the one-page LG summary for either existing report.
4. On `Current Mastery`, remove the explanatory `Questions reached -> ...` line and the secondary `78 of 78 students / click header / scroll` line. Keep the sortable sticky-header, frozen-student-name grid. Replace each numeric cell's hardcoded `->` with a **prominent green up arrow**, **red down arrow**, or **neutral horizontal double-arrow**, calculated by comparing the final two *reportable approved LG-specific assessments*. If no valid previous reportable comparison exists, show no arrow; `Too Soon` is not 0%. Keep question counts and NOW percentages visible and strong. Tooltip and accessible label identify the trend without reliance on color.
5. Preserve *all* numeric grades, rolling last-eight calculation, initial eight scored questions / three independent assessments requirements, historical evidence, November 20 non-publication and exclusion, N and discrepancy holds, existing Portfolio PDF graph decisions, recent Quick Check link verification, and email-not-sent behavior. Trend is added read-only to the existing mastery API output; there are no changes to `calculate_numeric()`.

## QA / contract

- Synthetic 78-student LG report: exactly 20 pages, four complete table blocks per full page, two on the last, 78 unique identities each once, no splitting/overflow. Tested the managed frameless PDF/image-worker output, single student and existing 4-page duplex mode separately.
- Existing report/refresh regression suite: 33 Python tests passed. JavaScript syntax verified. Synthetic browser tested colored arrows, fixed labels, percentage sorting in both directions and removal of redundant text.
- Source SHA-256 preconditions in manifest match latest inspected Google Drive mirror files. Installer is fail-closed on stale files, with its normal backups/rollback. Use only registered `algebra1_fourweek_tool` and `maps_memories` roots. The teacher alone installs and uses GitHub Desktop; NO commits, pushes, live Drive, student files, sender actions or email in this patch.

## Pending after teacher inspection

Continue teacher review of the report experience, then explicitly design and test student/guardian/support-staff Google Sender delivery; no automatic delivery is authorized by this package.
