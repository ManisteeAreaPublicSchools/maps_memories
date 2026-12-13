# Four-Week Student Practice Builder — 1+3 and automatic public export

## What changes

The public `algebra/student_practice_builder/index.html` uses Chapter → Learning Goal → Level 1, Level 2, Level 3 or Extensions. One click produces exactly four complete bank questions: Q1 from the approved active Practice Bank and Q2–Q4 from three distinct, approved Assessment families using ONLY the V13–V24 reserved Practice-only numeric versions. Every item has **New Version**, **New Family**, and **Solution** buttons *below* its question number/I Can line. All four questions print or save through two fixed worksheet pages, two questions per page. Print and Notability use the ordinary browser Print / Save PDF path. No student answer is uploaded or graded.

## Public publishing flow after install

The approved canonical bank sources live in `Algebra1_FourWeek_Tool/banks/data/`; these are the only question-bank sources teachers edit. Public GitHub Pages runs from the **separate `algebra` repository**. The new `algebra/student_practice_builder/publish_from_fourweek.py` builds public, student-safe JSON pools and copies the exact approved SVGs under `algebra/student_practice_builder/graphs/`, rewriting URLs to repository-local graph paths. It never redraws figures or copies Assessment V01–V12. Identical SVG bytes are deduplicated by SHA-256. Do not manually maintain these derived files.

After installing the transfer, **open the normal Algebra 1 Four-Week app once before committing/pushing**. This first normal app start automatically populates all three public pools, the publication manifest, and every required real graph asset. The already-running version of Curriculum Transfer cannot execute a just-installed publishing hook on the same transfer, so the first normal app start is the safe bootstrap. Subsequent teacher Approve saves and subsequent Curriculum Transfer bank replacements refresh these files automatically. Opening the Four-Week app also checks/repairs stale public exports.

Then review the changed files in **GitHub Desktop → `algebra`**, commit, and push **that `algebra` repository**. GitHub Pages serves the newly pushed JSON and SVG files after its normal deployment delay. The teacher remains fully in control of GitHub operations; the scripts never commit, push, pull, or change the remote repo.

If a canonical bank is modified outside the local Approve/Transfer/start routes, opening the Four-Week tool runs the same deterministic reconciliation. The reporter will print a warning if a required graph is missing or a bank is inconsistent; it **fails closed** rather than dropping the family, redrawing the graph, or substituting Assessment V01–V12.

## Safety and testing

No Assessment bank files are changed by this transfer. Each published family is filtered for current teacher approval and chapter/level eligibility. All published questions carry original immutable source IDs; solutions stay matched to their correct numeric versions. All local graph references are checked and rewritten to exact public asset hashes. This is a publication mirror of current approved questions, **not a second editable bank**.

The delivered `test_fourweek_publisher.py` can be run after the first successful local export from the repository working directory with Python's unittest. Browser tests verified exactly four questions, three same-tier distinct Assessment families, rerolls, solution toggle, and two printed pages. Browser QA used a representative original district graph; an actual live GitHub Pages deployment and physical iPad Notability handoff still require teacher verification.
