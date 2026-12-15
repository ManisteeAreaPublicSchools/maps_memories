# Algebra 1 Four-Week Tool - Dock/Terminal Google Drive access repair (2026-12-14)

## Scope and current evidence

- Current Algebra 1 Four-Week Tool Dock icon launches a shell executable from `Algebra 1 Four Week.app/Contents/MacOS/Launch.command`. That script uses `/bin/bash` on `Algebra1_FourWeek_Tool/Launch Algebra 1 Four Week.command` and routes its output to `.runtime/fourweek_dock_launcher.log`.
- Original root `.command` used `/usr/bin/python3 app/start.py` directly in the Dock app's process context. `start.py` launches a detached Python web server. The December 14 server health repair was installed and `/api/status` returned `algebra_installed=true, algebra_running=true`; this did not establish Drive readability.
- Email composer `/portfolio/index.html#email` failed with `[Errno 1] Operation not permitted` reading the private synced `~Curriculum/__MAPS_Student_Data/maps_student_drive_links.json`, leaving the student selector on Loading.
- Finder showed the exact JSON present and synced. A Terminal-launched `python3` read a byte successfully; earlier direct `python3 app/server.py` from Terminal loaded the email composer. Mac Full Disk Access was already ON for Python and CPM Tools. Do not cycle through permissions again without new evidence.
- This is a launch execution-context repair candidate, not proof of a macOS policy mechanism; macOS behavior must be verified on the teacher's Mac after installation.

## This transfer

- Replaces only `Algebra1_FourWeek_Tool/Launch Algebra 1 Four Week.command`, pinned to mirrored original SHA-256 `5a10d415ffdb491403c4426ad2191d2cfdeed04fbf6afbffeb29ba30e4772c6f`.
- Does NOT change `Algebra 1 Four Week.app`, its Dock shortcut, `app/server.py`, student records, private folder URLs, Drive sharing, grade calculations or Apps Script email sender.
- A launch from the Dock (non-TTY) opens the existing `.command` in Terminal, rather than directly launching a Python server in the Dock app's execution context.
- Terminal (TTY) picks the same `python3` available in the teacher's successful interactive Terminal environment, retains the original guarded first-run installation path, and calls the existing `app/start.py` that owns server process/version management and browser opening.
- Before handing off to `app/start.py`, performs a read-only local email composer model GET. Only if the EXISTING local server responds HTTP 400 with all of `[Errno 1]`, `Operation not permitted` and `maps_student_drive_links.json`, calls `start.stop_stale_owned_server()`; this function checks that the process command matches this exact tool's `app/server.py` before SIGTERM. Other errors do not trigger automatic restart.
- After launching, performs another read-only GET and prints `EMAIL COMPOSER CHECK: PASS` or `EMAIL COMPOSER CHECK: Unavailable` to Terminal; no student identities or links are printed. If the same access error persists, do not broaden permissions or send email; inspect exact runtime diagnostics.
- A visible Terminal window is expected as an interim reliability workaround, with NO manual command entry. A future true standalone macOS native helper should use a stable app identity and file-access authorization rather than relying on Terminal.

## Quality and install

- `bash -n` syntax verification passed.
- Seven isolated Python synthetic tests passed: strict permission-error matching, no restart on unrelated 400, healthy server reuse, absent-server handling, postflight reporting, syntax and routing. MacOS LaunchServices behavior has NOT been tested outside the user's Mac.
- Curriculum Transfer: `curriculum_transfer/3`, local-only, exact source SHA precondition; transfer creates a new synthetic test and this handoff; old source is backed up atomically by the installer. No Git commit/push is performed.
- Teacher installs via normal transfer, then clicks their EXISTING Dock icon. Terminal is expected to open, and the usual web app should open in Chrome. Check its new Terminal line `EMAIL COMPOSER CHECK: PASS` and verify `Email Progress Reports` student selector loads. If unavailable, record exact Terminal output and app browser error. Do not send live emails or reuse December 14 78-student package.
