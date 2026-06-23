---
id: final_papers_report
aliases: []
tags: []
---


## 1. Paper Analysis: A Custom-based Crossover Technique in Genetic Algorithm for Course Scheduling Problem

### Paper Title
A Custom-based Crossover Technique in Genetic Algorithm for Course Scheduling Problem

### Year
2020

### Problem Domain
This research addresses the complex task of course scheduling (timetabling) within a high school environment (specifically, SMA Surya Wisata, Bali). It is identified as a combinatorial problem due to the numerous constraints and resources. The primary goal is to maximize resource usability and minimize constraint violations. The paper distinguishes between two types of constraints:
*   **Hard Constraints:** Non-negotiable rules (e.g., a teacher cannot teach two classes simultaneously). Violating these makes the schedule invalid.
*   **Soft Constraints:** Desirable conditions that, if violated, reduce schedule quality but do not make it invalid (e.g., teacher workload). The objective is to minimize soft constraint violations.

### GA Variant
The paper proposes a novel, **custom Genetic Algorithm (GA)** specifically designed to improve the crossover operator for course scheduling. The core idea is to generate only one offspring per crossover operation, selecting the "best" gene from each parent based on a penalty-minimization criterion. This custom GA is compared against standard one-point and two-point crossover techniques.

### Encoding Method
The problem's solution, a course timetable, is represented as a **2-dimensional chromosome (matrix)**.
*   **Structure:** Columns represent "classes" (groups of students), and rows represent "time slots" (day and detailed time section).
*   **Cell Content:** Each cell contains a "code" representing a specific course taught by a specific teacher.

### Operators Used
*   **Selection:** **Tournament Selection** is employed. `k` individuals are randomly chosen, ranked by fitness, and the top two are selected as parents.
*   **Crossover:** A **Custom Crossover Technique** is the central contribution. It generates only one offspring. For each gene (column), it compares the penalty value of Parent 1 and Parent 2, selecting the gene from the parent with the *lower* penalty for the offspring.
*   **Mutation:** A **"Change Technique"** is used. If a random number falls below the mutation probability (`pm`), selected genes are randomly chosen, and their values (course-teacher assignments) are changed.
*   **Repair:** A **"Repair"** mechanism systematically checks and modifies genes (cells) that violate hard constraints after crossover and mutation, ensuring timetable feasibility.
*   **Elitism:** Applied in each iteration. The algorithm selects members for the next generation from both the old population and new offspring, preserving chromosomes with higher fitness values.

### Limitations
1.  **Convergence Speed:** The custom crossover is "a bit slower than the two-point crossover."
2.  **Satisfaction Level Evaluation:** The paper notes that "a further evaluation process of the satisfaction level is needed," suggesting a potential gap between penalty scores and human-perceived satisfaction.
3.  **Local Optima:** Although mutation helps, preventing local optima trapping is an ongoing challenge in GA research.

### Suggested Solutions
*   **Combination with Improved Adaptive GA:** Proposed for future work to combine the custom crossover with an "improved adaptive genetic algorithm" to achieve better results and refine satisfaction.

### Key Concepts Explained:
*   **Genetic Algorithm (GA):** A heuristic search algorithm inspired by natural selection to find approximate solutions to optimization problems.
*   **Combinatorial Problem:** A problem involving finding an optimal object from a finite (often large) set of objects, like course scheduling.
*   **Chromosome (in GA):** A representation of a candidate solution (e.g., a timetable matrix).
*   **Gene (in GA):** A component of a chromosome, representing a specific variable or decision (e.g., a course-teacher assignment).
*   **Population (in GA):** A collection of chromosomes that evolves over generations.
*   **Fitness Function:** Quantifies the "goodness" of a solution (e.g., `1 / (1 + total_penalty)`).
*   **Selection:** Choosing parents for reproduction based on fitness.
*   **Crossover (Recombination):** Combining genetic material from parents to create offspring.
*   **Mutation:** Introducing random changes to maintain diversity and avoid local optima.
*   **Elitism:** Preserving the best solutions across generations.
*   **Hard vs. Soft Constraints:** Mandatory rules vs. desirable conditions.

---

## 2. Paper Analysis: Integrated optimization of line planning and timetabling on high-speed railway network considering cross-line operation

### Paper Title
Integrated optimization of line planning and timetabling on high-speed railway network considering cross-line operation

### Year
2024

### Problem Domain
This research focuses on the **integrated optimization of line planning and timetabling in high-speed railway (HSR) networks, specifically considering cross-line operations**. Cross-line operations improve accessibility but introduce challenges due to capacity limitations. The core problem is to simultaneously optimize:
1.  **Line Plans of Cross-line Trains:** Routes and services for trains operating across multiple main lines.
2.  **Train Timetables:** Scheduling departure/arrival times and stopping patterns.
The objective is to achieve a **balance between operating profit and direct service frequency** for passengers, minimizing deviations from ideal main-line schedules while maximizing direct service for cross-line passengers.

### GA Variant
The paper states that an "**enhanced heuristic genetic algorithm**" is developed to efficiently solve large-scale scenarios. This suggests a standard GA adapted with specific heuristics to handle the complexities of the problem, which is primarily formulated as a **mixed-integer programming (MIP) model** based on an **event-activity network framework**. The GA serves as an efficient solver for this complex optimization problem.

### Encoding Method
The paper describes an **MIP model** and an **event-activity network framework** but **does not explicitly detail the chromosome encoding method** for the GA. Given the MIP formulation, a plausible encoding would likely involve:
*   **Integer variables:** Representing discrete decisions (e.g., line choice, stopping patterns, time slots).
*   **Binary variables:** Representing yes/no decisions (e.g., whether a train stops at a station).
The chromosome would likely be a string or array of these variables, mapping to the MIP decision variables.

### Operators Used
The paper states "an enhanced heuristic genetic algorithm is developed" but **does not explicitly describe the specific genetic operators** (selection, crossover, mutation, etc.). It is presumed that standard GA operators are used, possibly customized with problem-specific heuristics to improve performance and maintain feasibility.

### Limitations
1.  **Capacity Limitations:** A major hurdle for conflict-free scheduling with increased cross-line operations.
2.  **Trade-off Complexity:** Balancing operating profit and direct service frequency is a delicate optimization task.
3.  **Large-scale Scenarios:** Real-world HSR networks present large problem instances, requiring efficient heuristic approaches.
4.  **Service Quality vs. Optimization:** Purely profit- or efficiency-driven optimization might negatively impact passenger experience, necessitating a multi-objective approach.

### Suggested Solutions
*   **Integrated Optimization Methodology:** Simultaneously optimizing line plans and timetables within a single framework.
*   **Mixed-Integer Programming (MIP) Model:** Rigorous mathematical formulation using an event-activity network.
*   **Enhanced Heuristic Genetic Algorithm:** Developed to tackle the computational complexity of the large-scale MIP model efficiently.
*   **Multi-objective Balancing:** Objective function designed to balance conflicting goals (main-line schedule deviations vs. cross-line service frequency).
*   **Real-world Validation:** Applied to the Beijing-Shanghai HSR network.

### Key Concepts Explained:
*   **Integrated Optimization:** Optimizing multiple interconnected problems simultaneously.
*   **Line Planning (Railway):** Designing train routes and service frequencies.
*   **Timetabling (Railway):** Scheduling train movements and stops for conflict-free operations.
*   **Cross-line Operation:** Train service operating across multiple main lines.
*   **High-Speed Railway (HSR):** Fast rail transport with unique optimization challenges.
*   **Mixed-Integer Programming (MIP):** Optimization technique for problems with integer variables.
*   **Event-Activity Network Framework:** Modeling approach representing operations as events and activities.
*   **Heuristic Algorithm:** An algorithm for quick or approximate solutions to complex problems.

---

## 3. Paper Analysis: Optimized Automatic Course Timetabling Service Architecture for Integration with Vendor Management Systems

### Paper Title
Optimized Automatic Course Timetabling Service Architecture for Integration with Vendor Management Systems

### Year
2022

### Problem Domain
This paper addresses the **automation of university course timetabling and its integration with existing Vendor Management Systems (VMS)** (e.g., Banner). The goal is to automate the manual, error-prone timetabling process, ensure constraint satisfaction, and allow seamless integration into a decentralized, service-oriented architecture. Challenges include manual processes, VMS integration complexities, computational complexity (NP-hard), and scalability issues.

### GA Variant
The paper utilizes a **generic Genetic Algorithm (GA) framework** as the core optimization engine. It focuses on the integration of a standard GA into a larger service-oriented architecture rather than proposing a novel GA variant.

### Encoding Method
A timetable is represented as a **chromosome**, which is a **vector of genes**.
*   **Gene Structure:** Each gene represents a scheduled class and consists of:
    *   `A_i`: An integer for the **day of the week**.
    *   `B_i`: Two numerical values for the **time slot** (start and finish times).
*   **Chromosome Length:** `sum(class_i * 2)`.
*   **Class Representation:** Each `class_i` includes a teaching professor, student group, type (theoretical/practical), and duration.

### Operators Used
*   **Selection:** Implied as **fitness-proportional selection**, where parents are chosen based on their fitness values.
*   **Crossover:** **Uniform Crossover** is explicitly mentioned. Genes are selected from either parent with a certain probability for the offspring.
*   **Mutation:** **Uniform Mutation** is explicitly mentioned. Random changes are introduced to gene values based on a mutation rate, often by replacing values with those from a randomly generated chromosome.
*   **Elitism:** Applied to preserve the best solutions. A "small number of elite chromosomes" are directly carried over to the next generation.

### Limitations
1.  **Manual Processes:** Current manual timetabling is inefficient and error-prone.
2.  **VMS Integration Challenges:** Centralized VMS architectures make integration of external solutions difficult.
3.  **Computational Complexity:** University timetabling is an NP-hard problem.
4.  **Scalability Issues:** Centralized VMS can suffer performance and availability problems.
5.  **Room Allocation Omission:** The **current algorithm explicitly does not consider room allocation**.
6.  **Constraint Handling under Load:** Increasing student groups/constraints can lead to increased execution time and conflicts.

### Suggested Solutions
*   **Service-Based Decentralized Architecture:** For scalability, interoperability, and easier VMS integration.
*   **Genetic Algorithm as Core Optimizer:** To optimize schedules and satisfy constraints.
*   **Modular System Components:** For maintainability and reusability.
*   **RESTful Web Services and JSON:** For seamless communication and integration.
*   **Automated Conflict Resolution:** To address soft constraint violations.
*   **Future Enhancements:** Parallel GA, customized constraints, room allocation, and partitioning processes.

### Key Concepts Explained:
*   **Vendor Management System (VMS):** Software for managing vendors and administrative tasks (e.g., student registration).
*   **Service-Oriented Architecture (SOA):** Architectural style for distributed systems, promoting loose coupling and reusability.
*   **Decentralized Architecture:** Distributed system design for enhanced scalability and fault tolerance.
*   **RESTful Web Services (REST):** Architectural style for networked applications using HTTP.
*   **JSON (JavaScript Object Notation):** Lightweight data-interchange format.
*   **NP-Hard Problem:** Computationally difficult problems where solutions grow exponentially with problem size.
*   **Hard vs. Soft Constraints (Timetabling):** Mandatory rules vs. desirable conditions for timetables.




## 4. Paper Analysis: Synchronized timetables for bus rapid transit networks in small and large cities

### Paper Title
**Synchronized timetables for bus rapid transit networks in small and large cities**

### Year
**2021**

### Problem Domain
The problem addresses **Bus Line Timetable Setting** within public transportation, focusing on **synchronization**. The objective is to set timetables for a bus transit network with **maximum synchronization** (to minimize passenger transfer waiting times) and a **minimum number of required fleet size** (to minimize company costs). The problem is formally modeled as a **bi-objective Mixed-Integer Nonlinear Programming (MINLP)** problem.

### GA Variant
For the large-scale network application (Tehran Bus Rapid Transit (BRT) network), two variants of evolutionary algorithms were employed:
1.  **Genetic Algorithm (GA):** Used to solve the converted single-objective problem (using the Weighted Sum Method).
2.  **Non-dominated Sorting Genetic Algorithm II (NSGA-II):** Used to obtain the **Pareto optimal solutions** for the original bi-objective problem.

### Encoding Method
The GA uses a **chromosome** to represent the timetable for all lines and time periods. The chromosome is a vector of variables for all lines and time periods, and its configuration for each line in a period consists of two parts:
1.  **First Departure Time ($x_t^l$):** The interval between the beginning of the period and the first departure on line $l$ in that period.
2.  **Headway ($H_t^l$):** The planned headway for line $l$ in that period.

### Operators Used
The paper explicitly states the use of the **Genetic Algorithm** and **NSGA-II** framework. However, the specific genetic operators used (selection, crossover, and mutation) **are not explicitly detailed** in the text excerpts.

### Limitations
1.  **Computational Complexity (NP-hard):** The basic model, focused on maximizing simultaneous arrivals, is an **NP-hard problem**.
2.  **Large Number of Variables:** The problem's dimensions are vast. The number of integer variables for simultaneous arrivals ($y_{mnqtp}^{lk}$) is proportional to $T^2 \times C \times L^2 \times D^2$ (where $T$ is periods, $C$ is transfer stops, $L$ is lines, and $D$ is average departures), resulting in a **very large number** of variables in real-world transit networks, making efficient implementation using classic methods controversial.

### Suggested Solutions
1.  **Incorporate Stochastic Nature:** Future studies should incorporate the **stochastic nature** of key parameters into the model, such as average dwelling time at stops, average travel time between consecutive stops, and average round-trip time of lines.
2.  **Expert Decision on Parameters:** Parameters associated with the level of service, such as maximum headways and the maximum allowable time window ($\delta$) for synchronized arrivals, require a **thorough discussion and decision-making by transportation experts**.

### Key Concepts Explained:
* **Synchronization in Timetabling:** The coordination of departure and arrival times of different transport lines at common transfer points to minimize passenger waiting time during transfers, which directly improves system utility and attractiveness. 

[Image of public transport synchronization diagram]

* **Bi-objective Optimization:** An optimization problem with two competing objective functions to be minimized or maximized simultaneously. In this case, maximizing synchronization (user benefit) and minimizing fleet size (company cost).
* **Pareto Optimal Solutions (Pareto Front):** A set of solutions in bi-objective optimization where no objective can be improved without sacrificing the quality of another objective. NSGA-II is designed to find this set.
* **Headway ($H_t^l$):** The time interval between two consecutive vehicles (buses or trains) on the same line.
* **Mixed-Integer Nonlinear Programming (MINLP):** A mathematical optimization model where some variables are continuous and others are restricted to be integers, and the objective function or constraints contain nonlinear terms.
