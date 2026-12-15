# Algebra 1 Four-Week — local server health reliability and exact-source rebase

Date: December 14, 2026 (America/Detroit)

## What happened and why the first ZIP failed safely

The first server fix used an older archived transfer copy of `app/server.py`, checksum `9f1ce4791da31921dd8f4ca17ce3a2b8d2c3ecfa28ec22d48590fe4288f8f903` (December 13 review-and-refresh snapshot). The teacher's live installer correctly refused it: `0 applied, 1 failed`, actual local SHA-256 `c60481d2e9a375f989f3cc0756d0b624be5104e9725424e24623f4fbfc8c2147`.

Located the **real installed** file at the live, connected Google Drive GitHub mirror, not at an old transfer snapshot: `GitHub/Algebra1_FourWeek_Tool/app/server.py` (`https://drive.google.com/file/d/1FCG1PAWProUrjmqaCJZrYWIm7XB9bSFk/view`). Downloaded it and verified exact byte SHA-256 `c60481d2e9a375f989f3cc0756d0b624be5104e9725424e24623f4fbfc8c2147`, matching the teacher's Mac. This rebase preserves all intervening additions, including the `fourweek_email_compose`, `fourweek_help_guide`, progress image/PDF handlers, and API routes. No content or teacher approvals are changed. Do not retry the first rejected package.

## Root cause and changes

1. `/api/status` called `algebra_url()`, which issued an HTTP request to `/api/status` again. This created recursive HTTP requests, escalating into many threads and open descriptors. `ThreadingHTTPServer` had no concurrent-request bound. This plausibly caused the observed request traceback storm and `Too many open files` error.
2. `algebra_url()` now probes the existing no-side-effect `/api/health` endpoint and validates its exact `CPM_TOOLS_V2` text. `/api/status` responds directly with `algebra_running: true` in its running handler; no more nested self-requests.
3. The server uses `BoundedLocalHTTPServer` with 32 simultaneous request slots, queue backlog 64, 120-second socket idle timeout, shutdown of excess connections, and suppression of only harmless disconnected-client errors. Real exceptions are still reported.
4. Server socket closes cleanly on normal shutdown. The `.runtime/server.json` last-port hint is **preserved**, so existing Chrome localhost origin and draft storage do not disappear on restart.
5. Existing `Algebra 1 Four Week.app` Dock shortcut and `Launch Algebra 1 Four Week.command` are unchanged. The launcher may need a separate focused audit if the Mac's Dock behavior remains broken. No edits to scoring, data, reports, PDFs, email service, permissions, or student records.

## Verified sources, transfer and tests

- Current source precondition SHA-256: `c60481d2e9a375f989f3cc0756d0b624be5104e9725424e24623f4fbfc8c2147`.
- Changed file: `root=algebra1_fourweek_tool`, `path=app/server.py`, `action=replace` with exact source hash guard. This root resolves to `~/GitHub/Algebra1_FourWeek_Tool`.
- Created source-only synthetic test: `app/tests/test_local_server_health_reliability.py`.
- Created handoff here: `root=maps_memories`, `path=standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_LOCAL_SERVER_HEALTH_RELIABILITY_HANDOFF_20261214.md`. `maps_memories` is confirmed in the teacher's live approved-roots configuration. This avoids the earlier erroneous nested `memories/maps_memories` destination.
- No private records, student data, mailboxes or recipient addresses in the ZIP. No GitHub operations. The teacher applies locally and reviews any Git changes through GitHub Desktop.
- Isolated Python 3.9-compatible regression tests cover recursive status prevention, exact health endpoint, bounded concurrency and recovery, disconnected-client behavior, and preserved port-hint state; the test runtime does not boot the full, private curriculum application.

## Teacher next steps (only after `3 applied, 0 failed`)

1. Put this rebased ZIP into `~/GitHub/_curriculum_transfers/downloads/`; run `Apply Curriculum Transfers - Local Only.command`.
2. Verify `3 applied, 0 failed` and a post-apply verification PASS. If another SHA mismatch appears, stop: the live source changed again; don't bypass the guard.
3. Stop the **existing** old Python server using **Control+C in its Terminal window**, or otherwise ensure only the teacher's intended server is stopped. Avoid killing unrelated processes or ports.
4. Open the existing Dock `Algebra 1 Four Week.app` and verify the app loads. With the actual local browser origin, visit `/api/health` (expected `CPM_TOOLS_V2`) and `/api/status` (expected quick JSON response with `algebra_running: true`). Reopen Portfolio normally. Avoid writing/editing student evidence during smoke testing.
5. If Dock startup fails, collect `Algebra1_FourWeek_Tool/.runtime/fourweek_dock_launcher.log`. Audit the installed launch script in a separate, new verified-source transfer. Don't assume this HTTP fix modifies or repairs the Dock app itself.
