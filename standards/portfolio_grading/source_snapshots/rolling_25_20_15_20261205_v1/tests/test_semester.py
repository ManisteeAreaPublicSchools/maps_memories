"""Safety, pacing, mapped rotation, personalized Mondays, teacher overrides."""
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from pilot import semester
from pilot.rolling import VERSION, from_database, window_for_intro_week


class SemesterTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
        self.root=Path(t.name)/'CPM_Tools_Portfolio_Data_2'
        self.con=semester.connect(self.root);self.addCleanup(self.con.close)
        semester.setup(self.con)

    def advance_to(self, n):
        while self.con.execute('SELECT count(*) FROM checks').fetchone()[0] < n:
            semester.advance(self.con)

    def test_empty_isolated_roster_and_storage(self):
        st=semester.state(self.con)
        self.assertEqual(st['completed'],0)
        self.assertEqual(st['maximum'],81)
        self.assertEqual(len(st['students']),30)
        self.assertTrue(all(s['grade'] is None for s in st['students']))
        self.assertFalse((self.root/'pilot.sqlite').exists())
        with self.assertRaises(ValueError):
            semester.db_path(self.root.parent/'CPM_Tools_Portfolio_Data')

    def test_exact_18_week_calendar(self):
        events=semester.schedule()
        self.assertEqual(len(events),81)
        self.assertEqual(Counter(x['kind'] for x in events),
                         {'quick_check':70,'checkpoint':9,'midterm':1,'final':1})
        self.assertEqual([e['week'] for e in events if e['kind']=='checkpoint'],list(range(2,19,2)))
        self.assertEqual(events[0]['day'],'Tue')
        self.assertEqual((events[4]['week'],events[4]['day'],events[4]['kind']),(2,'Mon','checkpoint'))
        self.assertEqual((events[39]['week'],events[39]['day'],events[39]['kind']),(9,'Fri','midterm'))
        self.assertEqual((events[80]['week'],events[80]['day'],events[80]['kind']),(18,'Fri','final'))
        self.assertEqual([e['qc'] for e in events if e['qc'] is not None],list(range(1,73)))

    def test_three_independent_and_week_one_one_goal(self):
        self.advance_to(4)
        for n in range(1,5):
            self.assertEqual(self.con.execute('SELECT count(*) FROM items WHERE no=?',(n,)).fetchone()[0],240)
            self.assertEqual(self.con.execute('SELECT count(*) FROM evidence WHERE no=?',(n,)).fetchone()[0],30)
            self.assertEqual({r['gid'] for r in self.con.execute('SELECT gid FROM items WHERE no=?',(n,))},{0})
            s=self.con.execute('SELECT grade,assessments FROM snapshots WHERE no=? AND sid=1 AND gid=0',(n,)).fetchone()
            self.assertEqual(s['assessments'],n)
            self.assertEqual(s['grade']=='Too Soon',n<=3)  # At least 25 reached after check 4.

    def test_week_two_checkpoint_then_mapped_checks(self):
        self.advance_to(6)
        st=semester.state(self.con)
        self.assertEqual(st['checks'][1]['kind'],'checkpoint')
        self.assertEqual(self.con.execute('SELECT count(*) FROM checkpoint_events').fetchone()[0],1)
        self.assertEqual(self.con.execute('SELECT count(*) FROM items WHERE no=5 AND sid=1').fetchone()[0],8)
        for sid in (1,2,17,30):
            rows=[r['gid'] for r in self.con.execute('SELECT gid FROM items WHERE no=6 AND sid=? ORDER BY pos',(sid,))]
            self.assertEqual(rows,[1]*4+[0]*4)
        self.assertEqual(self.con.execute('SELECT count(*) FROM evidence WHERE no=5 AND sid=1').fetchone()[0],2)

    def test_regular_rotation_is_identical_across_students_and_revisits_all_goals(self):
        self.advance_to(81)
        goals={g for g in range(len(semester.GOALS))}
        for n in range(1,82):
            if semester.schedule()[n-1]['kind']=='checkpoint':continue
            base=[r['gid'] for r in self.con.execute('SELECT gid FROM items WHERE no=? AND sid=1 ORDER BY pos',(n,))]
            other=[r['gid'] for r in self.con.execute('SELECT gid FROM items WHERE no=? AND sid=30 ORDER BY pos',(n,))]
            self.assertEqual(base,other)
            self.assertEqual(len(base),8)
        for gid in goals:
            intro=semester.GOALS[gid][2]
            assessed_weeks={r['week'] for r in self.con.execute('''SELECT DISTINCT c.week
               FROM items i JOIN checks c ON c.no=i.no WHERE i.gid=? AND i.sid=1 AND c.day!='Mon' ''',(gid,))}
            self.assertIn(intro,assessed_weeks)
            self.assertGreaterEqual(len(assessed_weeks),min(2,19-intro))

    def test_checkpoint_question_depth_and_personalization(self):
        self.advance_to(81)
        expected={2:8,4:10,6:12,8:12,10:12,12:12,14:12,16:12,18:12}
        for row in self.con.execute('SELECT c.no,c.week FROM checkpoint_events p JOIN checks c ON c.no=p.no'):
            n,w=row['no'],row['week']
            self.assertEqual(self.con.execute('SELECT count(*) FROM items WHERE no=?',(n,)).fetchone()[0],30*expected[w])
            for sid in (1,13,30):
                found=[r['gid'] for r in self.con.execute('SELECT gid FROM items WHERE no=? AND sid=?',(n,sid))]
                self.assertLessEqual(len(set(found)),5)
                for gid in set(found):
                    self.assertGreaterEqual(found.count(gid),2)
                    self.assertLessEqual(semester.GOALS[gid][2],w)
        n=next(x['no'] for x in semester.schedule() if x['kind']=='checkpoint' and x['week']==18)
        plans={tuple(r['gid'] for r in self.con.execute('SELECT gid FROM items WHERE no=? AND sid=? ORDER BY pos',(n,sid))) for sid in range(1,31)}
        self.assertGreater(len(plans),1)

    def test_one_occasion_per_goal_even_on_twelve_item_checkpoint(self):
        self.advance_to(30)
        n=next(x['no'] for x in semester.schedule() if x['kind']=='checkpoint' and x['week']==6)
        groups={r['gid']:r['n'] for r in self.con.execute('SELECT gid,count(*) AS n FROM items WHERE no=? AND sid=1 GROUP BY gid',(n,))}
        ev={r['gid'] for r in self.con.execute('SELECT gid FROM evidence WHERE no=? AND sid=1',(n,))}
        self.assertEqual(ev,set(groups))
        self.assertEqual(len(ev),len(groups))
        self.assertTrue(all(c>=2 for c in groups.values()))

    def test_no_goals_before_introduction_and_not_reached_excluded(self):
        self.advance_to(81)
        self.assertEqual(self.con.execute('''SELECT count(*) FROM items i
           JOIN checks c ON c.no=i.no JOIN goals g ON g.gid=i.gid
           WHERE c.week<g.intro_week''').fetchone()[0],0)
        self.assertIsNone(semester._combine(['N']*8))
        self.assertEqual(semester._combine(['N','G']),'G')
        self.assertEqual(semester._combine(['R','R','Y','N']),'R')

    def test_no_summative_special_grade_bonus(self):
        self.advance_to(81)
        events=list(self.con.execute('SELECT no,kind FROM summatives ORDER BY no'))
        self.assertEqual([(r['no'],r['kind']) for r in events],[(40,'midterm'),(81,'final')])
        # Grade label on exam only; model receives summative=None on every call.
        self.assertEqual(semester.state(self.con)['last_kind'],'final')
        self.assertEqual(self.con.execute('SELECT count(*) FROM checks').fetchone()[0],81)
        self.assertEqual(self.con.execute('SELECT count(*) FROM checkpoint_events').fetchone()[0],9)
        with self.assertRaises(ValueError):semester.advance(self.con)

    def test_rolling_grades_follow_latest_reached_questions(self):
        self.advance_to(81)
        st=semester.state(self.con,goal=0)
        self.assertTrue(st['reporting_ready'])
        self.assertEqual(st['selected_window'],25)
        self.assertTrue(all(s['grade'].endswith('%') for s in st['students']))
        for gid, (_,_,intro) in enumerate(semester.GOALS):
            window=window_for_intro_week(intro)
            for sid in range(1,31):
                expected=from_database(self.con,sid,gid,intro,81)
                actual=self.con.execute('SELECT grade,assessments FROM snapshots WHERE no=81 AND sid=? AND gid=?',(sid,gid)).fetchone()
                self.assertEqual(actual['grade'],expected['grade'] or 'Too Soon')
                self.assertEqual(actual['assessments'],expected['assessments'])
                if expected['ready']:
                    self.assertEqual(expected['in_window'],window)
                    self.assertEqual(expected['replaced'],expected['reached']-window)
        self.assertTrue(all(s['reported_grade']==s['grade'] for s in st['students']))

    def test_rolling_window_updates_even_when_a_question_is_old(self):
        self.advance_to(5)
        first=from_database(self.con,1,0,1,5)
        self.assertTrue(first['ready'])
        self.assertEqual(first['in_window'],25)
        self.assertGreater(first['replaced'],0)
        self.assertEqual(first['grade'],self.con.execute('SELECT grade FROM snapshots WHERE no=5 AND sid=1 AND gid=0').fetchone()[0])
        self.assertEqual(sum(first[x] for x in ('green','yellow','red')),25)


    def test_reset_archives_then_new_version_and_does_not_touch_other_db(self):
        self.advance_to(5)
        pilot=self.root/'pilot.sqlite';pilot.write_bytes(b'pilot untouched')
        semester.reset(self.con)
        self.assertEqual(pilot.read_bytes(),b'pilot untouched')
        self.assertEqual(semester.state(self.con)['completed'],0)
        self.assertEqual(self.con.execute('SELECT count(*) FROM checkpoint_events').fetchone()[0],0)
        self.assertEqual(len(list((self.root/'semester_archives').glob('*.sqlite3'))),1)
        self.assertEqual(self.con.execute("SELECT v FROM meta WHERE k='grading_model'").fetchone()[0],VERSION)
        self.assertEqual(semester.advance(self.con)['check'],1)

    def test_absence_has_no_questions_evidence_or_grade_penalty(self):
        a=semester.advance(self.con,missed_students=[1,3])
        self.assertEqual(a['missed_students'],2)
        self.assertFalse(a['cancelled'])
        for sid in (1,3):
            self.assertEqual(self.con.execute('SELECT count(*) FROM items WHERE no=1 AND sid=?',(sid,)).fetchone()[0],0)
            self.assertEqual(self.con.execute('SELECT count(*) FROM evidence WHERE no=1 AND sid=?',(sid,)).fetchone()[0],0)
            self.assertEqual(tuple(self.con.execute('SELECT grade,assessments FROM snapshots WHERE no=1 AND sid=? AND gid=0',(sid,)).fetchone()),('Too Soon',0))
        self.assertEqual(self.con.execute('SELECT count(*) FROM evidence WHERE no=1').fetchone()[0],28)
        st=semester.state(self.con,student=1)
        self.assertEqual(st['missed_student_occasions'],2)
        self.assertTrue(st['students'][0]['checks'][0]['missed'])
        self.assertFalse(st['students'][1]['checks'][0]['missed'])
        semester.advance(self.con)
        self.assertEqual(self.con.execute('SELECT assessments FROM snapshots WHERE no=2 AND sid=1 AND gid=0').fetchone()[0],1)
        self.assertEqual(self.con.execute('SELECT assessments FROM snapshots WHERE no=2 AND sid=2 AND gid=0').fetchone()[0],2)

    def test_cancelled_checkpoint_does_not_grade_and_schedule_moves_on(self):
        self.advance_to(4)
        previous=self.con.execute('SELECT grade,assessments FROM snapshots WHERE no=4 AND sid=1 AND gid=0').fetchone()
        skipped=semester.advance(self.con,cancel=True)
        self.assertTrue(skipped['cancelled'])
        self.assertEqual(skipped['kind'],'checkpoint')
        self.assertEqual(skipped['independent_goal_events'],0)
        self.assertEqual(self.con.execute('SELECT count(*) FROM items WHERE no=5').fetchone()[0],0)
        self.assertEqual(self.con.execute('SELECT count(*) FROM evidence WHERE no=5').fetchone()[0],0)
        self.assertEqual(tuple(self.con.execute('SELECT grade,assessments FROM snapshots WHERE no=5 AND sid=1 AND gid=0').fetchone()),tuple(previous))
        st=semester.state(self.con)
        self.assertEqual(st['cancelled_class_occasions'],1)
        self.assertEqual(st['held_class_occasions'],4)
        self.assertTrue(st['students'][0]['checks'][0]['cancelled'])
        next_event=semester.advance(self.con)
        self.assertEqual((next_event['week'],next_event['day']),(2,'Tue'))
        self.assertEqual(next_event['independent_goal_events'],60)

    def test_checkpoint_absence_has_no_grade_and_next_quick_check_resumes(self):
        self.advance_to(4)
        before=self.con.execute('SELECT grade,assessments FROM snapshots WHERE no=4 AND sid=1 AND gid=0').fetchone()
        result=semester.advance(self.con,missed_students=[1])
        self.assertEqual(result['kind'],'checkpoint')
        self.assertEqual(result['missed_students'],1)
        self.assertEqual(self.con.execute('SELECT count(*) FROM items WHERE no=5 AND sid=1').fetchone()[0],0)
        self.assertEqual(self.con.execute('SELECT count(*) FROM evidence WHERE no=5 AND sid=1').fetchone()[0],0)
        self.assertEqual(tuple(self.con.execute('SELECT grade,assessments FROM snapshots WHERE no=5 AND sid=1 AND gid=0').fetchone()),tuple(before))
        self.assertGreater(self.con.execute('SELECT count(*) FROM items WHERE no=5 AND sid=2').fetchone()[0],0)
        self.assertEqual(semester.advance(self.con)['day'],'Tue')
        self.assertGreater(self.con.execute('SELECT count(*) FROM evidence WHERE no=6 AND sid=1').fetchone()[0],0)

    def test_random_misses_are_reproducible_and_not_negative_evidence(self):
        self.con.execute("UPDATE meta SET v='20261205' WHERE k='seed'")
        self.con.commit()
        for _ in range(12):
            semester.advance(self.con,random_absences=True,random_cancellations=True)
        self.assertGreater(self.con.execute('SELECT count(*) FROM missed_students').fetchone()[0],0)
        self.assertGreater(self.con.execute('SELECT count(*) FROM cancelled_events').fetchone()[0],0)
        self.assertEqual(self.con.execute('SELECT count(*) FROM checks').fetchone()[0],12)
        self.assertEqual(self.con.execute('SELECT count(*) FROM checkpoint_events').fetchone()[0],1)
        for r in self.con.execute('''SELECT m.no,m.sid FROM missed_students m
                 JOIN evidence e ON m.no=e.no AND m.sid=e.sid'''):
            self.fail(f'Absent student acquired evidence: {tuple(r)}')
        self.assertEqual(self.con.execute('''SELECT count(*) FROM evidence e JOIN cancelled_events x ON x.no=e.no''').fetchone()[0],0)
        self.assertEqual(self.con.execute('''SELECT count(*) FROM items i JOIN cancelled_events x ON x.no=i.no''').fetchone()[0],0)
        # Each graded goal changes only following independent, reached evidence.
        for r in self.con.execute('''SELECT s.no,s.sid,s.gid,s.grade,p.grade old
            FROM snapshots s JOIN snapshots p ON p.no=s.no-1 AND p.sid=s.sid AND p.gid=s.gid
            LEFT JOIN evidence e ON e.no=s.no AND e.sid=s.sid AND e.gid=s.gid
            WHERE e.no IS NULL AND s.grade IS NOT p.grade'''):
            self.fail(f'Grade changed without evidence: {tuple(r)}')

    def test_bad_absence_arguments_are_rejected_without_mutation(self):
        for payload in ({'missed_students':[1,1]}, {'missed_students':['1']},
                        {'missed_students':[31]}, {'missed_students':1},
                        {'cancel':True,'missed_students':[1]},
                        {'random_absences':1}):
            with self.assertRaises(ValueError):semester.advance(self.con,**payload)
        self.assertEqual(self.con.execute('SELECT count(*) FROM checks').fetchone()[0],0)

    def test_reset_archives_missed_calendar_and_clears_flags(self):
        semester.advance(self.con,missed_students=[1,3,5])
        semester.advance(self.con,cancel=True)
        self.assertEqual(self.con.execute('SELECT count(*) FROM missed_students').fetchone()[0],3)
        semester.reset(self.con)
        self.assertEqual(self.con.execute('SELECT count(*) FROM missed_students').fetchone()[0],0)
        self.assertEqual(self.con.execute('SELECT count(*) FROM cancelled_events').fetchone()[0],0)
        self.assertEqual(semester.state(self.con)['completed'],0)
        archives=list((self.root/'semester_archives').glob('*.sqlite3'))
        self.assertEqual(len(archives),1)
        import sqlite3
        with sqlite3.connect(archives[0]) as old:
            self.assertEqual(old.execute('SELECT count(*) FROM missed_students').fetchone()[0],3)
            self.assertEqual(old.execute('SELECT count(*) FROM cancelled_events').fetchone()[0],1)

    def test_no_override_for_calculated_scores(self):
        self.advance_to(5)
        before=self.con.execute('SELECT grade FROM snapshots WHERE no=5 AND sid=1 AND gid=0').fetchone()[0]
        with self.assertRaisesRegex(ValueError, 'overrides are disabled'):
            semester.override(self.con,1,0,'93.0%')
        self.assertEqual(self.con.execute('SELECT grade FROM snapshots WHERE no=5 AND sid=1 AND gid=0').fetchone()[0],before)
        self.assertEqual(self.con.execute('SELECT count(*) FROM adjustments').fetchone()[0],0)

    def test_saved_prior_model_is_read_only_and_can_be_archived(self):
        self.advance_to(5)
        self.con.execute("UPDATE meta SET v='NINE-STATE-LG-RYG-50-80-DIRECT-20261205-TRIAL-v2' WHERE k='grading_model'")
        self.con.commit()
        semester.setup(self.con)
        self.assertFalse(semester.state(self.con)['trial_is_current'])
        with self.assertRaises(ValueError): semester.advance(self.con)
        semester.reset(self.con)
        self.assertEqual(semester.state(self.con)['completed'],0)
        self.assertEqual(self.con.execute("SELECT v FROM meta WHERE k='grading_model'").fetchone()[0],VERSION)
        self.assertEqual(len(list((self.root/'semester_archives').glob('*.sqlite3'))),1)


if __name__=='__main__':unittest.main()
