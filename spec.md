# UCTP Timetable Generator Specification (P#1)

## Goal
Build a UCTP timetable generator using a hybrid Genetic Algorithm + Local Search, with plug-in hard/soft constraints. The system should accept a dataset of courses, rooms, and student enrollments, and output a feasible timetable with minimized soft violations.

## Scope
- Target problem: University Course Timetabling Problem (UCTP).
- Timeslots: 5 days × 9 periods (45 total), 45-minute periods.
- Chromosome: one gene per course = `(timeslot, room)`.
- Constraints are pluggable via an interface.

## Inputs
- `courses`: list of {id, name, required_features}
- `rooms`: list of {id, capacity, features}
- `students`: mapping student_id -> list of course_ids
- `timeslots`: fixed list of 45 slots (indexable)

## Derived Data
- `conflict_matrix[i][j]`: true if course i and j share at least one student
- `course_enrollment[course_id]`: number of students in each course

## Outputs
- `timetable`: list indexed by course_id
  - each entry: `(timeslot_index, room_id)`
- `fitness`: hard violations + weighted soft violations
- Optional: per-constraint violation counts

## Constraint Plug-in Interface
- `Constraint.check(timetable, problem) -> int` (violations)
- `HardConstraint` and `SoftConstraint` subclasses
- `SoftConstraint` includes weight

## Hard Constraints (must be 0)
1. No student conflict: courses with shared students cannot be in same timeslot
2. Room capacity: enrolled students <= room capacity
3. Room features: room must include course required features
4. One course per room per timeslot

## Soft Constraints (weighted)
1. Max 2 courses per student per day
2. No consecutive courses for a student
3. Avoid last period

## Fitness Function
- `fitness = hard_violations * BIG_M + sum(soft_violations * weight)`
- `BIG_M` large enough to ensure any hard violation is worse than any soft combination

## Initialization
- Constructive assignment using feasible slots/rooms
- If placement fails: local repair (swap or move)
- Initial population should be mostly feasible

## GA Operators
- Selection: tournament
- Crossover: single-point or uniform
- Mutation: random change of timeslot or room
- Elitism: keep best

## Local Search (Hybrid)
- Hill-climbing using neighbor moves:
  - swap two course assignments
  - move one course to another slot/room
- Apply to top-k or probabilistic subset each generation

## Evaluation
- Track:
  - best fitness per generation
  - hard vs soft violations
  - GA-only vs GA+local-search comparison

## Milestones
1. Data model + conflict matrix
2. Constraint interface + hard constraints
3. Soft constraints + weighted fitness
4. Feasible initializer
5. GA loop
6. Local search integration
7. Report + comparison table
