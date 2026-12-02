# MAPS Planner lesson registration contract — verified shared index

**Approved for:** Algebra 1 and AP Calculus AB in CPM Tools, Physics in Science Tools. Updated November 24, 2026.

The source of truth for additional Planner lessons and optional support PDFs is the **single** indexed file:

`maps_memories/shared_ui/agenda/course_sources.json` (`maps-course-sources/1`).

The existing static catalogs in CPM Tools and Science Tools remain valid; their entries have priority. The shared index supplies only additional verified lessons and supports. Existing teacher-approved local records from the earlier pilot are preserved as a backward-compatible fallback. No Planner can edit or delete a calendar by reloading the index.

## Required new lesson workflow

1. Build the student PDF, teacher guide and optional support PDFs in the existing approved course/chapter/lesson folders using descriptive course-first filenames (`Alg1`, `APCalc`, `Phy`). Never use generic `student.pdf` or `teacher.pdf`.
2. Place the final files in the usual Google Drive synchronization workflow. **After Google Drive has assigned file IDs**, verify the real file metadata via the connected Google Drive service. Do not infer IDs from filenames or assume a replaced PDF retains its old ID.
3. Append the lesson and any support entries to `course_sources.json`, preserving its older records and stable IDs. The resulting file must be part of the normal **Curriculum Transfer — Local Only GitHub Transfer ZIP**. For an unassigned Drive ID, do not pretend a lesson is registered: clearly mark the registration pending until the ID can be verified and include the source-index update in a follow-up ZIP.
4. Open the Planner or click **Refresh Lesson List**. The button reloads the *local verified index*, not Google Drive. It does not overwrite unsaved calendar edits, sync Git, or regenerate student pages.
5. Select the newly registered lesson in the dropdown, Save + Update Student Agenda, then publish manually through GitHub Desktop.

The previously attempted `planner_registration.json` file-per-lesson and Google Cloud Desktop OAuth approaches are **retired**. The Planners no longer scan protected Google Drive Desktop folders, and do not require teachers to set up Cloud projects, clients, tokens, or read-only OAuth permissions. Do not reintroduce those requirements when creating lessons.

## Schema details

Course keys: `algebra1`, `apcalc`, `physics`. Each contains a `lessons` array and a `supports` array. A lesson object needs stable `id`, `label`, `student_filename`, and a verified `student_url`; `short_name`, `agenda_label`, `teacher_filename`, and verified `teacher_url` may accompany it. The actual filename must match the existing naming standard: `<Prefix>_<identifying information>_Student.pdf`; teacher file suffix `_Teacher.pdf`. Support objects need stable `id`, `label`, `url`, and optionally `filename`; support filenames should be descriptive and course-prefixed. The source index is metadata, not a copy of student PDFs.

All URLs are exact `https://drive.google.com/file/d/<verified-ID>/view` links. A teacher guide URL must **never** be written into the public student agenda; it is used only in the teacher view. Merge entries by both ID and student Drive URL, never replacing an existing catalog entry. Validate that the index is complete JSON and that all previously verified entries are retained before delivery.

## Failure behavior

If the index is unreadable or missing, the original course catalog still loads, saved calendars are not deleted, and student pages previously published stay intact. Previously selected additional lesson IDs are retained in saved state until the index is restored. Save may require restoring an unresolved source first; do not substitute an invented link. There is no remote authentication setup screen or scan-success message for inaccessible folders.


## December 1, 2026 — mandatory installer preflight and complete delivery

**Definition of done:** A successful lesson package must deliver correctly named files to
`~Curriculum/__MAPS_Courses/<Course>/ch_NN/<descriptive-lesson-folder>/` **and** have an
approved student PDF in `maps_memories/shared_ui/agenda/course_sources.json` (or a
pre-existing exact, verified registration). Teacher guides go inside `teacher/`; keep
student-facing files outside `teacher/`. Support PDFs can be recorded under `supports`
and selected in optional agenda rows. Preserve all older index IDs and URLs.

The Local Only installer now checks:

1. Approved Drive alias and the chapter/lesson folder layout; generic student/teacher
   PDF filenames are rejected by the existing naming gate. The ZIP builder should use
   the shared artifact naming helper before packaging; a transfer should not rename
   PDFs *after* distributing a relative HTML link to them.
2. The shared source index is valid, keeps **every prior approved source unchanged**,
   and uses course-first PDF names with exact Google Drive file URLs. A teacher guide
   is stored only in `teacher_url`, never in a student row.
3. Every created/replaced `*_Student.pdf` inside a course Drive lesson destination
   already has a verified index entry **or** an explicit
   `planner_registration_pending` manifest declaration for that exact file.

If the PDF already exists in Google Drive, use its actual file ID to update the index
in **the same GitHub Transfer ZIP**. If it is newly installed and Google Drive has not
yet issued an ID, the only honest fallback is:

```json
"planner_registration_pending": [
  {
    "root": "physics_lessons_drive",
    "path": "ch_05/lesson_5_3_2/Phy_5.3.2_Lesson_Student.pdf",
    "reason": "Google Drive ID not assigned yet; verify after synchronization and deliver registration"
  }
]
```

That marks the installation **registration pending** in the installer log; do not tell
the teacher the lesson is in the dropdown. After Drive sync assigns an ID, retrieve
it through the connected Drive service and deliver a follow-up source-index transfer.
The Planner's Refresh Lesson List reloads local verified registrations only; it never
tries to scan Google's protected Mac Desktop mirror. No OAuth, no cloud project, no
Git operations. The designer/lesson generator must be responsible for preparing a
complete package rather than leaving the teacher to paste a Custom link.

**Current repair:** The Dec 1 Physics 5.3.1 PDF, Calculus 4.1 Days 1–2 (plus the
Nov 30 Chapter 4 kickoff), Algebra 3.3.1, and Algebra Nov 30 Monday Review are
registered with verified Drive IDs. Algebra 3.3.1 was moved/renamed in place in
Google Drive, preserving its exact file ID.


## December 1, 2026 — Automatic local discovery (no Google account setup)

The three Planners check their already-mounted Google Drive for desktop course
folders **on Planner open** and when the teacher presses **Check for New Lessons**.
The shared read-only scanner is
`maps_memories/shared_ui/agenda/local_drive_sources.py`, used by both local
applications via the shared connector. It reads PDF filenames and the
`com.google.drivefs.item-id#S` extended attribute, previously confirmed against
a known Drive file ID on the teacher's Mac. It **never** reads PDF contents,
changes Drive files or permissions, or requires OAuth/Google Cloud.

Expected Google Drive layout is
`~Curriculum/__MAPS_Courses/<Course>/ch_NN/<lesson-folder>/<Prefix>_..._Student.pdf`,
with an optional matching `<Prefix>_..._Teacher.pdf` in `teacher/`. Only
valid files with a real local Drive ID are auto-registered. Course-specific
`Alg1`, `APCalc`, and `Phy` naming rules remain mandatory. Other course-prefixed
PDFs can appear as optional support materials. Duplicate Drive IDs/URLs are
suppressed. The existing checked-in `course_sources.json` and original course
catalogs take precedence; local discoveries are additive. A locally maintained
cache in `~/Library/Application Support/MAPS_Planner/local_sources/` preserves
newly discovered lesson selections if Drive is offline or unavailable.

The checked-in source index is still valid for **explicit registration** and
for files whose local xattr is absent; it no longer requires an extra transfer
when the local Drive scanner successfully discovers a correctly named lesson.
The Planner never changes dates, saved lesson assignments, or public student
agenda pages during scanning. The teacher still selects a lesson, saves the
Planner and publishes separately with GitHub Desktop.

If scanning fails or a file lacks a usable Drive ID, preserve existing records
and show a precise reason on a manual check. An opening scan is nonblocking
and normally quiet. On first installation, a full baseline scan may discover
additional eligible PDFs, which remain teacher-selected rather than being
automatically scheduled or published.
