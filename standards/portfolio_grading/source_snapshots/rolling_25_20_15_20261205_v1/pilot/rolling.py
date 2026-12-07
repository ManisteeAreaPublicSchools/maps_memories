"""Pure question-based grading for the isolated 30-student semester simulator.

Each learning goal has a fixed rolling window of 25, 20, or 15 most-recent
REACHED questions, ordered by scheduled assessment and question position.
An initial grade requires a full window and at least three distinct assessments.
This module does not change the separate six-student pilot or any real grades.
"""
from __future__ import annotations

VERSION = 'QUESTION-ROLLING-25-20-15-20261205-v1'
QUESTION_POINTS = {'G': 100, 'Y': 60, 'R': 0}
MIN_ASSESSMENTS = 3


def assessment_color(questions):
    """One R/Y/G diagnostic for a single assessment (not the grade)."""
    reached=[x for x in questions if x != 'N']
    if any(x not in QUESTION_POINTS for x in reached):
        raise ValueError('Invalid question result')
    if not reached:
        return None
    score=sum(QUESTION_POINTS[x] for x in reached)/len(reached)
    return 'R' if score < 50 else 'G' if score >= 80 else 'Y'


def window_for_intro_week(week: int) -> int:
    """The current Algebra 1 synthetic curriculum's early / middle / late goals."""
    if type(week) is not int or not 1 <= week <= 18:
        raise ValueError('Invalid introduction week')
    return 25 if week <= 6 else 20 if week <= 11 else 15


def from_questions(questions, window: int, minimum_assessments=MIN_ASSESSMENTS):
    """Derive exact question-level percentage and evidence status.

    `questions` is chronological [(assessment_number, result, week), ...].
    Includes N if known; N is ignored. Returns a grade only with a full window
    and 3 separate reached assessments. Earlier work stays in lifetime counts
    for auditing, not in the grade calculation.
    """
    if type(window) is not int or window < 1:
        raise ValueError('Invalid rolling window')
    if type(minimum_assessments) is not int or minimum_assessments < 1:
        raise ValueError('Invalid minimum assessments')
    reached=[]
    last_position=(0, 0)
    for index, (assessment, result, week) in enumerate(questions):
        if type(assessment) is not int or assessment<1 or type(week) is not int or week<1:
            raise ValueError('Invalid assessment or week')
        if result not in ('G','Y','R','N'):
            raise ValueError('Invalid question result')
        position=(assessment,index)
        if position < last_position:
            raise ValueError('Question history must be chronological')
        last_position=position
        if result!='N':reached.append((assessment,result,week))
    recent=reached[-window:]
    count=len(reached)
    assessments=len({x[0] for x in reached})
    total_points=sum(QUESTION_POINTS[x[1]] for x in recent)
    ready=count>=window and assessments>=minimum_assessments
    score=(total_points/len(recent) if ready else None)
    return {
        'window':window,'reached':count,'assessments':assessments,
        'in_window':len(recent),'replaced':max(0,count-window),
        'percentage':score,'grade':f'{score:.1f}%' if ready else None,
        'green':sum(x[1]=='G' for x in recent),
        'yellow':sum(x[1]=='Y' for x in recent),
        'red':sum(x[1]=='R' for x in recent),
        'first_week':min((x[2] for x in recent),default=None),
        'last_week':max((x[2] for x in recent),default=None),
        'weeks_span':max(x[2] for x in recent)-min(x[2] for x in recent)+1 if recent else 0,
        'ready':ready,
    }


def from_database(con, sid: int, gid: int, intro_week: int, through: int):
    """Read exactly one simulated student + LG through an assessment number."""
    window=window_for_intro_week(intro_week)
    rows=con.execute('''SELECT i.no,i.result,c.week FROM items i JOIN checks c ON c.no=i.no
        WHERE i.sid=? AND i.gid=? AND i.no<=? AND i.result!='N'
        ORDER BY i.no,i.pos''',(sid,gid,through)).fetchall()
    return from_questions([(r['no'],r['result'],r['week']) for r in rows],window)
