# Algebra 1 Four-Week — unified Portfolio sidebar + Monday Check-in Sheet

Date: 2026-12-14

## Teacher decision implemented
- Remove the separate sidebar sections “Add Evidence” and “Reporting”; show a single flat set of Portfolio tools, retaining their order and labels except where specifically requested.
- Move **Email Progress Reports** immediately after **Current Mastery**.
- Replace the visible **Student Handouts** (report) navigation item with **Check-in Sheet**, using the exact teacher-uploaded PDF. The previous Student Handouts implementation and `#reports` deep link remain in the code for historical compatibility; there is no report data deletion.
- **MAPS Data Protocol** remains visible in the unified list; existing functionality unchanged.

## Permanent teacher-file placement
- `Algebra1_FourWeek_Tool/portfolio/printables/Algebra1_Monday_Learning_Check_In.pdf`
- Source: user-uploaded `Algebra1_Monday_Learning_Reflection_Updated_Actions(1).pdf`; byte-for-byte copy, no document edits or student data.
- Local-only access via the existing server's explicit static allowlist:
  `/portfolio/printables/Algebra1_Monday_Learning_Check_In.pdf`
- The **Check-in Sheet** page provides an embedded local PDF preview and an Open / Print link in a new tab. No Cloud Drive permissions or external URLs are needed.

## Preserved invariants
- Existing student grades, assessment history, 0–5/N mastery, Portfolio evidence, private contacts, PDF contents, and email history unchanged.
- No changes to sender JSON, recipient selection, email generation, or MailApp.
- No GitHub writes; Curriculum Transfer is local only.
- Do not remove legacy `#reports` rendering code, even though its direct sidebar link is replaced.

## QA
- Python server syntax, JavaScript syntax, one-page US Letter PDF, menu order, static whitelist and correct PDF content, and transfer manifest/file checksum simulation are checked before delivery.
- Teacher smoke check after installation: Dock launch → Portfolio → Check-in Sheet → Open / Print; confirm Email Progress Reports immediately below Current Mastery and prior email composer still loads. Avoid creating/sending new email batches.
