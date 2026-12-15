# Algebra 1 Four-Week Email Composer: Clear Selection + Preview Link Reliability

Date: 2026-12-14. Status: local-only transfer candidate; no automatic Git or Drive writes.

## User-visible changes

1. On `Email Progress Reports`, `Clear Selection` appears directly beside `Select All`, above the 78 student progress cards. Clearing selection unchecks every student for *future* sender-JSON export only, updates the displayed count to `0 selected of N active students`, and schedules the existing private-draft autosave. Students can be checked individually or restored with `Select All`. It does not clear personal messages, the whole-class message, saved contacts, the recipient directory, the historical send state, grades, evidence or report calculations. A zero-selection export remains rejected by the existing explicit validation.
2. In the teacher-only `Preview Selected Student Email`, verified `Open My Algebra 1 Folder` and Practice Builder hyperlinks open in a separate browser tab rather than navigating the sandboxed preview iframe. The change is strictly preview-only: a `<base target="_blank">` and no-referrer metadata are injected into the local `iframe.srcdoc` document; the iframe allows isolated user-initiated popups to escape its sandbox while keeping script execution disallowed. The backend email HTML and JSON export remain unchanged. No new permissions or student Drive share edits are made. A true folder-access denial in the new tab still needs separate investigation.

## Exact source authority and install safety

Mirrored latest installed source inspected: `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js` (Drive file ID `16WBfCQhNjnP1dPwfp0tdvnPId7NysJK2`, mirrored 2026-12-14T03:52:17.830Z).

- Original SHA-256: `8187b8d0c2fca3909d6dcfe217af677b1861dcbbc320445db6d0e8633711a3c2`
- Replacement SHA-256: `1f6f1dbcc84ad295bf0c6237817d6179c250a7a24d544649172cbc616435d473`
- The transfer uses `curriculum_transfer/3`, `algebra1_fourweek_tool` and `maps_memories` approved roots, and an exact original checksum precondition. If the installed source differs, the transfer must FAIL CLOSED and be rebased; do not force-apply it.

## Changed files

- REPLACE: `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js` (only the final Dec 14 composer override is edited; legacy/reporting modules remain intact).
- CREATE: `Algebra1_FourWeek_Tool/app/tests/test_fourweek_email_composer_selection_and_preview_20261214.js` (synthetic data only).
- CREATE: `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_EMAIL_COMPOSER_CLEAR_SELECTION_PREVIEW_LINKS_HANDOFF_20261214.md` (this file).

## Quality assurance

- `node --check` of the full replacement JavaScript passed.
- `node app/tests/test_fourweek_email_composer_selection_and_preview_20261214.js` passed on synthetic-only sample students: clear all, select all, count updates, private-draft save with unchanged class/personal notes, zero sender exports, preview-only tab target and sandbox restrictions, and unchanged exact HTTPS link addresses.
- Curriculum Transfer local-only helper validation: use a temporary isolated workspace to verify 3 actions and post-apply hashes; no Git operations.

## Teacher verification sequence

1. Install using `Apply Curriculum Transfers - Local Only.command`. Expect 3 actions and `Post-apply verification: PASS` (no Git actions).
2. Reopen Algebra 1 from the existing Dock icon; do not run a manual Python server. The installed `start.py` backend signature should refresh the server after the JS-only change only if needed; a browser reload suffices for front-end-only changes.
3. Open `Reporting > Email Progress Reports`. Click `Clear Selection`; verify 0 selected, original message and student notes still present. Check one student, then click `Select All` if desired. This alters the **private draft selection**, not any email send history.
4. Click `Preview Selected Student Email` and `Open My Algebra 1 Folder`. It should open a **new Chrome tab**, not navigate the preview iframe. If the new tab itself returns 403, distinguish school account sharing permission from preview iframe behavior; do not change student permissions without verification.
5. Do not click `Generate Email Sender JSON` or `LIVE SEND` for the already delivered 78-student batch. All previously sent records remain authoritative.

## Known boundary

Synthetic and package QA cannot prove a live Chrome tab or Google Drive permission outcome on the teacher Mac; live visual verification is still required. Existing system startup and the email-delivery v3.7 background worker are outside this change.
