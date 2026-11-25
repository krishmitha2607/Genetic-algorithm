# Hybrid timetable generator: implementation and research notes

## What was changed

The original `implementation/course_modelling/timetable_generator_v2.py` is retained. The new research implementation is `implementation/course_modelling/hybrid_timetable_ga.py`.

1. **Multi-objective optimisation (NSGA-II):** optimises hard-constraint violations, student-facing soft-constraint score, and room-load imbalance as separate objectives. It uses non-dominated sorting and crowding distance rather than collapsing every criterion into one arbitrary weighted number.
2. **Selection alternatives:** tournament, rank-based, and rank-weighted roulette selection.
3. **Crossover alternatives:** single-point, multi-point, and uniform crossover.
4. **Adaptive GA parameters:** mutation probability rises during stagnation; crossover probability is adjusted within configured bounds. Per-generation values are logged.
5. **Hybrid local search:** course move, timeslot swap, and segment-reversal neighbourhoods. A bounded tabu list discourages revisiting recent schedules (with an aspiration rule for a dominating candidate).
6. **Greedy repair / feasible placement:** conflict-heavy courses are placed first; the repair routine tries to remove student-time and room-time collisions and respects room capacity/features where supplied.
7. **Dynamic updates:** update a course's enrolment and block/restore a course timeslot before rerunning optimisation.
8. **Parallel execution:** `run_parallel_islands` runs independent seeded GA searches in separate processes and selects the best returned candidate. This is parallel independent runs, not an island model with migration.
9. **Reproducible output:** timetable CSV, metrics JSON, and convergence CSV are written by `save_outputs`.
10. **Tests and ablation runner:** basic correctness tests are in `tests/`; `run_experiments.py` compares baseline settings with local search/adaptation/operator/selection variants over repeated seeds.

## What the supplied data can and cannot validate

The repository contains Toronto examination benchmark `.crs` and `.stu` files. The parser uses these to recover course enrolments and student conflicts. These are useful for exam-timetabling experiments.

The Toronto files do **not** provide room capacities, room features, faculty availability, historical demand, travel times, or traffic. The command-line runner therefore creates clearly labelled **synthetic room records** with capacity sufficient for the largest course. Room capacity/feature constraints are fully checked when real room data are supplied to `TimetablingProblem`, but the benchmark run cannot be presented as validation against real university room allocation.

## Red-highlighted recommendations: scope decision

### Implemented in this code
- Hybrid GA + local search; move/swap/segment-reversal neighbourhoods and tabu memory.
- Multiple crossover and selection strategies.
- Adaptive mutation and crossover probabilities.
- Multi-objective optimisation of feasibility, student soft constraints, and room-load balance.
- Parallel independent GA runs.
- Re-optimisation hooks for enrolment changes and timeslot availability changes.
- Repeatable tests, convergence logging, and a configurable Toronto benchmark runner.

### Partially supported / requires additional data or deployment work
- Larger institutions and real-world room policies: parser and constraint model are extensible, but additional institutional data adapters and constraints must be supplied and tested.
- Last-minute updates: the model can accept changes and be rerun; there is no deployed live timetable service, event listener, or automatic rescheduling approval workflow.
- Robust/uncertain demand: enrolment can be updated, but stochastic demand scenarios and robust optimisation are not yet implemented.
- Parallel speed-up: independent process runs are available; speed-up must be measured on the target machine and large datasets. No claim of a measured speed-up is made.

### Not implemented (not supported by the supplied timetable data or outside this problem domain)
- Machine-learning prediction of faculty availability, room demand, traffic, or student preferences: no historical labelled data/features are included. Adding a model without such data would create unsupported results.
- Real-time traffic/travel-time prediction and route optimisation: these recommendations belong to the bus/railway papers in the comparison table, not the university exam/course timetabling problem.
- Vendor Management System / external timetable API integration: no API credentials, endpoint specification, or integration environment is provided.

## Run instructions

From the `Genetic-algorithm` directory:

```bash
python implementation/course_modelling/hybrid_timetable_ga.py --dataset car-s-91 --population 60 --generations 200 --out outputs
```

Parallel independent runs:

```bash
python implementation/course_modelling/hybrid_timetable_ga.py --dataset car-s-91 --workers 4 --population 60 --generations 200 --out outputs_parallel
```

Ablation experiment (multiple seeds and configurations):

```bash
python implementation/course_modelling/run_experiments.py --dataset car-s-91 --runs 5 --population 50 --generations 100 --out experiment_results.csv
```

Tests:

```bash
python -m unittest discover -s tests -v
```

## Research-paper reporting cautions

- Report the exact dataset, seed, population size, generation limit, operator settings, machine specification, runtime, and all three objective values.
- Compare the original GA, GA + local search, adaptive GA, and multi-objective variants using repeated runs. Report mean, standard deviation, and best/worst values; do not report a single lucky run as proof.
- The current `run_experiments.py` is an ablation scaffold. Run it and analyse its generated CSV before writing performance claims.
- The room-load objective uses synthetic room data in the supplied Toronto benchmark configuration; clearly disclose this in the paper.
- Do not claim ML prediction, live deployment, or traffic-aware scheduling based on this implementation.
