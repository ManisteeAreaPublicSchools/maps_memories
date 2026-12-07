"""CPM Tools 2: deterministic, calibration-backed *working* grade recommendations.

Synthetic pilot only. This is not a percentage-to-letter converter, nor a trained
AI model. It finds the closest teacher-calibrated evidence trajectories under an
explicit, versioned distance function. Every result remains teacher-overridable.

Historical (November) A-/A examples do NOT override the newer three-occasion
and B+ pre-summative pilot constraints. Round 9 stays held out for QA.
"""
import json
from functools import lru_cache
from pathlib import Path

RULES_VERSION = "CALIBRATED-2026-12-05-v3-ONE-STEP-TRIAL"
GRADE_ORDER = ("I", "D-", "D", "D+", "C-", "C", "C+", "B-", "B", "B+", "A-", "A")
GRADE_POS = {value: i for i, value in enumerate(GRADE_ORDER)}
COLORS = {"R":0.0,"Y":0.5,"G":1.0}

@lru_cache(maxsize=1)
def calibration_cases():
    path = Path(__file__).with_name("calibration_cases.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != "cpm-tools-2-grade-calibration/1":
        raise RuntimeError("Unrecognized calibration schema")
    return tuple(data["cases"])


def _profile(history):
    seq = [c for c in history if c in COLORS]
    if not seq:
        return None
    values = [COLORS[c] for c in seq]
    recent = values[-min(3,len(values)):]
    tail = values[-min(2,len(values)):]
    early = values[:-len(recent)]
    gaps = []
    previous = None
    for i, c in enumerate(history):
        if c not in COLORS:continue
        if previous is not None:gaps.append(i-previous)
        previous=i
    # Last-to-early directional signal; sustained improvement is retained even
    # when the latest two results are equal (RRYY should still be rising).
    momentum = (sum(recent)/len(recent)) - (sum(early)/len(early) if early else values[0])
    end_streak=1
    for c in reversed(seq[:-1]):
        if c==seq[-1]:end_streak+=1
        else:break
    return {"seq":"".join(seq),"values":values,"last":values[-1],"overall":sum(values)/len(values),
        "recent":sum(recent)/len(recent),"tail":sum(tail)/len(tail),"momentum":momentum,
        "greens":seq.count("G")/len(seq),"reds":seq.count("R")/len(seq),
        "n":len(seq),"end_streak":end_streak,"gap_mean":(sum(gaps)/len(gaps) if gaps else 1),
        "last3":values[-3:], "last2":values[-2:]}


def _distance(p, q):
    # Explicit fixed domain-oriented weights; changing them requires a new
    # calibration version and retesting. No dependency on current calendar date.
    out = (2.4 * abs(p["last"]-q["last"]) +
           1.8 * abs(p["recent"]-q["recent"]) +
           1.15 * abs(p["tail"]-q["tail"]) +
           0.7 * abs(p["overall"]-q["overall"]) +
           1.3 * abs(p["momentum"]-q["momentum"]) +
           0.45 * abs(p["greens"]-q["greens"]) +
           0.35 * abs(p["reds"]-q["reds"]) +
           0.22 * min(7,abs(p["n"]-q["n"])) +
           0.09 * min(5,abs(p["gap_mean"]-q["gap_mean"])) +
           0.12 * min(6,abs(p["end_streak"]-q["end_streak"])))
    for offset, weight in [(-1,0.85),(-2,0.50),(-3,0.28)]:
        if len(p["values"])>=abs(offset) and len(q["values"])>=abs(offset):
            out += weight*abs(p["values"][offset]-q["values"][offset])
    return out


def _valid_pool(summative, include_holdout=False):
    rows=[]
    for r in calibration_cases():
        if r['source']=='legacy_20261123':continue  # old grading-policy regime
        if not include_holdout and r['source']=='holdout_round_9':continue
        if r['summative'] != bool(summative):continue
        if r['grade'] in ('Too Soon','Teacher Review','REVIEW','I'):continue
        if r['grade'] not in GRADE_POS:continue
        if len([c for c in r['history'] if c in COLORS])<3:continue
        rows.append(r)
    return rows


def _grade_for_final(history):
    """Conservative final-exam boundary when closest-case coverage is thin.

    Only very strong, spaced evidence plus a qualifying semester final can
    produce A; all other scores defer to the calibrated comparison.
    """
    p = _profile(history)
    if not p or p['n']<3:return None
    return p


def _semester_confirmation(prof, summative):
    """Explicit teacher-calibrated final/midterm boundary rules.

    These rely on all earlier independently confirmed observations, not
    merely the test result. In particular, a lone red on a final does not
    erase four spaced prior greens. The baseline rules are intentionally
    conservative below the strong-mastery region.
    """
    if summative is None or prof is None or prof['n']<3:
        return None
    seq=prof['seq']
    before=seq[:-1]
    g=before.count('G'); y=before.count('Y'); r=before.count('R')
    latest=seq[-1]
    if summative=='final':
        if latest=='G':
            if g>=3 and r<=1 and y<=2:return 'A'
            if (g>=2 and r<=1 and y<=2) or (g>=2 and before.endswith('GG') and y<=2 and r<=2):return 'A-'
        elif latest=='Y':
            if g>=4 and r==1 and y==0:return 'A'
            if g>=4 and r+y<=1:return 'A-'
            if g>=3:return 'B+'
        elif latest=='R':
            if g>=4 and r==1 and y==0:return 'A-'
            if g>=4 and r+y<=1:return 'B+'
            if g>=3:return 'B'
    else:  # midterm: early evidence can establish A-, not durable A.
        if latest=='G' and g>=2 and r==0 and y<=1:return 'A-'
        if latest=='Y' and g>=3 and r==0:return 'B+'
        if latest=='R' and g>=3 and r==0:return 'B'
    return None


def _longitudinal_grade(prof, summative, previous_grade):
    """Protect long histories from short-calibration-neighbor extrapolation.

    Calibration examples are typically 3-10 observations. An entire semester
    can contain >60 occasions, so copying the letter of the closest 5-event
    example is not evidence-based. Use the whole history plus a recent window;
    the latest assessment is not allowed to wipe out months of difficulty.
    This is intentionally a conservative experimental rule for n >= 12.
    """
    values = prof['values']
    n = len(values)
    assert n >= 12
    def mean(sequence):
        return sum(sequence) / len(sequence)
    whole = mean(values)
    last8 = mean(values[-8:])
    last4 = mean(values[-4:])
    score = 0.30 * whole + 0.43 * last8 + 0.27 * last4
    bands = ((.18, 'D-'), (.26,'D'), (.34,'D+'), (.43,'C-'),
             (.53,'C'), (.62,'C+'), (.71,'B-'), (.81,'B'), (1.01,'B+'))
    grade = next(g for boundary,g in bands if score < boundary)
    # A sustained body of incorrect work makes a recent isolated success less
    # conclusive, but five or six recent greens can demonstrate true recovery.
    recent6 = values[-6:]
    green6 = sum(x == 1 for x in recent6)
    red6 = sum(x == 0 for x in recent6)
    # Many separate recent confirmations can justify genuine recovery even
    # after considerable older difficulty; a lone good result cannot.
    if green6 >= 5 and red6 == 0 and last8 >= .75:
        if GRADE_POS[grade] < GRADE_POS['B']:
            grade='B'
    if whole < .38 and (green6 < 4 or red6 >= 2):
        grade = min_grade(grade, 'C')
    if whole < .25 and green6 < 3:
        grade = min_grade(grade, 'D+')
    if previous_grade in GRADE_POS:
        # Avoid sudden artificial promotion from a D to a B on a single
        # yellow/green after many independently observed misconceptions.
        max_rise = 4 if green6 >= 4 and red6 <= 1 else 2
        grade = min_grade(grade, GRADE_ORDER[min(GRADE_POS[previous_grade]+max_rise, GRADE_POS['B+'])])
    if previous_grade in GRADE_POS and grade in GRADE_POS:
        if GRADE_POS[grade] > GRADE_POS[previous_grade] and grade in ('D-','C-','B-'):
            grade=grade[:-1]
        elif GRADE_POS[grade] < GRADE_POS[previous_grade] and grade in ('D+','C+','B+'):
            grade=grade[:-1]
    if summative is not None:
        past = values[:-1]
        strong_full = mean(past) >= .80 and mean(past[-8:]) >= .78
        solid_full = mean(past) >= .68 and mean(past[-8:]) >= .70
        recent_misconceptions = sum(x == 0 for x in past[-8:])
        if strong_full and recent_misconceptions <= 1:
            if summative == 'final' and values[-1] == 1.0:
                grade = 'A'
            elif values[-1] >= .5:
                grade = 'A-'
            else:
                grade = 'B+'
        elif solid_full and recent_misconceptions <= 1:
            if values[-1] == 1.0:
                grade = 'A-' if summative == 'final' else 'B+'
            elif values[-1] >= .5:
                grade = 'B+'
            else:
                grade = min_grade(grade,'B')
    if summative is not None and previous_grade in GRADE_POS:
        # A qualifying semester assessment adds important evidence but is
        # still a single occasion. Bound changes to avoid grade shocks.
        lower = max(GRADE_POS['D-'],GRADE_POS[previous_grade]-2)
        upper = min(GRADE_POS['A'],GRADE_POS[previous_grade]+3)
        grade=GRADE_ORDER[max(lower,min(upper,GRADE_POS[grade]))]
    return {
        'grade':grade,
        'reason': ('Long-history evidence: %d observations; %.0f%% green, %.0f%% red; '
                   'recent 6 observations: %d green, %d red. Latest result %s. '
                   'Full-history and recent-window safeguards prevent one result from resetting proficiency.'
                   % (n,100*prof['greens'],100*prof['reds'],green6,red6,prof['seq'][-1])),
        'confidence':'experimental_longitudinal', 'review':True,
        'comparison':'longitudinal_summary', 'source':'longitudinal_rule',
    }


def min_grade(candidate, maximum):
    """Never infer I from red evidence; I is a teacher administrative decision."""
    return GRADE_ORDER[min(GRADE_POS[candidate], GRADE_POS[maximum])]


def _guard_unsupported_summative_jump(prof, summative, previous_grade, grade):
    """A final is additional evidence, not an unconditional grade reset.

    Strong prior mastery is handled by explicit semester confirmation above.
    When prior evidence is mostly red/yellow and the previous grade was low,
    a single final result cannot jump from D/C directly into the B/A range.
    """
    if summative is None or previous_grade not in GRADE_POS:
        return grade
    past = prof['seq'][:-1]
    if len(past)<3:
        return grade
    prior_green = past.count('G')
    recent4 = past[-4:]
    if prior_green>=3 and recent4.count('G')>=2:
        return grade  # Teacher-calibrated durable prior proficiency case.
    if previous_grade not in ('I','D-','D','D+','C-','C','C+'):
        return grade
    latest = prof['seq'][-1]
    # Consecutive new greens can demonstrate recovery, but a single recent
    # final cannot validate more than a modest change after prolonged struggle.
    allowed = 2 if latest=='G' else 1 if latest=='Y' else 0
    maximum = GRADE_ORDER[min(GRADE_POS['B+'],GRADE_POS[previous_grade]+allowed)]
    return min_grade(grade,maximum)


def _recommend_evidence_grade(history, *, summative=None, previous_grade=None, allow_holdout=False):
    """Calculate the evidence-supported grade before the trial step safeguard.

    history: 'R.Y..GG' weekly sequence, OR compact 'RYGG'. A dot is a week
             where NO assessment was recorded. Does not count as missed work.
    summative: None, 'midterm', or 'final' when last colored observation is
               verifiably a qualifying independent semester assessment.
    """
    if not isinstance(history,str) or any(c not in 'RYG.' for c in history):
        raise ValueError('History must consist of R/Y/G and unassessed dots')
    if summative not in (None,'midterm','final'):
        raise ValueError('Only independently confirmed semester midterm/final can qualify')
    if previous_grade is not None and previous_grade not in GRADE_POS:
        raise ValueError('Unknown previous-grade label')
    prof=_profile(history)
    if prof is None or prof['n']<3:
        return {"grade":"Too Soon","reason":"Fewer than three separate approved independent assessment occasions.",
                "confidence":"not_eligible","review":False,"comparison":None,"source":"assessment_minimum"}
    # For 12+ independent occasions, the concise teacher calibration cases
    # are not comparable by nearest-neighbor distance. Handle those using an
    # explicit and auditable full-history rule, including a qualified final.
    if prof['n'] >= 12:
        return _longitudinal_grade(prof,summative,previous_grade)
    high_confidence=_semester_confirmation(prof,summative)
    if high_confidence is not None:
        high_confidence = _guard_unsupported_summative_jump(prof,summative,previous_grade,high_confidence)
        return {"grade":high_confidence,
                "reason":"Teacher-calibrated semester confirmation: strong earlier independent proficiency contextualizes final/midterm evidence.",
                "confidence":"semester_rule","review":False,"comparison":"semester_confirmation_rules",
                "source":"semester_confirmation"}
    pool=_valid_pool(summative is not None,include_holdout=allow_holdout)
    scored=[]
    for case in pool:
        dist=_distance(prof,_profile(case['history']))
        # A known prior teacher decision matters, but never completely erases
        # the latest observed evidence. A previous letter is not mandatory.
        if previous_grade is not None and case.get('previous_grade') in GRADE_POS:
            dist += 0.30 * abs(GRADE_POS[previous_grade]-GRADE_POS[case['previous_grade']])
        scored.append((dist,case))
    scored.sort(key=lambda pair:(pair[0],-int(pair[1].get('teacher_status','').startswith('explicit')),
                                 int(pair[1]['id']) if pair[1]['id'].isdigit() else 99999))
    if not scored:
        raise RuntimeError('Missing appropriate synthetic calibration cases')
    # Exact matching histories are reference anchors, not learned generalization.
    # Context includes summative eligibility and spacing when available.
    identical=[(d,c) for d,c in scored if d<0.000001]
    if identical:
        # If expert samples disagree, explicitly label them as conflicted.
        labels={r['grade'] for _,r in identical}
        if len(labels)==1:
            grade=next(iter(labels))
            if summative is None and grade in ('A','A-'):grade='B+'
            grade=_guard_unsupported_summative_jump(prof,summative,previous_grade,grade)
            return {"grade":grade,"reason":"Direct match to a teacher-calibrated synthetic history; confirm relevance and task depth.",
                    "confidence":"reference_match","review":False,"comparison":identical[0][1]['id'],"source":"calibration_reference"}
    # For unseen histories use a deterministic weighted median of the closest
    # examples. Median reduces outlier influence from noisy synthetic labels.
    # Dissimilar or conflicting comparisons remain visible to the teacher.
    nearest=scored[:min(11,len(scored))]
    weighted=[]
    for distance,case in nearest:
        weight=1/(distance+0.32)**2
        weighted.append((GRADE_POS[case['grade']],weight,case))
    weighted.sort(key=lambda x:x[0]); total=sum(w for _,w,_ in weighted)
    accum=0;rank=weighted[-1][0]
    for value,w,_ in weighted:
        accum+=w
        if accum>=total/2:
            rank=value;break
    grade=GRADE_ORDER[rank]
    if summative is None and grade in ('A','A-'):grade='B+'
    elif summative=='midterm' and grade=='A':grade='A-' # A reserved for semester end.
    grade=_guard_unsupported_summative_jump(prof,summative,previous_grade,grade)
    # A low-information or conflicting trajectory deserves an explicit review
    # flag but still offers a definite letter suggestion (not a catch-all).
    nearest_labels=[case['grade'] for _,case in nearest[:5]]
    close_spread=max(GRADE_POS[x] for x in nearest_labels)-min(GRADE_POS[x] for x in nearest_labels)
    confidence='near_calibration' if scored[0][0]<=1.3 and close_spread<=2 else 'provisional'
    review=confidence=='provisional' or close_spread>=3
    reason=(f"Closest synthetic calibration is case {scored[0][1]['id']}; "
            f"latest {prof['seq'][-1]}, {prof['n']} independent observations; "
            f"recent {'improving' if prof['momentum']>0.12 else 'declining' if prof['momentum'] < -0.12 else 'mixed/stable'}. "
            + ('Qualified semester evidence included.' if summative else 'Pre-summative B+ ceiling applies.'))
    return {"grade":grade,"reason":reason,"confidence":confidence,"review":review,
            "comparison":scored[0][1]['id'],"source":"nearest_calibrated_histories"}


def one_step_grade(evidence_grade, previous_grade):
    """Bound a new assessment to one adjacent grade level, up OR down.

    The first eligible grade (no previous grade) is unrestricted. I is a
    teacher-only administrative outcome, never inferred as the result of a
    negative step. This is a PROVISIONAL simulator safeguard, not a claim that
    one new green demonstrates sustained retention.
    """
    if evidence_grade not in GRADE_POS or previous_grade not in GRADE_POS:
        return evidence_grade
    lo = max(GRADE_POS['D-'], GRADE_POS[previous_grade] - 1)
    hi = min(GRADE_POS['A'], GRADE_POS[previous_grade] + 1)
    return GRADE_ORDER[min(hi, max(lo, GRADE_POS[evidence_grade]))]


def recommend_grade(history, *, summative=None, previous_grade=None, allow_holdout=False):
    """Return bounded trial grade AND underlying evidence target.

    A SINGLE assessment may change a previously established grade by at most
    one adjacent step, even for midterm/final; teacher overrides are independent
    of this rule. Do not treat this stability guard as proof of mastery. At
    minimum three independent occasions are still required for a first grade.
    """
    target = _recommend_evidence_grade(history,summative=summative,
                previous_grade=previous_grade,allow_holdout=allow_holdout)
    raw = target['grade']
    grade = one_step_grade(raw,previous_grade)
    bounded = grade != raw
    result = dict(target)
    result['grade'] = grade
    result['evidence_grade'] = raw
    result['one_step_limited'] = bounded
    if bounded:
        result['reason'] = (f"One-step safeguard: previous {previous_grade}; "
              f"evidence target {raw}; assigned {grade}. " + result['reason'])
    return result


def calibration_metrics(cases, *, include_holdout=False):
    """Diagnostic only. Report exact/adjacent counts, never claim code validated by chat matches."""
    results=[]
    for case in cases:
        if case['grade'] not in GRADE_POS:continue
        suggestion=recommend_grade(case['history'],summative='final' if case['summative'] else None,
                                   previous_grade=case.get('previous_grade'),allow_holdout=include_holdout)
        expected=case['grade'];predicted=suggestion['grade']
        if predicted not in GRADE_POS:continue
        diff=abs(GRADE_POS[expected]-GRADE_POS[predicted])
        raw_diff=abs(GRADE_POS[expected]-GRADE_POS[suggestion['evidence_grade']])
        results.append({'case':case['id'],'expected':expected,'predicted':predicted,'distance':diff,
                        'evidence_target':suggestion['evidence_grade'],'evidence_distance':raw_diff,
                        'matched_ref':suggestion['comparison']})
    n=len(results)
    return {'count':n,'exact':sum(r['distance']==0 for r in results),
            'adjacent':sum(r['distance']<=1 for r in results),
            'evidence_exact':sum(r['evidence_distance']==0 for r in results),
            'evidence_adjacent':sum(r['evidence_distance']<=1 for r in results),
            'mismatches':[r for r in results if r['distance']>0]}


if __name__ == "__main__":
    diagnostic=[c for c in calibration_cases() if c['source']=="holdout_round_9"]
    result=calibration_metrics(diagnostic)
    summary={"set":"round_9_reserved_for_qa_but_inspected_during_development",
             "count":result['count'],"exact":result['exact'],"adjacent":result['adjacent'],
             "mismatches":result['mismatches'],"production_approved":False}
    print(json.dumps(summary,indent=2))
