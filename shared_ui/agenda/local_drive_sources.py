"""Read-only local Google Drive for Desktop PDF discovery for MAPS Planners.

No Google API, OAuth, Finder scripting, network requests, file contents, or Drive writes.
Only accepts IDs from com.google.drivefs.item-id#S (Mac). Properly named
student PDFs are lessons; other chapter PDFs are labeled explicitly for
teacher choice. Teacher/answer resources are excluded. Persists a small additive *local* metadata cache; never
modifies Planner calendar state or the canonical verified source index.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
import secrets
import time
from pathlib import Path

COURSES = {'algebra1': ('Algebra 1', 'Alg1'),
           'apcalc': ('AP Calculus', 'APCalc'),
           'physics': ('Physics', 'Phy')}
SCHEMA = 'maps-planner-local-sources/1'
ID_RE = re.compile(r'^[A-Za-z0-9_-]{12,160}$')
CH_RE = re.compile(r'^ch_\d{2}$')
XATTR_KEY = 'com.google.drivefs.item-id#S'
LOCK = threading.RLock()
MAX_PDFS = 750
MAX_DIRS = 450
# Unclassified chapter PDFs may be selected by a teacher, but obvious private
# teacher/answer materials are never placed in the student lesson dropdown.
PRIVATE_FOLDERS = frozenset({'teacher', 'teachers', 'teacher_guides', 'private',
                             'answer_keys', 'keys', 'solutions', 'rubrics', 'grading'})
PRIVATE_NAME = re.compile(r'(?:^|[ _.-])(?:teacher|answers?|answerkey|solutions?|rubric|markingguide)(?:$|[ _.-])', re.I)
# By default use a per-user folder, never a location synced or published by Git.
CACHE_DIR = (Path.home() / 'Library' / 'Application Support' / 'MAPS_Planner' / 'local_sources')


def _load(path):
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
        if isinstance(data, dict) and data.get('schema') == SCHEMA:
            return data
    except (OSError, UnicodeError, ValueError, TypeError):
        pass
    return {'schema': SCHEMA, 'lessons': [], 'supports': [], 'scanned_at': ''}


def read_cache(course):
    if course not in COURSES:
        return {'lessons': [], 'supports': []}
    with LOCK:
        data = _load(CACHE_DIR / (course + '.json'))
        return {'lessons': data.get('lessons', []) if isinstance(data.get('lessons'), list) else [],
                'supports': data.get('supports', []) if isinstance(data.get('supports'), list) else []}


def _roots():
    # Honors the existing optional local override; this is a user-owned local app.
    override = os.environ.get('MAPS_LESSON_DRIVE_ROOT', '').strip()
    if override:
        return [Path(override).expanduser()]
    base = Path.home() / 'Library' / 'CloudStorage'
    try:
        mounts = sorted((p for p in base.iterdir() if p.name.startswith('GoogleDrive-') and p.is_dir()), key=str)
    except OSError:
        mounts = []
    return [p / 'My Drive' / '~Curriculum' / '__MAPS_Courses' for p in mounts]


def _drive_root(course):
    folder, _ = COURSES[course]
    results = []
    for candidate in _roots():
        target = candidate / folder
        try:
            if target.is_dir():
                results.append(target)
        except OSError:
            continue
    if len(results) > 1:
        raise OSError('Multiple Google Drive course locations found. Set MAPS_LESSON_DRIVE_ROOT to select one.')
    if not results:
        raise OSError('Local Google Drive course folder is unavailable. Check Google Drive for desktop is running.')
    return results[0]


def _file_id(path):
    if sys.platform != 'darwin':
        return ''
    try:
        result = subprocess.run(['/usr/bin/xattr', '-p', XATTR_KEY, str(path)],
                                capture_output=True, text=True, timeout=1.5, check=False)
        raw = result.stdout.strip()
        if result.returncode == 0 and ID_RE.fullmatch(raw):
            return raw
    except (OSError, subprocess.SubprocessError, UnicodeError):
        pass
    return ''


def _pdf_inventory(root):
    """Bounded, no symlinks, never opens a PDF; raises for incomplete scans."""
    found, folders, stack = [], 0, [(root, 0)]
    while stack:
        directory, depth = stack.pop()
        folders += 1
        if folders > MAX_DIRS:
            raise OSError('Too many folders to inspect; scan stopped safely')
        try:
            with os.scandir(directory) as it:
                entries = list(it)
        except OSError as exc:
            raise OSError('Cannot list a Google Drive course subfolder: ' + str(exc)) from exc
        for entry in entries:
            # Avoid symlink traversal and non-lesson folders.
            try:
                if entry.is_dir(follow_symlinks=False):
                    if depth == 0 and not CH_RE.fullmatch(entry.name):
                        continue
                    if entry.name.startswith('.') or entry.name in {'assets', '.git', 'data', '__pycache__'}:
                        continue
                    if depth < 5:
                        stack.append((Path(entry.path), depth+1))
                    continue
                if entry.is_file(follow_symlinks=False) and entry.name.lower().endswith('.pdf'):
                    found.append(Path(entry.path))
                    if len(found) > MAX_PDFS:
                        raise OSError('Too many PDFs to inspect; scan stopped safely')
            except OSError as exc:
                if 'Too many PDFs' in str(exc):
                    raise
                raise OSError('Cannot inspect a Google Drive directory entry: ' + str(exc)) from exc
    return sorted(found, key=str), folders


def _valid_audience_file(path, prefix, audience):
    name = path.name
    return (name.startswith(prefix + '_') and name.endswith('_' + audience + '.pdf')
            and len(name) < 180 and re.fullmatch(r'[A-Za-z0-9_.-]+', name) is not None)


def _lesson_label(path, prefix):
    name = path.name[len(prefix)+1:-len('_Student.pdf')]
    return name.replace('_', ' ').strip()[:110]


def _stable_id(course, kind, drive_id):
    return 'local_' + kind + '_' + hashlib.sha1((course+':'+drive_id).encode('utf-8')).hexdigest()[:16]


def _scan(course):
    folder, prefix = COURSES[course]
    root = _drive_root(course)
    pdfs, dirs = _pdf_inventory(root)
    lessons, supports = [], []
    missing_id = 0
    ignored = 0
    # First index all valid teacher files; student pair uses same stem and folder.
    teachers = {}
    for file in pdfs:
        if _valid_audience_file(file, prefix, 'Teacher') and 'teacher' in file.relative_to(root).parts[:-1]:
            teachers[(file.parent.parent, file.name)] = file
    other_pdfs = 0
    for file in pdfs:
        relative = file.relative_to(root)
        parts = relative.parts
        # Chapter-root PDFs are valid candidates too: ch_04/Copy of student.pdf.
        if len(parts) < 2 or not CH_RE.fullmatch(parts[0]):
            ignored += 1
            continue
        chapter = int(parts[0][3:])
        # Never propose teacher guides, answer keys or private resources as
        # student choices. The named paired teacher files are handled above.
        private_folder = any(part.lower() in PRIVATE_FOLDERS for part in parts[:-1])
        private_name = (file.name.endswith('_Teacher.pdf') or
                        bool(PRIVATE_NAME.search(file.stem)))
        if private_folder or private_name:
            ignored += 1
            continue
        if _valid_audience_file(file, prefix, 'Student'):
            file_id = _file_id(file)
            if not file_id:
                missing_id += 1
                continue
            stem = file.name[:-len('_Student.pdf')]
            teacher = teachers.get((file.parent, stem + '_Teacher.pdf'))
            teacher_id = _file_id(teacher) if teacher else ''
            label = _lesson_label(file, prefix)
            row = {'id': _stable_id(course, 'lesson', file_id),
                   'label': label, 'short_name': label, 'agenda_label': label,
                   'student_filename': file.name, 'chapter': chapter,
                   'student_url': 'https://drive.google.com/file/d/' + file_id + '/view',
                   'teacher_url': ''}
            if teacher_id:
                row['teacher_url'] = 'https://drive.google.com/file/d/' + teacher_id + '/view'
                row['teacher_filename'] = teacher.name
            lessons.append(row)
        elif (file.name.startswith(prefix + '_') and file.name.endswith('.pdf')
              and not file.name.endswith('_Teacher.pdf')
              and re.fullmatch(r'[A-Za-z0-9_.-]+', file.name)):
            # Course-prefixed support PDFs remain optional-row resources.
            file_id = _file_id(file)
            if not file_id:
                missing_id += 1
                continue
            label = file.stem.replace('_', ' ')[:110]
            supports.append({'id': _stable_id(course, 'support', file_id),
                             'label': label, 'filename': file.name,
                             'url': 'https://drive.google.com/file/d/' + file_id + '/view'})
        else:
            # A teacher may copy an arbitrary PDF into any chapter directory.
            # Present it as an explicitly identified Other PDF selection; it is
            # never assigned to a calendar automatically. Do not add a
            # student_filename: the canonical source naming contract intentionally
            # applies only to authored/standardized lesson deliverables.
            file_id = _file_id(file)
            if not file_id:
                missing_id += 1
                continue
            label = ('Other PDF: ' + parts[0] + ' / ' + file.stem.replace('_', ' '))[:110]
            lessons.append({'id': _stable_id(course, 'lesson', file_id),
                            'label': label, 'short_name': label,
                            'agenda_label': label, 'chapter': chapter,
                            'student_url': 'https://drive.google.com/file/d/' + file_id + '/view',
                            'teacher_url': ''})
            other_pdfs += 1
    return {'lessons': lessons, 'supports': supports, 'pdfs': len(pdfs),
            'folders': dirs, 'missing_id': missing_id, 'ignored': ignored,
            'other_pdfs': other_pdfs,
            'course_root': str(root)}


def _unique(old, new, url_key):
    # Old IDs and old URLs win, even if files are later renamed or temporarily removed.
    rows, ids, urls = [], set(), {}
    for item in list(old) + list(new):
        if not isinstance(item, dict):
            continue
        ident, url = item.get('id'), item.get(url_key)
        if not (isinstance(ident,str) and ident and isinstance(url,str) and url):
            continue
        if url in urls:
            # Refresh chapter metadata from today's folder location without
            # replacing established IDs, labels, or teacher-approved links.
            if url_key == 'student_url' and isinstance(item.get('chapter'), int) and 1 <= item['chapter'] <= 99:
                rows[urls[url]]['chapter'] = item['chapter']
            # Newly synced teacher guides may arrive after the student PDF.
            # Preserve the student registration but fill/update the verified pair.
            if url_key == 'student_url' and item.get('teacher_url'):
                existing = rows[urls[url]]
                existing['teacher_url'] = item['teacher_url']
                if item.get('teacher_filename'):
                    existing['teacher_filename'] = item['teacher_filename']
            continue
        if ident not in ids:
            rows.append(dict(item))
            ids.add(ident)
            urls[url] = len(rows)-1
    return rows


def scan(course):
    """Refresh a course's additive local index. Returns an explicit status and counts."""
    if course not in COURSES:
        return {'ok': False, 'error': 'Unknown course', 'status': 'error'}
    with LOCK:
        before = _load(CACHE_DIR / (course + '.json'))
        try:
            scanned = _scan(course)
            lessons = _unique(before.get('lessons', []), scanned['lessons'], 'student_url')
            supports = _unique(before.get('supports', []), scanned['supports'], 'url')
            earlier = {x.get('student_url') for x in before.get('lessons', []) if isinstance(x, dict)}
            new_count = sum(x['student_url'] not in earlier for x in scanned['lessons'])
            now = datetime.datetime.now(datetime.timezone.utc).isoformat()
            updated = {'schema': SCHEMA, 'course': course, 'scanned_at': now,
                       'lessons': lessons, 'supports': supports}
            CACHE_DIR.mkdir(parents=True, exist_ok=True)
            out = CACHE_DIR / (course + '.json')
            temporary = out.with_name(out.name + '.tmp')
            temporary.write_text(json.dumps(updated, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
            os.replace(temporary, out)
            return {'ok': True, 'status': 'complete', 'new_count': new_count,
                    'total_lessons': len(lessons), 'total_supports': len(supports),
                    'checked_at': now, 'pdfs_checked': scanned['pdfs'],
                    'missing_id': scanned['missing_id'], 'ignored': scanned['ignored'],
                    'other_pdfs': scanned['other_pdfs'],
                    'folders_checked': scanned['folders']}
        except (OSError, ValueError, TypeError, UnicodeError) as exc:
            return {'ok': False, 'status': 'error', 'error': str(exc),
                    'new_count': 0, 'total_lessons': len(before.get('lessons', [])),
                    'total_supports': len(before.get('supports', []))}


# macOS may deny CloudStorage enumeration to the detached Planner HTTP server
# while permitting a teacher-launched Terminal command. A terminal helper uses
# this exact scanner and writes ONLY the same per-user metadata cache.
TERMINAL_PENDING = CACHE_DIR / 'terminal_pending.json'
TERMINAL_RESULT = CACHE_DIR / 'terminal_result.json'


def _atomic_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(tmp, path)


def _plain_json(path):
    try:
        val = json.loads(path.read_text(encoding='utf-8'))
        return val if isinstance(val, dict) else {}
    except (OSError, ValueError, TypeError, UnicodeError):
        return {}


def begin_terminal_scan(course):
    """Launch a fixed, known .command through macOS Terminal on user click.

    Never runs user input as shell, requests permissions, or uses Drive APIs.
    On another platform fail clearly instead of running a simulated process.
    """
    if course not in COURSES:
        return {'ok': False, 'error': 'Unknown course'}
    if sys.platform != 'darwin':
        return {'ok': False, 'error': 'Terminal fallback requires macOS'}
    runner = (Path(__file__).resolve().parents[2] / 'Tools' / 'drive_local_probe'
              / 'Run_MAPS_Planner_Drive_Scan.command')
    if not runner.is_file():
        return {'ok': False, 'error': 'Terminal scanner command is not installed'}
    with LOCK:
        pending = _plain_json(TERMINAL_PENDING)
        done = _plain_json(TERMINAL_RESULT)
        # One shared scan checks all three courses. Avoid opening duplicates.
        if (pending.get('token') and isinstance(pending.get('started_at'), (int, float))
                and time.time() - pending['started_at'] < 100
                and done.get('token') != pending['token']):
            return {'ok': True, 'token': pending['token'], 'launch': 'already-running'}
        token = secrets.token_hex(16)
        _atomic_json(TERMINAL_PENDING, {'token': token, 'started_at': time.time(),
                                       'course': course})
        try:
            launched = subprocess.run(['/usr/bin/open', '-a', 'Terminal', str(runner)],
                                      capture_output=True, text=True, timeout=12,
                                      check=False)
            if launched.returncode:
                raise OSError((launched.stderr or launched.stdout or 'Terminal did not open').strip()[:240])
        except (OSError, subprocess.SubprocessError) as exc:
            _atomic_json(TERMINAL_RESULT, {'token': token, 'completed': True,
                                           'error': 'Could not open Terminal: '+str(exc)[:260]})
            return {'ok': False, 'error': 'Could not open Terminal. Run the installed scanner .command from Finder.'}
        return {'ok': True, 'token': token, 'launch': 'terminal'}


def terminal_scan_status(course, token):
    """Poll a fixed local status file; never touches the protected Drive mount."""
    if course not in COURSES or not isinstance(token, str) or not re.fullmatch(r'[a-f0-9]{32}', token):
        return {'ok': False, 'error': 'Invalid scanner request'}
    done = _plain_json(TERMINAL_RESULT)
    if done.get('token') == token and done.get('completed') is True:
        result = done.get('courses', {}).get(course, {}) if isinstance(done.get('courses'), dict) else {}
        if not isinstance(result, dict):
            result = {}
        return {'ok': True, 'complete': True, 'scan': result,
                'error': done.get('error', '')}
    pending = _plain_json(TERMINAL_PENDING)
    if pending.get('token') == token:
        return {'ok': True, 'complete': False}
    return {'ok': False, 'error': 'Scanner request is no longer active'}


def terminal_main():
    """Entry point executed ONLY by the teacher-facing Terminal .command."""
    pending = _plain_json(TERMINAL_PENDING)
    token = pending.get('token')
    if not isinstance(token, str) or not re.fullmatch(r'[a-f0-9]{32}', token):
        print('No Planner scan request is pending. Checking all three courses anyway.')
        token = secrets.token_hex(16)
        _atomic_json(TERMINAL_PENDING, {'token': token, 'started_at': time.time(),
                                       'course': 'all'})
    results = {}
    for course in ('algebra1', 'apcalc', 'physics'):
        print('Checking', course, '... ', end='', flush=True)
        try:
            item = scan(course)
        except Exception as exc:
            item = {'ok': False, 'error': type(exc).__name__ + ': ' + str(exc)[:260]}
        results[course] = item
        if item.get('ok'):
            print(str(item.get('total_lessons', 0)) + ' registered PDFs in local cache')
        else:
            print('Not available:', item.get('error', 'unknown error'))
    _atomic_json(TERMINAL_RESULT, {'token': token, 'completed': True,
                                   'courses': results, 'completed_at': time.time()})
    print('Done. Return to the Planner. You can close this Terminal window.')
    return 0


if __name__ == '__main__':
    if len(sys.argv) == 2 and sys.argv[1] == '--terminal-run':
        raise SystemExit(terminal_main())
    print('Use the installed Run_MAPS_Planner_Drive_Scan.command launcher.')
    raise SystemExit(2)
