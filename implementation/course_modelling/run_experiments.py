"""Repeatable ablation study: GA-only vs hybrid and operator/selection variants."""
import argparse, csv
from pathlib import Path
from hybrid_timetable_ga import (TimetablingProblem, HybridGeneticAlgorithm,
    parse_toronto, make_demo_rooms)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--dataset',default='car-s-91')
    ap.add_argument('--runs',type=int,default=5); ap.add_argument('--population',type=int,default=50)
    ap.add_argument('--generations',type=int,default=100); ap.add_argument('--out',default='experiment_results.csv')
    a=ap.parse_args(); root=Path(__file__).resolve().parents[2]
    base=root/'dataset_exam'/'toronto'/a.dataset
    courses,counts,conflicts,enrollments=parse_toronto(str(base)+'.crs',str(base)+'.stu')
    p=TimetablingProblem(courses,counts,conflicts,make_demo_rooms(courses,counts),enrollments=enrollments)
    configs=[('GA_baseline',False,False,'single_point','tournament'),
             ('Hybrid_adaptive',True,True,'multi_point','tournament'),
             ('Hybrid_uniform_rank',True,True,'uniform','rank'),
             ('Hybrid_uniform_roulette',True,True,'uniform','roulette')]
    rows=[]
    for name,ls,adaptive,cross,selection in configs:
        for run in range(a.runs):
            ga=HybridGeneticAlgorithm(p,population_size=a.population,generations=a.generations,
                local_search=ls,adaptive=adaptive,crossover=cross,selection=selection,seed=1000+run)
            best,_=ga.run()
            rows.append({'configuration':name,'run':run+1,'hard_violations':best.objectives[0],
                         'soft_score':best.objectives[1],'room_imbalance':best.objectives[2],
                         'generations_executed':len(ga.history)})
            print(name,run+1,best.objectives)
    with open(a.out,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    print('Saved',a.out)
if __name__=='__main__': main()
