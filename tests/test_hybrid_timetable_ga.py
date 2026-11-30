import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'implementation'/'course_modelling'))
from hybrid_timetable_ga import TimetablingProblem, HybridGeneticAlgorithm, Individual

class TimetableTests(unittest.TestCase):
    def setUp(self):
        courses=[{'id':'A','name':'A'},{'id':'B','name':'B'},{'id':'C','name':'C'}]
        counts={'A':10,'B':12,'C':8}
        conflicts=[[False,True,False],[True,False,True],[False,True,False]]
        rooms=[{'id':'R1','capacity':20,'features':[]},{'id':'R2','capacity':20,'features':[]}]
        self.p=TimetablingProblem(courses,counts,conflicts,rooms,days=2,periods_per_day=3,
                                  enrollments={'S1':['A','B'],'S2':['B','C']})
    def test_conflict_is_hard_violation(self):
        x=Individual([(0,0),(0,1),(1,0)]); self.p.evaluate(x)
        self.assertGreater(x.objectives[0],0)
    def test_room_collision_is_hard_violation(self):
        x=Individual([(0,0),(1,0),(0,0)]); self.p.evaluate(x)
        self.assertGreater(x.objectives[0],0)
    def test_live_slot_block(self):
        self.p.block_timeslot('A',0)
        self.assertNotIn(0,self.p.feasible_timeslots(0))
    def test_live_enrollment_update(self):
        self.p.update_enrollment('A',17)
        self.assertEqual(self.p.students_per_course['A'],17)
    def test_hybrid_ga_returns_evaluated_solution(self):
        ga=HybridGeneticAlgorithm(self.p,population_size=8,generations=3,seed=7)
        best,front=ga.run()
        self.assertEqual(len(best.genes),3); self.assertTrue(front)
        self.assertGreaterEqual(len(ga.history),1); self.assertLessEqual(len(ga.history),3)

if __name__=='__main__': unittest.main()

class ITCCourseDatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from hybrid_timetable_ga import parse_itc_course_dataset
        cls.root = Path(__file__).resolve().parents[1]
        cls.problem = parse_itc_course_dataset(cls.root / 'dataset_course' / 'comp01.ctt')

    def test_itc_parser_expands_each_course_into_lectures(self):
        self.assertEqual(len(self.problem.course_specs), 30)
        self.assertEqual(self.problem.n, 160)

    def test_course_lectures_are_conflicting(self):
        lecture_indices = [i for i, event in enumerate(self.problem.courses)
                           if event['course_id'] == 'c0001']
        self.assertGreater(len(lecture_indices), 1)
        a, b = lecture_indices[:2]
        self.assertTrue(self.problem.conflicts[a][b])

    def test_unavailable_periods_are_removed(self):
        i = next(i for i, event in enumerate(self.problem.courses)
                 if event['course_id'] == 'c0001')
        self.assertTrue(set(range(24, 30)).isdisjoint(self.problem.feasible_timeslots(i)))

    def test_room_capacity_is_a_soft_constraint(self):
        i = next(i for i, event in enumerate(self.problem.courses)
                 if event['course_id'] == 'c0001')
        self.assertEqual(len(self.problem.feasible_rooms(i)), len(self.problem.rooms))

    def test_hybrid_ga_runs_on_comp01(self):
        from hybrid_timetable_ga import HybridGeneticAlgorithm
        ga = HybridGeneticAlgorithm(self.problem, population_size=8, generations=3, seed=7)
        best, front = ga.run()
        self.assertEqual(len(best.genes), self.problem.n)
        self.assertTrue(front)
        self.assertEqual(self.problem.validate(best)['hard_violations'], 0)
