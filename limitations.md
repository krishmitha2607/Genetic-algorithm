---
id: limitations
aliases: []
tags: []
---

paper: Synchronization in Public Transportation: A Review of Challenges and Techniques								

- talks about various methods used for time tabling

words:
- SCSO-GA
- CPLEX model

limitations:
- Selection of parameters:
    - inappropriate choices lead can hinder convergence or lead to meaningless results


---

paper: A Data-Driven Timetable Optimization of Urban Bus Line Based on Multi-Objective Genetic Algorithm
[link](https://sci-hub.se/10.1109/TITS.2020.3025031)


**1. GA Variant Used:**
* **Improved NSGA-II (Non-dominated Sorting Genetic Algorithm II)** for multi-objective optimization.

**2. Problem Domain:**
* **Bus timetable optimization** with multiple objectives.

**3. Representation (Coding):**

* **Real-coded scheme** → each gene represents departure time of a bus.
* Chromosome length = max number of bus services (`I`).
* Genes arranged in ascending order (`x1 ≤ x2 ≤ … ≤ xI`).
* Duplicate genes removed in final solution.

**4. Operators & Process:**

* **Initialization:** Genes sampled in range `[Wf, Wl]` (start/end timetable).
* **Selection:** Tournament selection (tie-breaker = crowding distance).
* **Crossover:**

  * Pc (crossover probability)
  * 50% single-point crossover
  * 50% two-point crossover
* **Mutation:**

  * With probability Pm
  * Either (a) reselect random value from `[Wf, Wl]` or
  * (b) replace gene with another chromosome’s gene.
  * Chromosome reordered after mutation.
* **Survivor Selection:** Elitism (combine parents + offspring, pick best).
* **Archiving:** Store Pareto-optimal solutions in archive set Z.

**5. Limitations (explicit/implicit in text):**

* They **designed a special coding scheme** to reduce computation → suggests **computational complexity** was an issue.
* Need for multiple crossover/mutation operators to “maintain diversity” → implies **risk of premature convergence**.
* Constraint handling (genes must be ascending, duplicates discarded) → potential **feasibility issues in solutions**.

**6. Suggested Solutions (your critique):**

* To address **computational cost** → consider **parallel/distributed NSGA-II** or hybrid with local search to prune infeasible solutions faster.
* To handle **premature convergence** → adaptive mutation/crossover rates, or integrate with **diversity-preserving mechanisms** (e.g., crowding, niching).
* To improve **feasibility handling** → use **repair functions** or constraint-preserving initialization, rather than discarding duplicates after the fact.
* For scalability → explore **other multi-objective metaheuristics** (MOEA/D, SPEA2, or hybrid GA + heuristics).

---

* **GA Variant**: Improved NSGA-II
* **Encoding**: Real-coded, timetable-based
* **Operators**: Tournament selection, single/two-point crossover, dual mutation strategies, elitism
* **Limitations**: Computational complexity, premature convergence, feasibility constraints
* **Suggested Fixes**: Parallelization, adaptive operators, repair mechanisms, hybrid with local search

