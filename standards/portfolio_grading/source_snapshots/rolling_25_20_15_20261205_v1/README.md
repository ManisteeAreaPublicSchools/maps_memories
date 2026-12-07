# Read-only Python grading engine source snapshot

This is a frozen copy of **the original December 5, 2026 tested simulator transfer**, not a substitute operational grading implementation. The canonical executable copy is in `CPM_Tools_2/pilot/rolling.py`; do not import from this archived folder. We saved exact bytes of the five source/GUI/test payload files from `CPM_Tools_2_Rolling_25_20_15_Semester_Simulator_20261205_GITHUB_TRANSFER.zip`, plus its original local simulator dependency `pilot/grading.py` and empty `pilot/__init__.py`.

The rolling math lives in `pilot/rolling.py`. `pilot/semester.py` handles the synthetic schedule, evidence and snapshots. `static/semester.js` is its interface. `tests/test_rolling.py` and `tests/test_semester.py` are regression tests. `pilot/grading.py` is *legacy simulator import compatibility*, NOT the rolling engine, and must not be adopted as a second grade calculator.

To verify this snapshot, from this folder's root, run `python -m unittest discover -s tests -p 'test_*.py'`. This snapshot includes no real student records or data files. `SOURCE_SHA256.json` lists cryptographic hashes of all snapshotted source files. Treat the latest live code in the Google Drive mirrored app as authoritative for any later patch; compare it to this snapshot first, preserving teacher changes.
