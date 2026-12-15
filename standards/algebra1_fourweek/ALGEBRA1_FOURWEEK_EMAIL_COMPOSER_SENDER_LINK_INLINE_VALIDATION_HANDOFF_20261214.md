# Algebra 1 Four-Week Email Composer — Sender Link + Inline Validation

Date: 2026-12-14. Status: teacher-installable local-only Curriculum Transfer; final live UI verification pending.

## Context and teacher decision

Teacher confirmed one student email was successfully delivered through the existing CPM Tools Email Sender Google Apps Script (version 3.7). On the Four-Week Tool Email Progress Reports page, clicking **Generate Email Sender JSON** while the selection count was `0 selected of 78 active students` appeared to do nothing, because the validation text was rendered at the bottom of the long page. The teacher requested visible guidance immediately beside the button, plus an **Open Email Sender** button next to **Build Help Guides** and an explanation of the latter.

## Change summary

1. Add an adjacent, live, accessible status immediately beside the **Generate Email Sender JSON** button. At zero selected, display **"Select at least one student before generating emails."** On nonzero selection, explain that review confirmation is required. Once confirmed, display a ready-to-prepare status. Errors still appear in the existing status area as before; no silent action.
2. Changing an individual student checkbox, Select All, Clear Selection, or the guardian/staff BCC options invalidates the previous `I reviewed...` attestation. After a successful sender JSON export, uncheck the attestation again so a subsequent export needs deliberate reconfirmation. All prior draft-saving behavior and correct JSON export mechanics remain intact.
3. Add an **Open Google Email Sender** hyperlink next to the Help Guides button. It uses the exact functioning Apps Script deployment URL supplied by the teacher, opens a new tab with `noopener noreferrer`, and does not upload JSON or send mail by clicking it.
4. Clarify Help Guides copy. `Build Practice Help Guides · TEST only` uses teacher-approved Practice Bank families and approved numeric question evidence to build local draft student practice HTML plus separate private teacher answer keys in the Documents TEST location. It does not publish files, send emails, modify grades, or write student Drive folders. This is independent of the email sender.
5. Preserve December 14 Clear Selection / separate-tab preview improvements and all unrelated reporting functions.

## Source and checksum authority

Verified the latest mirrored installed `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js` from Drive file ID `16WBfCQhNjnP1dPwfp0tdvnPId7NysJK2`, updated December 14, 18:38:35 UTC. It contains the previous clear-selection and preview-link fixes. `fourweek_me_reporting.css` was likewise read from the installed app mirror. These **exact** existing hashes are required for install; transfer fails closed on mismatch.

- `portfolio/fourweek_me_reporting.js` expected SHA-256: `1f6f1dbcc84ad295bf0c6237817d6179c250a7a24d544649172cbc616435d473`
- `portfolio/fourweek_me_reporting.css` expected SHA-256: `bb64d61406b738aaed99de01a609460c14e9496572d2b110d42bc47c1fd7d1fe`
- Approved aliases: `algebra1_fourweek_tool` for installed application, `maps_memories` for standards and handoffs.
- No change to server.py, sender Apps Script, private roster, contacts, student folders, grades, mastery calculations, or approved assessment files.

## Files in transfer

- REPLACE `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.js`
- REPLACE `Algebra1_FourWeek_Tool/portfolio/fourweek_me_reporting.css`
- CREATE `Algebra1_FourWeek_Tool/app/tests/test_email_sender_controls_20261214.js`
- CREATE `maps_memories/standards/algebra1_fourweek/ALGEBRA1_FOURWEEK_EMAIL_COMPOSER_SENDER_LINK_INLINE_VALIDATION_HANDOFF_20261214.md`

## Tests and acceptance

Synthetic Node browser harness validates zero-selected warning, no export when empty, one-student selection, attestation reset on selection and BCC updates, one-student JSON-only export after attestation, preservation of personal and class messages, exact safe external sender link, CSS warning style, and no email-sending endpoint invoked. JavaScript syntax is validated with `node --check`. A separate temp-workspace Curriculum Transfer test must apply four actions, verify post-apply hashes, and run without Git writes.

Live verification after teacher install:

1. Reload Email Progress Reports in Chrome. With **0 selected**, the visible message appears immediately beside **Generate Email Sender JSON**; clicking it does not generate a JSON.
2. Select one student; verify the notice changes to require checking the review box. Check it; the status then says ready. Change selection or a BCC checkbox and confirm that review resets.
3. Click **Open Google Email Sender** beside the TEST practice button; verify it opens the previously deployed v3.7 page in a new tab without sending. Existing 78-student historical send records remain unchanged.
4. No repeat sending of the historical 78-recipient package. Future actual sends require new reviewed JSON and explicit Google Sender confirmation.

## Boundary

This package changes teacher-local UI and synthetic tests only. The user has already verified actual one-student sending in the previous version. Neither this transfer nor automated QA sends any message or exercises external Google APIs.
