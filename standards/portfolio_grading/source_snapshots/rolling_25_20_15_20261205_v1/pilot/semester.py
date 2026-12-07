"""Isolated 30-student semester simulator, separate from pilot.sqlite.

Synthetic question-to-goal routing is deliberately illustrative.
Regular Quick Checks are mapped and Checkpoints are personalized.
Learning-goal grades use recent reached questions, never nine-state steps.
This does not touch the separate pilot or any real students.
"""
from __future__ import annotations

import random
import secrets
import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from contextlib import closing

from .grading import GRADE_ORDER, RULES_VERSION
from .rolling import (VERSION as ROLLING_VERSION, from_database as rolling_evidence,
                      window_for_intro_week, assessment_color)

MARKER = "CPM_TOOLS_2_SEMESTER_SIMULATOR_SYNTHETIC_ONLY"
# The 18-week schedule has 72 Tue-Fri Quick Checks plus nine alternate-Monday
# Checkpoints. Exams are diagnostic markers on ordinary scheduled checks.
MAX_CHECKS = 81
SCHEDULE_VERSION = 'ROTATION-MONDAY-CHECKPOINT-20261205-v2'


def _schedule():
    output = []
    qc = 0
    for week in range(1,19):
        focus=WEEKLY_FOCUS[week-1]
        if week % 2 == 0:
            output.append({'no':len(output)+1,'week':week,'day':'Mon',
                           'kind':'checkpoint','focus':focus,'qc':None})
        for day in DAYS:
            qc += 1
            kind = 'midterm' if qc == 36 else 'final' if qc == 72 else 'quick_check'
            output.append({'no':len(output)+1,'week':week,'day':day,
                           'kind':kind,'focus':focus,'qc':qc})
    assert len(output) == MAX_CHECKS and qc == 72
    return tuple(output)


def schedule():
    return _schedule()

DAYS = ("Tue", "Wed", "Thu", "Fri")
NAMES = (
    "Jordan Adams", "Avery Baker", "Sam Bennett", "Cameron Brooks", "Taylor Carter",
    "Morgan Chen", "Riley Diaz", "Casey Ellis", "Parker Foster", "Quinn Garcia",
    "Drew Hall", "Blake Ingram", "Jamie Jackson", "Skyler Kim", "Emerson Lewis",
    "Alex Martin", "Charlie Nguyen", "Rowan Ortiz", "Reese Patel", "Harper Quinn",
    "Dakota Ramirez", "Sage Scott", "Milan Turner", "Finley Underwood", "Kendall Vega",
    "Hayden Walker", "Ellis Xu", "Addison Young", "Logan Zhang", "Robin Zimmerman",
)
# Same 11 authentic Algebra 1 CPM section goals as the canonical assessment-plan file.
GOALS = (
    ("1.1", "Growing patterns", 1),
    ("1.2", "Functions, graphs, domain and range", 2),
    ("2.1", "Linear relationships", 4),
    ("2.2", "Slope and modeling", 5),
    ("2.3", "Equations of lines", 6),
    ("3.1", "Exponent properties", 8),
    ("3.2", "Distributive property and expressions", 9),
    ("3.3", "Solving and rearranging equations", 11),
    ("4.1", "Modeling with equations", 14),
    ("4.2", "Systems of equations", 15),
    ("4.3", "Applications of systems", 17),
)
WEEKLY_FOCUS = (0, 1, 1, 2, 3, 4, 4, 5, 6, 6, 7, 7, 7, 8, 9, 9, 10, 10)
PROFILES = ("Improving", "Repeated difficulty", "Strong", "Mixed", "Late recovery", "Uneven")
PERSISTENT_NONMASTERY_SIDS = (14,29)  # Two fictional profiles to stress-test I.
CONSISTENT_MASTERY_SIDS = (3,21)  # Two fictional profiles to test durable A.


def student_profile(sid):
    if sid in PERSISTENT_NONMASTERY_SIDS:return "Persistent non-mastery"
    if sid in CONSISTENT_MASTERY_SIDS:return "Consistent mastery"
    return PROFILES[(sid-1)%6]


SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY,v TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS students(sid INTEGER PRIMARY KEY, name TEXT NOT NULL, profile TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS goals(gid INTEGER PRIMARY KEY, code TEXT NOT NULL, title TEXT NOT NULL, intro_week INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS checks(no INTEGER PRIMARY KEY,week INTEGER NOT NULL,day TEXT NOT NULL,focus INTEGER NOT NULL,
                                    kind TEXT NOT NULL CHECK(kind IN ('quick_check','final')));
CREATE TABLE IF NOT EXISTS items(no INTEGER NOT NULL,sid INTEGER NOT NULL,pos INTEGER NOT NULL,gid INTEGER NOT NULL,
                                 result TEXT NOT NULL CHECK(result IN ('G','Y','R','N')),
                                 PRIMARY KEY(no,sid,pos), FOREIGN KEY(no) REFERENCES checks(no));
CREATE TABLE IF NOT EXISTS evidence(no INTEGER NOT NULL,sid INTEGER NOT NULL,gid INTEGER NOT NULL,color TEXT NOT NULL CHECK(color IN ('G','Y','R')),
                                    suggested TEXT NOT NULL,prior TEXT,reason TEXT NOT NULL,
                                    PRIMARY KEY(no,sid,gid),FOREIGN KEY(no) REFERENCES checks(no));
CREATE TABLE IF NOT EXISTS snapshots(no INTEGER NOT NULL,sid INTEGER NOT NULL,gid INTEGER NOT NULL,grade TEXT,assessments INTEGER NOT NULL,
                                     PRIMARY KEY(no,sid,gid),FOREIGN KEY(no) REFERENCES checks(no));
CREATE TABLE IF NOT EXISTS summatives(no INTEGER PRIMARY KEY,kind TEXT NOT NULL CHECK(kind IN ('midterm','final')));
CREATE TABLE IF NOT EXISTS checkpoint_events(no INTEGER PRIMARY KEY REFERENCES checks(no));
-- Entire scheduled class event not administered (holiday, weather, disruption).
CREATE TABLE IF NOT EXISTS cancelled_events(no INTEGER PRIMARY KEY REFERENCES checks(no));
-- Individual student did not take this scheduled event; no question results.
CREATE TABLE IF NOT EXISTS missed_students(no INTEGER NOT NULL REFERENCES checks(no),
                                         sid INTEGER NOT NULL REFERENCES students(sid),
                                         PRIMARY KEY(no,sid));
CREATE TABLE IF NOT EXISTS adjustments(rowid INTEGER PRIMARY KEY AUTOINCREMENT,no INTEGER NOT NULL,sid INTEGER NOT NULL,gid INTEGER NOT NULL,
                                       original TEXT NOT NULL,replacement TEXT NOT NULL,
                                       FOREIGN KEY(no) REFERENCES checks(no));
CREATE INDEX IF NOT EXISTS idx_sem_evidence ON evidence(sid,gid,no);
CREATE INDEX IF NOT EXISTS idx_sem_items ON items(no,sid);
CREATE INDEX IF NOT EXISTS idx_sem_rolling ON items(sid,gid,no,pos);
"""


def db_path(data_root):
    root = Path(data_root).expanduser().resolve()
    if root.name != "CPM_Tools_Portfolio_Data_2":
        raise ValueError("Semester simulator must use isolated CPM_Tools_Portfolio_Data_2 folder")
    root.mkdir(parents=True, exist_ok=True)
    return root / "semester_simulator.sqlite3"


def connect(data_root):
    path = db_path(data_root)
    con = sqlite3.connect(str(path), timeout=10)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys=ON")
    con.execute("PRAGMA busy_timeout=10000")
    return con


def setup(con):
    con.executescript(SCHEMA)
    marker = con.execute("SELECT v FROM meta WHERE k='marker'").fetchone()
    if marker and marker[0] != MARKER:
        raise ValueError("Incorrect synthetic semester database marker")
    if marker is None:
        if any(con.execute("SELECT count(*) FROM " + name).fetchone()[0] for name in
               ("students", "checks", "items", "evidence", "snapshots")):
            raise ValueError("Refusing to seed nonempty unknown semester database")
        con.execute("INSERT INTO meta VALUES (?,?)", ("marker", MARKER))
        con.execute("INSERT INTO meta VALUES (?,?)", ("version", "1"))
        con.execute("INSERT INTO meta VALUES (?,?)", ("seed", str(secrets.randbits(32))))
        for i, name in enumerate(NAMES, 1):
            con.execute("INSERT INTO students VALUES (?,?,?)", (i, name, student_profile(i)))
        for i, (code, title, week) in enumerate(GOALS):
            con.execute("INSERT INTO goals VALUES (?,?,?,?)", (i, code, title, week))
        con.commit()
    elif con.execute("SELECT v FROM meta WHERE k='version'").fetchone()[0] != "1":
        raise ValueError("Unsupported semester simulator schema; no automatic migration")
    elif (con.execute("SELECT count(*) FROM students").fetchone()[0] != 30 or
          con.execute("SELECT count(*) FROM goals").fetchone()[0] != len(GOALS)):
        raise ValueError("Unexpected semester roster or goal catalog")
    # Old completed runs remain viewable and are NEVER silently regraded.
    # New version is activated only for an empty run or via New semester.
    model=con.execute("SELECT v FROM meta WHERE k='grading_model'").fetchone()
    if model is None:
        completed=con.execute('SELECT count(*) FROM checks').fetchone()[0]
        con.execute("INSERT INTO meta VALUES (?,?)",('grading_model',
            'legacy_archive_required' if completed else ROLLING_VERSION))
        con.commit()
    elif model[0] != ROLLING_VERSION and con.execute('SELECT count(*) FROM checks').fetchone()[0] == 0:
        # An empty pre-upgrade run has no previous grades to archive or lose.
        con.execute("UPDATE meta SET v=? WHERE k='grading_model'", (ROLLING_VERSION,))
        con.commit()


def _regular_plan(week, day, focus):
    '''Same curriculum-based rotation for every fictional student.

    Three slots establish current learning; five older slots rotate across all
    taught goals. Repeat older goals when there aren't five taught yet. This
    is intentionally a *coverage map*, not individualized daily ranking.
    '''
    introduced=[g for g,(_,_,w) in enumerate(GOALS) if w<=week]
    older=[g for g in introduced if g!=focus]
    if not older:
        return [focus]*8
    if len(older)==1:
        return [focus]*4+[older[0]]*4
    # Preserve meaningful depth for current learning; older goals cycle
    # by lesson week and Tue-Fri index, not student grade or score.
    current_count=3
    idx=DAYS.index(day)
    anchor=(4*(week-1)+idx*5) % len(older)
    return [focus]*current_count+[older[(anchor+i)%len(older)] for i in range(8-current_count)]


def _checkpoint_priority(con, sid, gid, before, week):
    '''Extra evidence where useful, not merely the lowest letter grades.

    Values are simulation priorities, NOT student achievement ratings.
    Recovery, low opportunity count, long unassessed goals and inconsistency
    are deliberately eligible even when recent work is green.
    '''
    hist=con.execute('''SELECT c.week,e.color,e.no FROM evidence e JOIN checks c ON c.no=e.no
        WHERE e.sid=? AND e.gid=? AND e.no<? ORDER BY e.no''',(sid,gid,before)).fetchall()
    if not hist:
        return 150.0
    colors=[r['color'] for r in hist]
    tail=colors[-6:]
    last_week=hist[-1]['week']
    age=max(0,week-last_week)
    reds=tail.count('R'); yellows=tail.count('Y'); greens=tail.count('G')
    prior=con.execute('SELECT grade FROM snapshots WHERE no=? AND sid=? AND gid=?',
                      (before-1,sid,gid)).fetchone()
    grade=prior['grade'] if prior else None
    numeric_score = float(grade[:-1]) if grade and grade.endswith('%') else None
    # Low evidence, need to detect changes, and evidence gaps all matter.
    priority=12+max(0,3-len(hist))*21+min(11,age)*5
    priority+=reds*6+yellows*3
    if tail[-1]=='R': priority+=22
    if tail[-1]=='Y': priority+=10
    # Rapidly recovering students should not lose chances to advance.
    if greens>=2 and any(x in ('R','Y') for x in tail):priority+=22
    if tail[-1]=='G' and len(tail)>=2 and tail[-2]=='G' and (numeric_score is None or numeric_score<80):
        priority+=17
    if len(set(tail))>=3:priority+=10
    if numeric_score is not None and numeric_score<60: priority+=14
    # Established mastery still earns scheduled rotation/retention checks;
    # Checkpoint slots are more useful when evidence is uncertain.
    if greens>=4 and reds==0 and numeric_score is not None and numeric_score>=80:
        priority-=24
    # n=0 or not reached can mean too little valid evidence; never count N as R.
    n_unreached=con.execute('SELECT count(*) FROM items WHERE sid=? AND gid=? AND result="N" AND no<?',
                            (sid,gid,before)).fetchone()[0]
    return priority+min(3,n_unreached)*4


def _checkpoint_plan(con,sid,next_no,week):
    introduced=[g for g,(_,_,w) in enumerate(GOALS) if w<=week]
    priority=sorted(introduced,key=lambda g:(-_checkpoint_priority(con,sid,g,next_no,week),g))
    selected=priority[:min(5,len(priority))]
    count=8 if len(selected)<=2 else 10 if len(selected)<=4 else 12
    # Every selected goal receives multiple question samples; this remains
    # ONE grade occasion per goal for the Checkpoint.
    plan=[]
    for i in range(count):
        plan.append(selected[i%len(selected)])
    return plan


def question_goals(con,sid,next_no):
    if not 1<=next_no<=MAX_CHECKS:raise ValueError('Assessment number out of range')
    event=schedule()[next_no-1]
    if event['kind']=='checkpoint':
        return _checkpoint_plan(con,sid,next_no,event['week'])
    return _regular_plan(event['week'],event['day'],event['focus'])


def _question_result(seed, no, sid, gid, pos, *, week=None):
    if week is None: week = (no - 1) // 4 + 1
    weeks_exposed = week - GOALS[gid][2]
    student = (sid - 1) % 6
    if sid in CONSISTENT_MASTERY_SIDS:
        rng=random.Random(seed ^ (no * 48271 + sid * 2654435761 + gid * 104729 + pos * 9973))
        if pos>=7 and rng.random()<.015:return 'N'
        roll=rng.random()
        return 'G' if roll<.985 else 'Y' if roll<.995 else 'R'
    if sid in PERSISTENT_NONMASTERY_SIDS:
        rng=random.Random(seed ^ (no * 48271 + sid * 2654435761 + gid * 104729 + pos * 9973))
        if pos>=7 and rng.random()<.08:return 'N'
        roll=rng.random()
        return 'G' if roll<.025 else 'Y' if roll<.07 else 'R'
    base = (.34, .17, .67, .32, .20, .40)[student]
    pace = (.026, .011, .015, .012, .037, .013)[student]
    green = min(.87, base + max(0, weeks_exposed) * pace + ((sid * 13 + gid * 7) % 9) * .008)
    yellow = .26 if student != 1 else .21
    rng = random.Random(seed ^ (no * 48271 + sid * 2654435761 + gid * 104729 + pos * 9973))
    roll = rng.random()
    if pos >= 7 and rng.random() < (.10 if student in (1, 5) else .035):
        return 'N'
    return 'G' if roll < green else 'Y' if roll < green + yellow else 'R'


def _combine(colors):
    """Per-check diagnostic color; NOT the rolling mastery grade."""
    return assessment_color(colors)


def advance(con, *, missed_students=(), cancel=False,
            random_absences=False, random_cancellations=False):
    """Advance one *scheduled* assessment, with optional absences/cancellation.

    Missed occasions have no items or evidence. No grade change, no automatic
    red/zero, and no reduction of the number of evidence occasions. A later
    ordinary check offers a new occasion; there is no retroactive backfill.
    """
    if not isinstance(missed_students, (list,tuple)) or any(type(x) is not int or not 1<=x<=30 for x in missed_students):
        raise ValueError('Missed student IDs must be a list of fictional roster IDs 1 through 30')
    if len(missed_students)>30 or len(set(missed_students))!=len(missed_students):
        raise ValueError('Duplicate or excess missed student IDs')
    if any(type(x) is not bool for x in (cancel,random_absences,random_cancellations)):
        raise ValueError('Missed simulation switches must be true or false')
    if cancel and missed_students:
        raise ValueError('Cancel an event or mark particular students absent, not both')
    con.execute("BEGIN IMMEDIATE")
    try:
        model=con.execute("SELECT v FROM meta WHERE k='grading_model'").fetchone()[0]
        if model != ROLLING_VERSION:
            raise ValueError("Saved run uses earlier grading rules. Choose New semester to archive it before testing rolling 25/20/15 question grades.")
        completed = con.execute("SELECT count(*) FROM checks").fetchone()[0]
        if completed >= MAX_CHECKS:
            raise ValueError("Semester complete: 81 of 81 assessment occasions simulated")
        no = completed + 1
        event=schedule()[completed]
        week=event['week']
        focus=event['focus']
        kind=event['kind']
        # Exams are teacher-review markers only, not grade multipliers.
        qualifying=kind if kind in ('midterm','final') else None
        seed = int(con.execute("SELECT v FROM meta WHERE k='seed'").fetchone()[0])
        # Cancellation and absence are attendance events, not grading evidence.
        if random_cancellations:
            cancel = cancel or random.Random(seed ^ (no * 295075153 + 883)).random() < .045
        absent=set(missed_students)
        if random_absences and not cancel:
            absent.update(sid for sid in range(1,31) if
                          random.Random(seed ^ (no * 2654435761 + sid * 104729 + 591)).random() < .06)
        # Determine slots before inserting new evidence, so ranking sees prior checks only.
        plans = {} if cancel else {sid: question_goals(con, sid, no) for sid in range(1,31)}
        # checks.kind retains legacy allowed values to avoid destructive schema
        # migration; checkpoint_events stores the distinct assessment type.
        con.execute("INSERT INTO checks VALUES (?,?,?,?,?)",(no,week,event['day'],focus,'quick_check'))
        if kind=='checkpoint':
            con.execute('INSERT INTO checkpoint_events(no) VALUES (?)',(no,))
        if cancel:
            con.execute('INSERT INTO cancelled_events(no) VALUES (?)',(no,))
        else:
            for sid in sorted(absent):
                con.execute('INSERT INTO missed_students(no,sid) VALUES (?,?)',(no,sid))
        if qualifying:
            con.execute('INSERT INTO summatives(no,kind) VALUES (?,?)',(no,qualifying))
        observed = 0
        for sid in range(1, 31):
            plan = plans.get(sid,[]) if not cancel and sid not in absent else []
            results = []
            for pos,gid in enumerate(plan,1):
                result = _question_result(seed,no,sid,gid,pos,week=week)
                con.execute("INSERT INTO items VALUES (?,?,?,?,?)",(no,sid,pos,gid,result))
                results.append(result)
            previous = {x['gid']:(x['grade'],x['assessments']) for x in
                        con.execute("SELECT gid,grade,assessments FROM snapshots WHERE no=? AND sid=?",(no-1,sid))}
            touched = set(plan)
            for gid in range(len(GOALS)):
                prior, nprior = previous.get(gid,(None,0))
                if GOALS[gid][2] > week:
                    continue  # Not yet taught, no grade snapshot.
                grade, count = prior or 'Too Soon',nprior
                if gid in touched:
                    gathered = [results[p] for p,g in enumerate(plan) if g==gid]
                    evidence = _combine(gathered)
                    if evidence:
                        con.execute("INSERT INTO evidence (no,sid,gid,color,suggested,prior,reason) VALUES (?,?,?,?,?,?,?)",
                                    (no,sid,gid,evidence,'PENDING',prior,'PENDING'))
                        roll=rolling_evidence(con,sid,gid,GOALS[gid][2],no)
                        grade=roll['grade'] or 'Too Soon'
                        count=nprior+1
                        reason=(f"Rolling {roll['in_window']}/{roll['window']} reached LG questions "
                                f"across {roll['assessments']} assessments; "
                                f"G={roll['green']} Y={roll['yellow']} R={roll['red']}; "
                                f"{roll['replaced']} older questions replaced. "
                                + (f"Current score {grade}; window weeks "
                                   f"{roll['first_week']}-{roll['last_week']}." if roll['ready']
                                   else f"Grade begins at {roll['window']} completed questions "
                                        f"from at least 3 separate assessments."))
                        con.execute("UPDATE evidence SET suggested=?,reason=? WHERE no=? AND sid=? AND gid=?",
                                    (grade,reason[:800],no,sid,gid))
                        observed+=1
                con.execute("INSERT INTO snapshots VALUES (?,?,?,?,?)", (no,sid,gid,grade,count))
        con.commit()
        return {"check":no,"week":week,"day":event['day'],
                "kind":kind,"questions_per_student":len(plans.get(1,[])) if not cancel and 1 not in absent else 0,
                "independent_goal_events":observed,"cancelled":bool(cancel),
                "missed_students":30 if cancel else len(absent)}
    except Exception:
        con.rollback()
        raise


def _archive_before_reset(con):
    """Keep the completed fictional semester before starting a new one.

    A consistent SQLite backup (rather than copying the live DB file) avoids
    WAL/checkpoint surprises. Never overwrite an existing archive.
    """
    completed=con.execute('SELECT count(*) FROM checks').fetchone()[0]
    if completed==0:
        return None
    path=con.execute('PRAGMA database_list').fetchone()['file']
    if not path:
        raise ValueError('Semester database file is missing')
    dest=Path(path).parent / 'semester_archives'
    dest.mkdir(parents=True,exist_ok=True)
    stamp=datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S_%f')
    output=dest/('semester_%s_qc%02d.sqlite3'%(stamp,completed))
    with closing(sqlite3.connect(output)) as backup:
        con.backup(backup)
    return output


def reset(con):
    """Start a fresh synthetic run, archiving any existing run first."""
    if con.execute("SELECT v FROM meta WHERE k='marker'").fetchone()[0] != MARKER:
        raise ValueError("Refusing to reset unknown database")
    archived=_archive_before_reset(con)
    con.execute("BEGIN IMMEDIATE")
    try:
        if con.execute("SELECT v FROM meta WHERE k='marker'").fetchone()[0] != MARKER:
            raise ValueError("Refusing to reset unknown database")
        for table in ('adjustments','snapshots','evidence','items','missed_students','cancelled_events','checkpoint_events','summatives','checks'):
            con.execute("DELETE FROM " + table)
        con.execute("UPDATE meta SET v=? WHERE k='seed'",(str(secrets.randbits(32)),))
        con.execute("INSERT INTO meta(k,v) VALUES ('grading_model',?) "
                    "ON CONFLICT(k) DO UPDATE SET v=excluded.v",(ROLLING_VERSION,))
        for sid in range(1,31):
            con.execute('UPDATE students SET profile=? WHERE sid=?',(student_profile(sid),sid))
        con.commit()
    except Exception:
        con.rollback()
        raise


def override(con,sid,gid,grade):
    """Rolling scores are deterministic; overrides would break the evidence audit."""
    raise ValueError('Rolling grades are computed from question evidence; grade overrides are disabled in this trial')


def state(con, goal=0, student=1, all_columns=False):
    if type(goal) is not int or not 0<=goal<len(GOALS) or type(student) is not int or not 1<=student<=30:
        raise ValueError("Invalid synthetic goal/student selection")
    no = con.execute("SELECT count(*) FROM checks").fetchone()[0]
    model=con.execute("SELECT v FROM meta WHERE k='grading_model'").fetchone()[0]
    modern=model==ROLLING_VERSION
    maximum=MAX_CHECKS if modern or no>72 else 72
    if modern and no < MAX_CHECKS:
        next_event=schedule()[no]
    else:
        older_week=min(18,no//4+1)
        next_event={'week':older_week,'day':DAYS[no%4],
                    'focus':WEEKLY_FOCUS[older_week-1],
                    'kind':'quick_check','qc':no+1}
    checks = [dict(x) for x in con.execute("""SELECT c.no,c.week,c.day,c.focus,
            CASE WHEN p.no IS NOT NULL THEN 'checkpoint'
                 ELSE COALESCE(s.kind,c.kind) END AS kind,
            CASE WHEN x.no IS NOT NULL THEN 1 ELSE 0 END AS cancelled
            FROM checks c LEFT JOIN summatives s ON s.no=c.no
            LEFT JOIN checkpoint_events p ON p.no=c.no
            LEFT JOIN cancelled_events x ON x.no=c.no
            ORDER BY c.no DESC""" + ("" if all_columns else " LIMIT 6"))]
    ids = [c['no'] for c in checks]
    misses={(r['no'],r['sid']) for r in con.execute(
        'SELECT no,sid FROM missed_students WHERE no>=?',(min(ids) if ids else no+1,))}
    total_missed=con.execute('SELECT count(*) FROM missed_students').fetchone()[0]
    total_cancelled=con.execute('SELECT count(*) FROM cancelled_events').fetchone()[0]
    snapshots = {(r['no'],r['sid']):r for r in
                 con.execute("SELECT no,sid,grade,assessments FROM snapshots WHERE gid=? AND no>=?",(goal,min(ids) if ids else 1))}
    items = {}
    for row in con.execute("SELECT no,sid,pos,gid,result FROM items WHERE no>=? ORDER BY no,sid,pos",(min(ids) if ids else no+1,)):
        items.setdefault((row['no'],row['sid']),[]).append([row['gid'],row['result']])
    evidences={(r['no'],r['sid']):r for r in con.execute("SELECT no,sid,color,reason FROM evidence WHERE gid=? AND no>=?",(goal,min(ids) if ids else no+1))}
    current_counts={(r['no'],r['sid']):dict(r) for r in con.execute("""SELECT no,sid,
            SUM(CASE WHEN result='G' THEN 1 ELSE 0 END) AS correct,
            SUM(CASE WHEN result='Y' THEN 1 ELSE 0 END) AS partial,
            SUM(CASE WHEN result!='N' THEN 1 ELSE 0 END) AS attempted
            FROM items WHERE gid=? AND no>=? GROUP BY no,sid""",(goal,min(ids) if ids else no+1))}
    for counts in current_counts.values():
        if counts['attempted']:
            counts['percentage'] = round(100 * (counts['correct'] + .60 * counts['partial']) / counts['attempted'], 1)
    latest_snapshots={r['sid']:r for r in con.execute("SELECT sid,grade,assessments FROM snapshots WHERE no=? AND gid=?",(no,goal))} if no else {}
    rolling_by_student={sid:rolling_evidence(con,sid,goal,GOALS[goal][2],no)
                        for sid in range(1,31)} if modern else {}
    rows=[]
    for sid, name in enumerate(NAMES,1):
        current=latest_snapshots.get(sid)
        data=[]
        for check in checks:
            n=check['no']
            snap=snapshots.get((n,sid))
            ev=evidences.get((n,sid))
            data.append({"no":n,"q":items.get((n,sid),[]),"color":ev['color'] if ev else None,
                         "missed":(n,sid) in misses,"cancelled":bool(check['cancelled']),
                         "accuracy":current_counts.get((n,sid)) if ev else None,
                         "grade_reason":ev['reason'] if ev else None,
                         "grade":snap['grade'] if snap else None,
                         "count":snap['assessments'] if snap else 0})
        rows.append({"id":sid,"name":name,"grade":current['grade'] if current else None,
                     "count":current['assessments'] if current else 0,"checks":data,
                     "rolling":rolling_by_student.get(sid),
                     "reported_grade":(current['grade'] if modern and no==MAX_CHECKS and current
                                       and current['grade'] not in ('Too Soon',None) else None)})
    selected = [dict(x) for x in con.execute("SELECT pos,gid,result FROM items WHERE no=? AND sid=? ORDER BY pos",(no,student))] if no else []
    adjustments=con.execute("SELECT count(*) FROM adjustments").fetchone()[0]
    return {"synthetic_only":True,"grading_model":model,
            "trial_is_current":modern,"completed":no,"maximum":maximum,"next_week":next_event['week'],
            "next_day":next_event['day'],"next_kind":next_event['kind'],
            "next_focus":next_event['focus'],"goals":[{"id":i,"code":c,"title":title,"intro_week":w} for i,(c,title,w) in enumerate(GOALS)],
            "students":rows,"checks":checks,"selected_student":student,"selected_questions":selected,
            "selected_goal":goal,"adjustments":adjustments,
            "missed_student_occasions":total_missed,"cancelled_class_occasions":total_cancelled,
            "held_class_occasions":no-total_cancelled,
            "grading_note":"Synthetic rolling question grades: G=100%, Y=60%, R=0%, N excluded; 25/20/15 per introduction week and minimum three separate assessments",
            "selected_window":window_for_intro_week(GOALS[goal][2]),
            "progress_grades":[],"reporting_ready":modern and no==MAX_CHECKS,
            "last_kind":checks[0]['kind'] if checks else None}
