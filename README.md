# Hybrid Genetic Algorithm for University Timetable Optimization

A Genetic Algorithm-based optimization project that explores the generation of feasible and efficient university timetables using evolutionary computation and hybrid optimization techniques.

## Project Overview

University timetable generation is a complex scheduling problem involving multiple constraints, including course requirements, student enrolments, available time slots, classroom assignments, and scheduling conflicts.

Creating timetables manually can be time-consuming and may result in scheduling conflicts or inefficient resource utilization.

This project explores the use of a **Hybrid Genetic Algorithm (Hybrid GA)** to automate timetable generation and improve scheduling quality.

The proposed approach combines the traditional Genetic Algorithm with additional optimization techniques such as:

- Advanced selection strategies
- Multiple crossover operators
- Adaptive mutation and crossover
- Multi-objective optimization using NSGA-II
- Local Search
- Tabu Search
- Greedy repair mechanisms

The objective is to investigate whether combining evolutionary search with additional optimization strategies can produce better timetable solutions than a conventional Genetic Algorithm.

---

## Project Objectives

The main objectives of this project are:

1. Automate university timetable generation using Genetic Algorithms.
2. Minimize hard-constraint violations and improve timetable feasibility.
3. Improve timetable quality by optimizing soft constraints.
4. Explore adaptive evolutionary operators.
5. Integrate local optimization techniques to refine candidate solutions.
6. Investigate multi-objective optimization using NSGA-II.
7. Compare the performance of a traditional GA with the proposed Hybrid GA.
8. Evaluate the algorithm using benchmark timetabling datasets.

---

## Genetic Algorithm vs Hybrid Genetic Algorithm

### Traditional Genetic Algorithm

A traditional Genetic Algorithm uses evolutionary operations to search for good solutions.

Its main stages are:

1. Population initialization
2. Fitness evaluation
3. Selection
4. Crossover
5. Mutation
6. Generation replacement

These operations are repeated over multiple generations to improve the population.

### Proposed Hybrid Genetic Algorithm

The Hybrid GA extends the traditional approach by integrating additional optimization techniques.

| Technique | Purpose |
|---|---|
| Genetic Algorithm | Evolves candidate timetable solutions |
| Tournament Selection | Selects candidates through tournament comparisons |
| Rank-Based Selection | Selects candidates according to their ranking |
| Roulette-Wheel Selection | Selects candidates based on fitness probabilities |
| Single-Point Crossover | Combines parent solutions at one crossover point |
| Multi-Point Crossover | Combines parent solutions at multiple points |
| Uniform Crossover | Exchanges genes between parent solutions |
| Adaptive Mutation | Adjusts mutation probability during optimization |
| Adaptive Crossover | Adjusts crossover probability during optimization |
| NSGA-II | Supports multi-objective optimization |
| Local Search | Improves solutions through neighborhood modifications |
| Tabu Search | Avoids repeatedly exploring recently visited moves |
| Greedy Repair | Attempts to repair invalid candidate solutions |
| Elitism | Preserves promising solutions across generations |

The purpose of this hybrid approach is to combine the global search capabilities of GA with additional techniques that refine and improve candidate solutions.

---

## Algorithm Workflow

The general workflow of the Hybrid GA is:

1. **Dataset Input:** Read the selected benchmark dataset.
2. **Population Initialization:** Generate an initial population of candidate timetables.
3. **Objective Evaluation:** Evaluate each candidate using the defined objective functions.
4. **Selection:** Select promising candidate solutions.
5. **Crossover:** Generate new candidates by combining parent solutions.
6. **Mutation:** Introduce variations to explore alternative solutions.
7. **Local Optimization:** Apply local search and Tabu Search to refine candidates.
8. **Constraint Repair:** Attempt to correct invalid assignments using greedy repair.
9. **Population Update:** Apply elitism and evolutionary replacement.
10. **Termination:** Continue until the stopping condition is reached.
11. **Final Validation:** Evaluate the best candidate and save the resulting timetable and metrics.

---

## Optimization Objectives

The implementation considers multiple timetable evaluation objectives.

### 1. Hard Constraints

Hard constraints represent mandatory scheduling requirements.

Examples include:

- Avoiding conflicting examinations for students.
- Preventing invalid simultaneous assignments.
- Respecting the scheduling restrictions represented by the selected benchmark.

The objective is to minimize hard-constraint violations.

### 2. Soft Constraints

Soft constraints represent preferences or desirable scheduling conditions.

The objective is to improve timetable quality by minimizing the applicable soft-constraint penalties or scores.

The exact interpretation of the reported soft score depends on the objective function implemented in the selected configuration.

### 3. Room Utilization Imbalance

Room utilization imbalance evaluates how evenly room resources are utilized.

The objective is to reduce unnecessary imbalance in room usage.

**Note:** Room-utilization evaluation may use synthetic or demonstration room information where actual room-capacity and availability information is not supplied by the benchmark. Such results should be interpreted accordingly.

---

## Repository Structure

The repository is organized into the following major directories:

```text
Genetic-algorithm/
│
├── assets/
│   ├── papers/
│   ├── filter.py
│   └── papers.csv
│
├── dataset_course/
│   └── Course timetabling benchmark datasets
│
├── dataset_exam/
│   └── Examination timetabling benchmark datasets
│
├── implementation/
│   └── course_modelling/
│       ├── hybrid_timetable_ga.py
│       ├── run_experiments.py
│       ├── timetable_generator_v2.py
│       ├── paper_1.py
│       └── paper_1_implementation.py
│
├── tests/
│   └── test_hybrid_timetable_ga.py
│
├── reports/
│
├── raw/
│
└── IMPLEMENTATION_NOTES.md
```

*The tree highlights important project components; additional original files and subdirectories may also be present.*

### Important Files

| File | Description |
|---|---|
| `hybrid_timetable_ga.py` | Main implementation of the Hybrid Genetic Algorithm |
| `run_experiments.py` | Experiment runner for evaluating different algorithm configurations |
| `test_hybrid_timetable_ga.py` | Tests for selected Hybrid GA components |
| `IMPLEMENTATION_NOTES.md` | Additional implementation documentation |

---

## Datasets

The project contains two categories of benchmark datasets.

### 1. Course Timetabling Datasets

The `dataset_course/` directory contains course-timetabling benchmark instances.

These datasets are intended for evaluating university course scheduling problems.

Course timetabling involves assigning courses to appropriate time slots and rooms while considering relevant scheduling constraints.

### 2. Examination Timetabling Datasets

The `dataset_exam/` directory contains examination-timetabling benchmark instances, including Toronto benchmark instances.

For example:

`ear-f-83`

This is an examination-timetabling benchmark instance used to evaluate examination scheduling algorithms.

### Important Dataset Distinction

| Dataset category | Problem |
|---|---|
| ITC `.ctt` datasets | University course timetabling |
| Toronto examination datasets | University examination timetabling |

Course timetabling and examination timetabling are related but different optimization problems.

**Research note:** The current documented execution result uses `ear-f-83`, an examination-timetabling dataset. It should not be presented as the main result for university course timetabling. Compatibility with the ITC `.ctt` format and validation against its corresponding constraints must be established before reporting course-timetabling results.

---

## Technologies Used

- **Programming Language:** Python
- **Optimization:** Genetic Algorithms
- **Multi-Objective Optimization:** NSGA-II
- **Search Techniques:** Local Search and Tabu Search
- **Optimization Strategy:** Greedy Repair
- **Data Input:** Benchmark timetabling datasets
- **Version Control:** Git and GitHub

This project focuses on optimization algorithms. It does not currently require a Machine Learning training pipeline.

Datasets are used as input to the optimization process; using datasets does not itself mean that Machine Learning is being implemented.

---

## Getting Started

### Prerequisites

- Python installed on your system.
- Git installed on your system.
- A local copy of this repository.
- Required Python dependencies for the project scripts.

### Step 1: Clone the Repository

```bash
git clone https://github.com/krishmitha2607/Genetic-algorithm.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Genetic-algorithm
```

### Step 3: Install Dependencies

If the repository contains a `requirements.txt` file, install its dependencies using:

```bash
pip install -r requirements.txt
```

If no dependency file is present, install the packages required by the implementation scripts.

### Step 4: Run the Hybrid Genetic Algorithm

The following command was used for the documented examination-timetabling test:

```bash
python -u implementation/course_modelling/hybrid_timetable_ga.py --dataset ear-f-83 --population 10 --generations 5 --out outputs
```

This executes the Hybrid GA with:

- Dataset: `ear-f-83`
- Population size: `10`
- Number of generations: `5`
- Output directory: `outputs`

The dataset argument above refers to the examination-timetabling test instance. Use a course benchmark only after verifying that the implementation supports its format and constraints.

---

## Sample Execution Result

The following result was obtained during an initial execution using the `ear-f-83` examination-timetabling benchmark.

```text
Best objectives (hard, soft, room imbalance):
(0.0, 5082.0, 11.682778836545594)

Validation:
{
    'hard_violations': 0,
    'soft_score': 5082.0,
    'room_imbalance': 11.682778836545594,
    'feasible': True
}

Saved timetable and metrics to outputs
```

### Result Interpretation

| Metric | Result |
|---|---:|
| Hard Violations | 0 |
| Soft Score | 5082.0 |
| Room Imbalance | 11.6828 |
| Feasibility | True |

The validator reported zero hard-constraint violations for this particular execution.

**Important:** This is an initial feasibility result, not proof that the Hybrid GA outperforms a traditional GA. It is also not a final course-timetabling benchmark result.

---

## Planned Research Experiments

The project aims to evaluate the proposed Hybrid GA through controlled comparative experiments.

| Experiment | Purpose |
|---|---|
| Original GA vs Hybrid GA | Evaluate the improvement introduced by hybrid optimization |
| GA vs GA + Tabu Search | Investigate the contribution of Tabu Search |
| Single-Objective GA vs NSGA-II | Compare single-objective and multi-objective optimization |
| Fixed vs Adaptive Mutation | Evaluate adaptive mutation strategies |
| Different Population Sizes | Study the effect of population size |
| Execution Time Comparison | Measure computational efficiency |
| Multiple Benchmark Datasets | Evaluate performance across different instances |

These experiments should use consistent configurations and repeated runs wherever appropriate.

Useful evaluation measures include:

- Hard-constraint violations
- Soft-constraint score
- Feasibility rate
- Room-utilization imbalance
- Execution time
- Best, average and worst objective values
- Standard deviation across repeated runs

The final comparative results should be reported only after the corresponding experiments have been executed.

---

## Research Scope and Future Improvements

The following improvements can strengthen the project and its experimental evaluation.

### 1. Benchmark Validation

- Verify compatibility with ITC course-timetabling datasets.
- Validate hard and soft constraints against benchmark definitions.
- Evaluate multiple course-timetabling instances.

### 2. Comparative Evaluation

- Implement a fair comparison with the original GA.
- Isolate the contribution of Tabu Search.
- Compare single-objective and NSGA-II configurations.
- Evaluate fixed and adaptive evolutionary operators.

### 3. Experimental Analysis

- Perform multiple runs with different random seeds.
- Record execution time.
- Calculate mean, best and worst performance.
- Analyze standard deviation.
- Generate comparative tables and graphs.

### 4. Realistic Scheduling Constraints

Where suitable institutional data is available, additional constraints can be investigated:

- Faculty availability
- Classroom capacity
- Laboratory requirements
- Course preferences
- Department-specific restrictions
- Student scheduling preferences

### 5. Potential Extensions

Possible future research directions include:

- Island-model Genetic Algorithms with population migration.
- More advanced constraint-repair strategies.
- Real-time timetable reoptimization.
- Machine Learning-assisted objective estimation, if justified by experimental needs.
- A timetable management interface.

These are potential extensions and should not be interpreted as currently completed features.

---

## Current Project Status

The repository contains the original project files and an upgraded Hybrid GA implementation.

The documented implementation includes evolutionary operators, adaptive strategies, multi-objective optimization components, local search, Tabu Search and greedy repair.

An initial execution was successfully completed using the `ear-f-83` examination-timetabling benchmark.

The main remaining research work is to validate the implementation against course-timetabling benchmarks and complete the planned comparative experiments.

---

## Conclusion

This project explores a Hybrid Genetic Algorithm approach to timetable optimization by combining evolutionary computation with additional search and repair techniques.

The goal is to investigate how these techniques can improve timetable feasibility, solution quality and optimization performance.

The project emphasizes systematic experimentation, benchmark validation and comparative analysis to evaluate the effectiveness of the proposed approach.

---

*This repository is an ongoing research and implementation project. Reported results represent only the experiments explicitly executed and validated.*
