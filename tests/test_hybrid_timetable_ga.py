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
