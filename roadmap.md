---
id: roadmap
aliases: []
tags: []
---

# Roadmap: UCTP Hybrid GA Timetable Generator (P#1)

This roadmap targets the University Course Timetabling Problem (UCTP) and aligns to P#1 (hybrid GA + local search). It focuses on a plug-in constraint architecture and a feasible initializer.

## Phase 1: Problem Definition & Data Model
- [ ] Lock scope: UCTP (not ETP), 5 days × 9 periods (45 slots).
- [ ] Define entities: `Course`, `Room`, `Student`, `Timeslot`.
- [ ] Define inputs: course features, room features/capacity, student enrollments.
- [ ] Build conflict matrix from enrollments.

## Phase 2: Chromosome & Representation
- [ ] Choose chromosome: one gene per course = `(timeslot, room)`.
- [ ] Define timetable as list indexed by course ID.
- [ ] Decide encoding and index maps for fast lookup.

## Phase 3: Constraint Plug-in Architecture
- [ ] Create `Constraint` interface: `check(timetable) -> violation_count`.
- [ ] Split into `HardConstraint` and `SoftConstraint`.
- [ ] Hard constraints:
  - No student conflict (shared student, same timeslot)
  - Room capacity sufficient
  - Room features satisfy course requirements
  - One course per room per timeslot
- [ ] Soft constraints (P#1):
  - Max 2 courses per student per day
  - No consecutive courses for a student
  - Avoid last period
- [ ] Fitness combines hard violations (infeasible) and weighted soft violations.

## Phase 4: Feasible Initialization (Critical)
- [ ] Constructive initializer that assigns courses into feasible slots/rooms.
- [ ] Add repair moves if a placement fails (swap, move, reassign room).
- [ ] Ensure initial population is mostly feasible to avoid GA stagnation.

## Phase 5: GA Core (P#1)
- [ ] Selection: tournament.
- [ ] Crossover: single-point or uniform crossover.
- [ ] Mutation: random reassignment of timeslot or room.
- [ ] Elitism: preserve best individual.

## Phase 6: Local Search Hybridization
- [ ] Implement simple hill-climbing with swap/move neighbors.
- [ ] Apply local search to top-k individuals per generation.
- [ ] Track improvement per generation.

## Phase 7: Evaluation & Reporting
- [ ] Log per-generation best fitness (hard vs soft).
- [ ] Compare GA-only vs GA+local-search baseline.
- [ ] Produce final table of violations and convergence trend.

## Phase 8: Real-world Extension (Later)
- [ ] Add real dataset import.
- [ ] Support incremental updates (re-optimization after changes).
