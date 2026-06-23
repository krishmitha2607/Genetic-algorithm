# Report: A Custom-based Crossover Technique in Genetic Algorithm for Course Scheduling Problem

## Paper Title
A Custom-based Crossover Technique in Genetic Algorithm for Course Scheduling Problem

## Year
2020

## Problem Domain
The research addresses the complex task of course scheduling (timetabling) within a high school environment (specifically, SMA Surya Wisata, Bali). Course scheduling is identified as a combinatorial problem due to the numerous constraints and resources that need to be managed effectively. The primary goal is to maximize the usability of allocated resources and minimize the violation of constraints. The paper distinguishes between two types of constraints:
*   **Hard Constraints:** These are non-negotiable rules (e.g., a teacher cannot teach two classes simultaneously, a course must be taught by a qualified teacher, specific time slots for national ceremonies). Violating these makes the schedule invalid.
*   **Soft Constraints:** These are desirable conditions that, if violated, reduce the quality or user satisfaction of the schedule but do not make it invalid (e.g., a teacher's workload, consistent lesson hours, morning sessions completed within certain timeframes). The objective is to minimize soft constraint violations.

## GA Variant
The paper proposes a novel, custom Genetic Algorithm (GA) specifically designed to improve the crossover operator for course scheduling. The core idea is to generate only one offspring per crossover operation, selecting the "best" gene from each parent based on a penalty-minimization criterion. This custom GA is then compared against standard one-point and two-point crossover techniques. The overall GA structure follows the typical flow of initialization, fitness evaluation, selection, crossover, mutation, repair, and elitism.

## Encoding Method
The problem's solution, a course timetable, is represented as a **2-dimensional chromosome (matrix)**.
*   **Structure:** The chromosome is a grid where columns represent different "classes" (groups of students) and rows represent "time slots" (day and detailed time section within the day, up to 11 sections per day).
*   **Cell Content:** Each cell at the intersection of a class and a time slot contains a "code" that represents a specific course taught by a specific teacher. For example, "code 12 represents teacher Rudy and History lesson." This encoding allows for a direct representation of the timetable.

## Operators Used

### 1. Selection
*   **Method:** **Tournament Selection** is employed.
*   **Mechanism:** From the current population, `k` individuals are randomly chosen. These `k` individuals are then ranked based on their fitness values. The two individuals with the highest fitness (i.e., lowest penalty) are selected as parents for the crossover operation.

### 2. Crossover
*   **Method:** A **Custom Crossover Technique** is the central contribution of this paper. It is compared with one-point and two-point crossover.
*   **Mechanism of Custom Crossover:** Unlike traditional methods that typically produce two offspring, this technique generates **only one offspring** from two parents. For each gene (which corresponds to a column/class in the 2D chromosome), the algorithm compares the "penalty value" (sum of soft constraint violations 13-19 from Table 1) of Parent 1 and Parent 2 for that specific column. The gene from the parent that has the *lower* penalty for that column is selected and copied into the corresponding column of the new offspring. This method prioritizes minimizing soft constraint violations at the gene level.
*   **Comparison:** The paper benchmarks this custom crossover against one-point and two-point crossover, demonstrating its superiority in terms of achieving better fitness values and faster convergence (though slightly slower than two-point crossover in convergence speed).

### 3. Mutation
*   **Method:** A **"Change Technique"** for mutation.
*   **Mechanism:** Mutation occurs based on a predefined probability (`pm`). If a randomly generated number falls below `pm`, a mutation event occurs. Selected genes (cells in the chromosome) are randomly chosen, and their values (course-teacher assignments) are changed.
*   **Purpose:** The primary goal of mutation is to maintain genetic diversity within the population, preventing premature convergence to local optima by introducing new genetic material.

### 4. Repair
*   **Method:** A **"Repair"** mechanism is implemented as an additional step.
*   **Mechanism:** After crossover and mutation, the generated chromosomes might violate hard constraints. The repair mechanism systematically checks each gene (cell) in the chromosome. If a gene violates a hard constraint, it is modified ("changed with an appropriate value") to ensure that all hard constraints are satisfied.
*   **Purpose:** This step ensures the feasibility and validity of all generated timetables, as hard constraint violations render a schedule unusable.

### 5. Elitism
*   **Method:** **Elitism** is applied in each iteration.
*   **Mechanism:** The algorithm selects members for the next generation's population from a pool comprising the old population and the newly generated offspring. Only chromosomes with higher fitness values (i.e., fewer soft constraint violations) are chosen. The number of selected chromosomes matches the predefined population size.
*   **Purpose:** Elitism guarantees that the best solutions found so far are always preserved and passed on to subsequent generations, contributing to the overall improvement of the population over time.

## Limitations
The paper identifies several points:
1.  **Convergence Speed vs. Two-Point Crossover:** While the custom crossover is superior in fitness, its convergence speed is "a bit slower than the two-point crossover."
2.  **Evaluation of Satisfaction Level:** The paper notes that "a further evaluation process of the satisfaction level is needed." This suggests that the current fitness function, while effective at minimizing calculated penalties, might not perfectly align with human-perceived "satisfaction" of the schedule. There might be nuances in user preferences not fully captured by the current soft constraints and their penalty weights.
3.  **Local Optima:** Although mutation is used to prevent being trapped in local optima, the effectiveness of this is always a challenge in GA research.

## Suggested Solutions
The authors suggest a future direction to enhance the solution:
*   **Combination with Improved Adaptive GA:** They propose combining their custom crossover technique with an "improved adaptive genetic algorithm" (referencing previous work by Wen-jing, 2018). The aim is to investigate whether this combination can lead to even better fitness results, potentially addressing the minor trade-offs in convergence speed or further refining the satisfaction level. An adaptive GA typically adjusts parameters like `pc` (crossover probability) and `pm` (mutation probability) dynamically during the run, which could complement the custom crossover's performance.

## Key Concepts Explained:

*   **Genetic Algorithm (GA):** A heuristic search algorithm inspired by the process of natural selection and evolution. It is commonly used to find approximate solutions to optimization and search problems. GAs simulate natural evolution processes like selection, crossover, and mutation over successive generations of a "population" of candidate solutions.
*   **Combinatorial Problem:** A type of problem in mathematics and computer science that involves finding an optimal object from a finite (often very large) set of objects. Course scheduling is a classic example, as there are countless ways to arrange courses, teachers, and rooms, and the challenge is to find the "best" arrangement given various constraints.
*   **Chromosome (in GA):** A representation of a candidate solution to the problem. In this paper, it's a 2D matrix representing a timetable.
*   **Gene (in GA):** A component of a chromosome, typically representing a single variable or decision in the solution. Here, a gene corresponds to a specific course-teacher assignment within a class and time slot.
*   **Population (in GA):** A collection of chromosomes (candidate solutions) that evolves over generations.
*   **Fitness Function:** A function that quantifies the "goodness" of a chromosome (solution). In this paper, the fitness function is `1 / (1 + total_penalty)`, where `total_penalty` is the sum of soft constraint violations. A higher fitness value indicates a better schedule.
*   **Selection:** The process of choosing parent chromosomes from the current population to create a new generation. Fitter individuals have a higher chance of being selected.
*   **Crossover (Recombination):** A genetic operator that combines genetic material from two parent chromosomes to produce new offspring chromosomes. It's analogous to biological reproduction. Different types (one-point, two-point, uniform, custom) vary in how genes are exchanged.
*   **Mutation:** A genetic operator that introduces random changes in one or more genes of a chromosome. It helps maintain genetic diversity and prevents the GA from getting stuck in local optima.
*   **Elitism:** A strategy in GAs where a certain number of the best-performing individuals (elites) from the current generation are directly copied into the next generation without undergoing crossover or mutation. This ensures that the quality of the solution does not degrade from one generation to the next.
*   **Hard vs. Soft Constraints:**
    *   **Hard Constraints:** Must be satisfied for a solution to be considered valid. Violations make the solution infeasible.
    *   **Soft Constraints:** Desirable but not strictly mandatory. Violations reduce the quality or optimality of a solution, but it remains feasible. The goal is to minimize their violations.

This report summarizes the key aspects of the paper, focusing on the requested criteria and providing detailed explanations of the genetic algorithm concepts involved.