#!/usr/bin/env python3
"""MAPS Google Drive for Desktop diagnostic; never modifies Drive files.

Reads course folder names and PDF metadata only. Writes a small report and an
optional inventory snapshot OUTSIDE Google Drive to compare subsequent runs.
No API credentials, Google Cloud, Git operations, PDF contents, or network calls.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import plistlib
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

COURSES = ("Algebra 1", "AP Calculus", "Physics")
DRIVE_LINK = re.compile(r"https?://drive\.google\.com/(?:file/d/[A-Za-z0-9_-]{18,}(?:/view)?|open\?id=[A-Za-z0-9_-]{18,})[^\s\"'<>\x00\x01-\x1f\\]*", re.I)
FILE_ID = re.compile(r"^[A-Za-z0-9_-]{18,120}$")
MAX_FILES_PER_COURSE = 2500
MAX_DIRECTORIES_PER_COURSE = 500
MAX_METADATA_SAMPLES = 9
IGNORED_DIRS = {".git", ".trash", ".DS_Store", "__MACOSX", ".Spotlight-V100"}
KNOWN_ID_XATTRS = {
    "com.google.drivefs.item-id", "com.google.drivefs.file-id", "com.google.drivefs.id",
    "com.google.drive.item-id", "com.google.drive.file-id",
}


def display(path: Path | str) -> str:
    s = str(path)
    home = str(Path.home())
    return "~" + s[len(home):] if s.startswith(home + os.sep) else s


def to_root(path: Path) -> Path:
    # Accept __MAPS_Courses, ~Curriculum, or an individual course folder.
    if path.name in COURSES and path.parent.name == "__MAPS_Courses":
        return path.parent
    if path.name == "__MAPS_Courses":
        return path
    if path.name == "~Curriculum":
        return path / "__MAPS_Courses"
    if (path / "__MAPS_Courses").is_dir():
        return path / "__MAPS_Courses"
    return path


def candidates(override: str | None, observations: list[str]) -> list[Path]:
    paths: list[Path] = []
    if override:
        paths.append(to_root(Path(override).expanduser()))
        return paths
    env = os.environ.get("MAPS_LESSON_DRIVE_ROOT", "").strip()
    if env:
        paths.append(to_root(Path(env).expanduser()))
    cloud = Path.home() / "Library" / "CloudStorage"
    try:
        with os.scandir(cloud) as entries:
            cloud_dirs = [Path(e.path) for e in entries if e.name.startswith("GoogleDrive-") and e.is_dir(follow_symlinks=False)]
    except OSError as exc:
        observations.append(f"CloudStorage listing: {type(exc).__name__}: {exc.strerror or exc}")
        cloud_dirs = []
    for mount in cloud_dirs:
        for base in (mount / "My Drive", mount / "MyDrive", mount):
            paths.extend((base / "~Curriculum" / "__MAPS_Courses", base / "__MAPS_Courses"))
    for base in (Path.home() / "Google Drive", Path.home() / "GoogleDrive", Path("/Volumes/GoogleDrive")):
        for parent in (base / "My Drive", base):
            paths.extend((parent / "~Curriculum" / "__MAPS_Courses", parent / "__MAPS_Courses"))
    distinct: list[Path] = []
    seen = set()
    for p in paths:
        k = str(p)
        if k not in seen:
            distinct.append(p)
            seen.add(k)
    return distinct


def can_list(folder: Path) -> tuple[bool, str]:
    try:
        with os.scandir(folder) as it:
            next(it, None)
        return True, ""
    except OSError as exc:
        return False, f"{type(exc).__name__}: {exc.strerror or exc}"


def find_root(override: str | None, observations: list[str]) -> tuple[Path | None, list[str]]:
    tried: list[str] = []
    for folder in candidates(override, observations):
        try:
            ok, why = can_list(folder)
        except Exception as exc:
            ok, why = False, type(exc).__name__
        if ok:
            return folder, tried
        if folder.exists():
            tried.append(f"FOUND but cannot list {display(folder)}: {why}")
        elif override:
            tried.append(f"Specified folder not found: {display(folder)}")
    return None, tried


def scan_course(folder: Path) -> dict[str, Any]:
    result: dict[str, Any] = {"folder": display(folder), "status": "OK", "pdfs": {}, "errors": [], "directories": 0, "entries": 0}
    visited = 0
    queue = [folder]
    while queue:
        current = queue.pop(0)
        visited += 1
        if visited > MAX_DIRECTORIES_PER_COURSE:
            result["status"] = "LIMIT_REACHED"
            result["errors"].append("Directory scan limit reached; partial inventory")
            break
        result["directories"] += 1
        try:
            with os.scandir(current) as iterator:
                entries = list(iterator)
        except OSError as exc:
            result["status"] = "PARTIAL" if current != folder else "UNREADABLE"
            result["errors"].append(f"{display(current)}: {type(exc).__name__}: {exc.strerror or exc}")
            if current == folder:
                break
            continue
        for entry in entries:
            if entry.name.startswith(".") or entry.name in IGNORED_DIRS:
                continue
            try:
                if entry.is_symlink():
                    continue
                if entry.is_dir(follow_symlinks=False):
                    # Course roots contain ch_NN folders; their lesson subfolders
                    # and optional teacher directories may be arbitrarily named.
                    queue.append(Path(entry.path))
                elif entry.is_file(follow_symlinks=False) and entry.name.lower().endswith(".pdf"):
                    st = entry.stat(follow_symlinks=False)
                    key = str(Path(entry.path).relative_to(folder))
                    result["pdfs"][key] = {"size": st.st_size, "mtime_ns": st.st_mtime_ns}
                    if len(result["pdfs"]) >= MAX_FILES_PER_COURSE:
                        result["status"] = "LIMIT_REACHED"
                        result["errors"].append("PDF scan limit reached; partial inventory")
                        queue.clear()
                        break
                result["entries"] += 1
            except OSError as exc:
                if len(result["errors"]) < 12:
                    result["errors"].append(f"{entry.name}: {type(exc).__name__}: {exc.strerror or exc}")
                result["status"] = "PARTIAL"
    return result


def _decode(value: bytes) -> str:
    try:
        obj = plistlib.loads(value)
        return json.dumps(obj, ensure_ascii=False, default=str)
    except Exception:
        return value.decode("utf-8", errors="replace")


def metadata(path: Path) -> dict[str, Any]:
    """Inspect selected non-content metadata; never assume os.listxattr exists.

    Some macOS Python distributions omit the os extended-attribute functions.
    macOS provides /usr/bin/xattr as a system tool. Failure to query any xattr
    must remain a reportable diagnostic, never a fatal scan error.
    """
    result: dict[str, Any] = {
        "path": display(path), "xattr_names": [], "urls": [],
        "possible_file_ids": [], "error": "", "mdls_status": "",
        "xattr_status": "",
    }
    strings: list[str] = []
    names: list[str] = []
    read_xattr = None

    if sys.platform == "darwin":
        # macOS system command works even when Python has no os.listxattr.
        try:
            cp = subprocess.run(
                ["/usr/bin/xattr", str(path)],
                capture_output=True, text=True, timeout=8, check=False,
            )
            result["xattr_status"] = f"macOS xattr command exit={cp.returncode}"
            if cp.returncode == 0:
                names = [name.strip() for name in cp.stdout.splitlines() if name.strip()]

                def read_xattr(name: str) -> bytes | None:
                    cp_value = subprocess.run(
                        ["/usr/bin/xattr", "-p", "-x", name, str(path)],
                        capture_output=True, text=True, timeout=8, check=False,
                    )
                    if cp_value.returncode != 0:
                        return None
                    return bytes.fromhex(cp_value.stdout)
            else:
                result["error"] = "xattr listing failed: " + (cp.stderr.strip()[:240] or "permission denied or unavailable")
        except (OSError, subprocess.TimeoutExpired, ValueError) as exc:
            result["error"] = f"xattr tool unavailable: {type(exc).__name__}: {exc}"
            result["xattr_status"] = "unavailable"
    else:
        list_func = getattr(os, "listxattr", None)
        get_func = getattr(os, "getxattr", None)
        if callable(list_func) and callable(get_func):
            try:
                names = list_func(path, follow_symlinks=False)
                result["xattr_status"] = "Python os extended attributes available"

                def read_xattr(name: str) -> bytes | None:
                    return get_func(path, name, follow_symlinks=False)
            except (OSError, TypeError, NotImplementedError) as exc:
                result["error"] = f"xattr: {type(exc).__name__}: {exc}"
        else:
            result["xattr_status"] = "Python os extended attributes unavailable"

    result["xattr_names"] = sorted(
        n for n in names if "token" not in n.lower() and "auth" not in n.lower()
    )[:30]
    for name in names:
        if name not in KNOWN_ID_XATTRS and not any(
            key in name.lower() for key in ("url", "wherefrom", "drive", "fileprovider")
        ):
            continue
        try:
            if read_xattr is None:
                continue
            raw = read_xattr(name)
            if raw is None or len(raw) > 16384:
                continue
            value = _decode(raw)
            strings.append(value)
            if name in KNOWN_ID_XATTRS and FILE_ID.fullmatch(value.strip()):
                result["possible_file_ids"].append(value.strip())
        except (OSError, TypeError, ValueError, subprocess.TimeoutExpired):
            # A single restricted or malformed attribute cannot abort the report.
            pass

    if sys.platform == "darwin":
        try:
            cp = subprocess.run(
                ["/usr/bin/mdls", "-name", "kMDItemURL", "-name", "kMDItemWhereFroms",
                 "-name", "kMDItemCloudDocsDocumentIdentifier", str(path)],
                capture_output=True, text=True, timeout=8, check=False,
            )
            result["mdls_status"] = f"exit={cp.returncode}"
            strings.append(cp.stdout[:8192])
        except (OSError, subprocess.TimeoutExpired) as exc:
            result["mdls_status"] = type(exc).__name__
    else:
        result["mdls_status"] = "macOS only"
    urls = []
    for string in strings:
        for url in DRIVE_LINK.findall(string):
            url = url.rstrip(")]},;\\")
            if url not in urls:
                urls.append(url)
    result["urls"] = urls[:5]
    result["possible_file_ids"] = list(dict.fromkeys(result["possible_file_ids"]))[:5]
    return result


def report(root: Path | None, courses: dict[str, dict], observations: list[str], tried: list[str], old: dict) -> tuple[str, dict]:
    now = dt.datetime.now(dt.timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    lines = ["MAPS LOCAL GOOGLE DRIVE DIAGNOSTIC", "=" * 62, f"Run: {now}", f"Python: {sys.version.split()[0]} | Platform: {sys.platform}", "Drive contents: NOT MODIFIED; no network, OAuth, or file downloads", ""]
    new_snapshot: dict[str, Any] = {"schema": "maps-drive-diagnostic-snapshot/1", "root": str(root or ""), "courses": {}}
    if root is None:
        lines += ["RESULT: LOCAL GOOGLE DRIVE ROOT NOT FOUND OR NOT READABLE", "", "Checked standard Google Drive for desktop locations and optional configured root."]
        for x in observations + tried:
            lines.append(" - " + x)
        lines += ["", "If your synced course folder is somewhere else, drag the __MAPS_Courses folder", "onto the Terminal window after typing: python3 <script path> --root "]
        return "\n".join(lines) + "\n", new_snapshot
    lines += [f"ROOT FOUND: {display(root)}", "RESULT: Folder enumeration works at the root", ""]
    prev_courses = old.get("courses", {}) if old.get("root") == str(root) else {}
    for course in COURSES:
        scan = courses[course]
        files = scan["pdfs"]
        prev = (prev_courses.get(course) or {}).get("pdfs") if isinstance(prev_courses, dict) else None
        prior_exists = isinstance(prev, dict)
        new = sorted(k for k in files if prior_exists and k not in prev)
        changed = sorted(k for k in files if prior_exists and k in prev and prev[k] != files[k])
        new_snapshot["courses"][course] = {"pdfs": files}
        lines += [f"{course}: {scan['status']}", f"  PDFs found: {len(files)} | Folders checked: {scan['directories']}"]
        lines += [f"  Since last run: {len(new)} NEW / {len(changed)} CHANGED" if prior_exists else "  First successful run: building initial comparison snapshot"]
        for item in (new[:8] if new else sorted(files, key=lambda k: files[k]["mtime_ns"], reverse=True)[:5]):
            lines.append("   " + ("NEW: " if new else "PDF: ") + item)
        for item in changed[:6]:
            lines.append("   CHANGED: " + item)
        for error in scan["errors"][:10]:
            lines.append("   ACCESS ISSUE: " + error)
        lines.append("")
    good = [c for c in COURSES if courses[c]["pdfs"]]
    unreadable = [c for c in COURSES if courses[c]["status"] != "OK"]
    lines += [f"SUMMARY: {len(good)}/3 courses have readable PDF files; {len(unreadable)} courses have access/scan limits", "", "GOOGLE DRIVE LINK METADATA TEST (newest PDF per course)"]
    all_links: list[str] = []
    total = 0
    for course in COURSES:
        files = courses[course]["pdfs"]
        for rel in sorted(files, key=lambda k: files[k]["mtime_ns"], reverse=True)[:3]:
            if total >= MAX_METADATA_SAMPLES:
                break
            total += 1
            try:
                doc = metadata(root / course / rel)
            except Exception as exc:
                # Preserve the inventory and report even if an unexpected
                # metadata provider error occurs on one individual file.
                doc = {
                    "xattr_names": [], "mdls_status": "not completed",
                    "xattr_status": "not completed", "error": f"{type(exc).__name__}: {exc}",
                    "urls": [], "possible_file_ids": [],
                }
            lines.append("- " + course + "/" + rel)
            lines.append("  xattr names: " + (", ".join(doc["xattr_names"]) or "none readable"))
            lines.append("  xattr method: " + doc.get("xattr_status", "unknown"))
            lines.append("  Spotlight/mdls: " + doc["mdls_status"])
            if doc["error"]:
                lines.append("  metadata warning: " + doc["error"])
            for url in doc["urls"]:
                lines.append("  DRIVE URL FOUND: " + url)
                all_links.append(url)
            for maybe in doc["possible_file_ids"]:
                lines.append("  POSSIBLE FILE ID (NOT VERIFIED): " + maybe)
            if not doc["urls"] and not doc["possible_file_ids"]:
                lines.append("  No shareable URL or recognized Drive file-ID key in sampled metadata")
    lines += ["", f"LINK RESULT: {'At least one Google URL found' if all_links else 'No Google URL found in sampled file metadata'}", "", "INTERPRETATION:", "- Readable PDF inventory means local new-file detection is feasible.", "- A shareable link is confirmed ONLY when an actual Google Drive URL is found.", "- A file ID candidate from metadata needs independent validation.", "- Finding no link here does not prove Finder cannot copy one interactively.", "- Scanning never changes Drive sharing permissions or publishes anything."]
    return "\n".join(lines) + "\n", new_snapshot


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only Google Drive for Desktop folder and link-metadata test")
    parser.add_argument("--root", help="Optional path to __MAPS_Courses, ~Curriculum, or a single course folder")
    parser.add_argument("--output", type=Path, help="Diagnostic report path (default ~/Downloads)")
    parser.add_argument("--snapshot", type=Path, help="Comparison file outside Drive")
    parser.add_argument("--no-snapshot", action="store_true", help="Do not save/update the comparison snapshot")
    args = parser.parse_args(argv)
    snapshot = (args.snapshot or (Path.home() / "Library" / "Application Support" / "MAPS_Drive_Local_Probe" / "inventory.json")).expanduser()
    old = {}
    try:
        old = json.loads(snapshot.read_text(encoding="utf-8"))
        if old.get("schema") != "maps-drive-diagnostic-snapshot/1":
            old = {}
    except (OSError, ValueError, TypeError):
        pass
    observations: list[str] = []
    root, tried = find_root(args.root, observations)
    courses = {name: scan_course(root / name) for name in COURSES} if root else {}
    content, new_snapshot = report(root, courses, observations, tried, old)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    output = (args.output or (Path.home() / "Downloads" / f"MAPS_Google_Drive_Local_Test_{stamp}.txt")).expanduser()
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(content, encoding="utf-8")
        print(content)
        print("REPORT SAVED: " + display(output))
    except OSError as exc:
        print(content)
        print("REPORT COULD NOT BE SAVED: " + repr(exc))
        return 1
    # Never replace a previously good inventory with a failed/partial scan.
    successful = root is not None and all(courses[c]["status"] == "OK" for c in COURSES)
    if successful and not args.no_snapshot:
        try:
            snapshot.parent.mkdir(parents=True, exist_ok=True)
            temp = snapshot.with_suffix(".tmp")
            temp.write_text(json.dumps(new_snapshot, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            os.replace(temp, snapshot)
            print("NEXT RUN: Will show newly added/changed PDFs compared with this inventory.")
        except OSError as exc:
            print("COMPARISON SNAPSHOT COULD NOT BE SAVED: " + repr(exc))
    if root is None:
        print("TIP: You can also run this with --root '/your/actual/__MAPS_Courses' to test a custom location.")
        return 2
    return 0 if successful else 3


if __name__ == "__main__":
    raise SystemExit(main())
