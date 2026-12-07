"""Pure question-level unit tests, including window replacement and eligibility."""
import unittest
from pilot.rolling import from_questions, window_for_intro_week


class RollingTests(unittest.TestCase):
    def test_fixed_windows(self):
        self.assertEqual([window_for_intro_week(w) for w in (1,6,8,11,14,17)],
                         [25,25,20,20,15,15])

    def test_initial_window_and_three_assessments(self):
        questions=[(a,'G',a) for a in (1,2,3) for _ in range(8)]
        prior=from_questions(questions,25)
        self.assertFalse(prior['ready'])
        self.assertEqual(prior['reached'],24)
        score=from_questions(questions+[(4,'Y',4)],25)
        self.assertTrue(score['ready'])
        self.assertEqual(score['grade'],'98.4%')
        self.assertEqual(score['assessments'],4)

    def test_one_assessment_cannot_create_grade(self):
        questions=[(1,'G',1)]*25
        self.assertFalse(from_questions(questions,25)['ready'])
        self.assertEqual(from_questions(questions,25)['assessments'],1)
        self.assertTrue(from_questions(questions[:-2]+[(2,'G',2),(3,'G',3)],25)['ready'])

    def test_green_yellow_red_weights_and_unreached_excluded(self):
        data=[(i,answer,i) for i,answer in enumerate(('R','G','Y','N','G'),1)]
        grade=from_questions(data,4)
        self.assertEqual(grade['grade'],'65.0%')
        self.assertEqual(grade['reached'],4)
        self.assertEqual(grade['in_window'],4)
        self.assertEqual(grade['assessments'],4)

    def test_old_failures_replaced_and_later_declines_counted(self):
        # Initial 20 red questions spread across 3 assessments.
        history=[(i//7+1,'R',i//7+1) for i in range(20)]
        self.assertEqual(from_questions(history,20)['grade'],'0.0%')
        improved=history+[(4+j//5,'G',4+j//5) for j in range(20)]
        self.assertEqual(from_questions(improved,20)['grade'],'100.0%')
        self.assertEqual(from_questions(improved,20)['replaced'],20)
        decline=improved+[(8,'R',8)]*5
        self.assertEqual(from_questions(decline,20)['grade'],'75.0%')
        self.assertEqual(from_questions(decline,20)['replaced'],25)

    def test_no_decay_without_new_reached_questions(self):
        base=[(1,'G',1)]*7+[(2,'G',2)]*7+[(3,'G',3)]*6
        initial=from_questions(base,20)
        same=from_questions(base+[(4,'N',8),(5,'N',10)],20)
        self.assertEqual(same['grade'],initial['grade'])
        self.assertEqual(same['weeks_span'],initial['weeks_span'])


if __name__ == '__main__': unittest.main()
