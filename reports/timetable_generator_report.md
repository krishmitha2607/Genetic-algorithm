# Timetable Generator Report

## Executive Summary

This report provides a comprehensive overview of the exam timetabling generator system located in the `dataset` folder. The system consists of benchmark datasets from the University of Toronto and a Windows-based instance generator tool for creating custom exam scheduling problems. The timetable generator solves the **Examination Timetabling Problem**, which is a constraint satisfaction problem (CSP) that aims to schedule exams for courses while satisfying hard and soft constraints.

---

## Table of Contents

1. [Overview](#overview)
2. [Dataset Structure](#dataset-structure)
3. [Data Format Specifications](#data-format-specifications)
4. [How the Timetable Generator Works](#how-the-timetable-generator-works)
5. [Implementation Approach](#implementation-approach)
6. [Genetic Algorithm Solution](#genetic-algorithm-solution)
7. [Constraints](#constraints)
8. [Usage Guide](#usage-guide)

---

## Overview

The timetable generator is designed to solve the **Examination Timetabling Problem**, where:
- **Variables**: Each course/exam that needs to be scheduled
- **Domain**: Available timeslots (days × periods) and rooms
- **Constraints**: Rules that must be satisfied (hard constraints) or optimized (soft constraints)

The problem is NP-hard, making it computationally expensive to find optimal solutions for large instances. Therefore, metaheuristic approaches like **Genetic Algorithms (GA)** are commonly used.

---

## Dataset Structure

The `dataset` folder contains two main components:

### 1. Toronto Benchmark Dataset (`dataset/toronto/`)

This folder contains **real-world exam scheduling data** from various universities, used as standard benchmarks in timetabling research.

**File Naming Convention:**
- Format: `{institution}-{semester}-{year}`
- Examples: `car-f-92` (Carleton University, Fall 1992), `yor-f-83` (York University, Fall 1983)

**Files per instance:**
- **`.crs` files**: Course enrollment data
- **`.stu` files**: Student enrollment data

#### Example Instances:
- `car-f-92` - Carleton University (544 courses, ~18,000 students)
- `car-s-91` - Carleton University Spring
- `ear-f-83` - Earl Haig (smaller instance)
- `hec-s-92` - University of Montreal (HEC)
- `kfu-s-93` - King Fahd University
- `lse-f-91` - London School of Economics
- `pur-s-93` - Purdue University (largest: 2,419 courses)
- `rye-s-93` - Ryerson University
- `sta-f-83` - St Andrews
- `tre-s-92` - Trent University
- `uta-s-92` - University of Toronto (Scarborough)
- `ute-s-92` - University of Toronto (Engineering)
- `yor-f-83` - York University

### 2. Instance Generator (`dataset/instanceGenerator/`)

A Windows executable tool that generates synthetic exam timetabling problem instances.

**Contents:**
- `instanceGenerator.exe` - Windows executable for generating instances
- `ReadMe.txt` - Instructions for running the generator
- `newbenchmark.xls` - Spreadsheet with benchmark configurations
- `lp/` - Large problem instances (5-45 exams)
- `sp/` - Small problem instances (5-45 exams)

**Generated Files:**
- **`.exm`** - Exam data files
- **`.stu`** - Student enrollment files
- **`.res`** - Result files (usually 2 bytes, likely empty/placeholder)

---

## Data Format Specifications

### 1. Course File Format (`.crs`)

The `.crs` file contains the **number of students enrolled in each course**.

**Format:**
```
<course_id> <number_of_students>
```

**Example** (`car-f-92.crs`):
```
0001 280
0002 100
0003 64
0004 73
0005 73
...
```

**Interpretation:**
- Course `0001` has **280 students**
- Course `0002` has **100 students**
- Course `0003` has **64 students**

**Total:** The file contains one line per course, with 544 courses in `car-f-92.crs`.

---

### 2. Student Enrollment File Format (`.stu`)

The `.stu` file defines **which courses each student is enrolled in**.

**Format:**
```
<course_id_1> <course_id_2> ... <course_id_n>
```

Each line represents **one student** and lists all the course IDs they are enrolled in.

**Example** (`car-f-92.stu`, first 10 lines):
```
0170 
0156 
0281 
0006 
0154 0156 
0383 
0534 0535 0536 
0275 
0091 0160 0164 
0008
```

**Interpretation:**
- **Student 1** is enrolled in course `0170` only
- **Student 2** is enrolled in course `0156` only
- **Student 5** is enrolled in courses `0154` and `0156`
- **Student 7** is enrolled in courses `0534`, `0535`, and `0536`

**Conflict Detection:**
If two courses appear on the **same line** (same student), they **conflict** and **cannot be scheduled at the same time**.

---

### 3. Exam Data File Format (`.exm`)

The `.exm` file contains **exam-specific information**.

**Format:**
```
<exam_id> <number_of_students>
```

**Example** (`lp10.exm`, first 10 lines):
```
1 16
2 36
3 58
4 49
5 45
6 48
7 48
8 58
9 51
10 38
```

**Interpretation:**
- Exam `1` has **16 students**
- Exam `2` has **36 students**
- Exam `3` has **58 students**

This is similar to the `.crs` format but used in the generated instances.

---

## How the Timetable Generator Works

### Problem Definition

The exam timetabling problem involves:

1. **Input:**
   - A set of exams/courses
   - Student enrollments (which students take which courses)
   - Number of available timeslots
   - Room capacities and features

2. **Output:**
   - An assignment of each exam to a specific timeslot
   - An assignment of each exam to a specific room
   - The schedule must satisfy all hard constraints
   - The schedule should minimize soft constraint violations

### Conflict Matrix

A **conflict matrix** is constructed from the student enrollment data:

- **Matrix[i][j] = True** if courses `i` and `j` share at least one student
- **Matrix[i][j] = False** otherwise

This matrix is used to quickly check if two courses conflict (cannot be scheduled at the same time).

**Example:**
```python
def make_conflict_matrix():
    matrix = [[False] * N_COURSES for _ in range(N_COURSES)]
    
    for student, courses in STUDENT_ENROLLMENTS.items():
        for i in range(len(courses)):
            for j in range(i + 1, len(courses)):
                course1 = courses[i]
                course2 = courses[j]
                idx1 = int(course1[1:]) - 1
                idx2 = int(course2[1:]) - 1
                matrix[idx1][idx2] = True
                matrix[idx2][idx1] = True
    
    return matrix
```

---

## Implementation Approach

The timetabling problem is solved using a **Genetic Algorithm (GA)**, a metaheuristic optimization technique inspired by natural evolution.

### Chromosome Representation

A **chromosome** represents a complete timetable solution:

**Format:** `[timeslot_for_course_0, timeslot_for_course_1, ..., timeslot_for_course_n]`

**Example:**
```python
[5, 12, 8, 30, 15, 22, 18, 35, 40, 3, 25, 44]
# C1  C2  C3  C4  C5  C6  C7  C8  C9 C10 C11 C12
```

**Interpretation:**
- Course 1 (C1) is scheduled at timeslot 5
- Course 2 (C2) is scheduled at timeslot 12
- Course 3 (C3) is scheduled at timeslot 8
- And so on...

### Room Assignment

Each chromosome also has an associated **room assignment list**:

**Format:** `[room_for_course_0, room_for_course_1, ..., room_for_course_n]`

**Example:**
```python
["R1", "R4", "R3", "R2", "R6", "R5", "R4", "R3", "R1", "R6", "R4", "R1"]
```

**Room Selection Logic:**
```python
def assign_rooms():
    room_assignment = []
    
    for course_idx in range(N_COURSES):
        course = COURSES[course_idx]
        suitable_rooms = []
        
        for room in ROOMS:
            # Check if room has all required features
            has_features = all(feat in room["features"] 
                             for feat in course["required_features"])
            # Check if room is big enough
            has_capacity = room["capacity"] >= STUDENTS_PER_COURSE[course["id"]]
            
            if has_features and has_capacity:
                suitable_rooms.append(room["id"])
        
        # Pick a random suitable room
        if suitable_rooms:
            room_assignment.append(random.choice(suitable_rooms))
    
    return room_assignment
```

---

## Genetic Algorithm Solution

### Algorithm Overview

```mermaid
graph TD
    A[Generate Initial Population] --> B[Assign Rooms to Chromosomes]
    B --> C[Repair Solutions - Fix Hard Constraints]
    C --> D[Calculate Fitness - Count Soft Violations]
    D --> E{Stopping Criteria Met?}
    E -->|No| F[Selection - Tournament]
    F --> G[Crossover - Single Point]
    G --> H[Mutation - Random Gene Change]
    H --> I[Repair Offspring]
    I --> J[Local Search - Swap Optimization]
    J --> K[Replace Population]
    K --> D
    E -->|Yes| L[Return Best Solution]
```

### GA Parameters

```python
POP_SIZE = 100              # Population size
MAX_GENERATIONS = 1000      # Maximum number of generations
CROSSOVER_RATE = 0.8        # Probability of crossover
MUTATION_RATE = 0.04        # Probability of mutation
TOURNAMENT_SIZE = 5         # Number of individuals in tournament
```

### Key Operations

#### 1. **Initialization**
```python
def gen_rand_chromo():
    chromo = []
    for _ in range(N_COURSES):
        chromo.append(random.randint(0, TOTAL_TIMESLOTS - 1))
    return chromo

def gen_rand_pop(pop_size=POP_SIZE):
    pop = []
    for _ in range(pop_size):
        chromo = gen_rand_chromo()
        pop.append(chromo)
    return pop
```

#### 2. **Repair Mechanism**

The repair function fixes hard constraint violations:

```python
def repair(chromo, room_assignment):
    max_attempts = 100
    
    for attempt in range(max_attempts):
        violations = check_hard_constraints(chromo, room_assignment)
        
        if violations == 0:
            break
        
        # Randomly change a problematic course
        problem_course = random.randint(0, N_COURSES - 1)
        chromo[problem_course] = gen_rand_gene()
        
        # Try a new suitable room
        course = COURSES[problem_course]
        suitable_rooms = find_suitable_rooms(course)
        
        if suitable_rooms:
            room_assignment[problem_course] = random.choice(suitable_rooms)
```

#### 3. **Fitness Calculation**

Fitness = **number of soft constraint violations** (lower is better)

```python
def calc_fitness(chromo):
    violations = 0
    
    for student, course_ids in STUDENT_ENROLLMENTS.items():
        # Build student schedule
        schedule = build_student_schedule(student, course_ids, chromo)
        
        # SOFT 1: Student should attend only 1 course per day
        violations += count_multiple_courses_per_day(schedule)
        
        # SOFT 2: Student shouldn't attend 3+ consecutive courses
        violations += count_three_consecutive(schedule)
        
        # SOFT 3: Avoid scheduling in last period
        violations += count_last_period_courses(schedule)
    
    return violations
```

#### 4. **Selection (Tournament)**

```python
def tournament_select(population, fitness_scores):
    tournament = random.sample(range(len(population)), TOURNAMENT_SIZE)
    best_idx = min(tournament, key=lambda i: fitness_scores[i])
    return population[best_idx]
```

#### 5. **Crossover (Single-Point)**

```python
def crossover(parent1, parent2):
    if random.random() > CROSSOVER_RATE:
        return parent1[:], parent2[:]
    
    point = random.randint(1, N_COURSES - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2
```

#### 6. **Mutation**

```python
def mutate(chromo):
    if random.random() < MUTATION_RATE:
        idx = random.randint(0, N_COURSES - 1)
        chromo[idx] = gen_rand_gene()
```

#### 7. **Local Search (Hill Climbing)**

```python
def local_search(chromo, room_assignment):
    best_chromo = chromo[:]
    best_fitness = calc_fitness(best_chromo)
    
    for _ in range(50):  # Try 50 swaps
        neighbor = best_chromo[:]
        i, j = random.sample(range(N_COURSES), 2)
        neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
        
        fitness = calc_fitness(neighbor)
        if fitness < best_fitness:
            best_chromo = neighbor
            best_fitness = fitness
    
    return best_chromo
```

---

## Constraints

### Hard Constraints (Must be satisfied)

1. **No student conflict** - A student cannot attend two exams at the same time
2. **Room features** - The assigned room must have all required features for the course
3. **Room capacity** - The assigned room must have sufficient capacity for all enrolled students
4. **Room availability** - No two courses can use the same room at the same time

**Violation Check:**
```python
def check_hard_constraints(chromo, room_assignment):
    violations = 0
    
    # HC1: No student attends two courses at same time
    for i in range(N_COURSES):
        for j in range(i + 1, N_COURSES):
            if CONFLICT_MATRIX[i][j]:
                if chromo[i] == chromo[j]:
                    violations += 1
    
    # HC2 & HC3: Room features and capacity
    for course_idx in range(N_COURSES):
        course = COURSES[course_idx]
        room = get_room(room_assignment[course_idx])
        
        if not has_required_features(room, course):
            violations += 1
        
        if room["capacity"] < STUDENTS_PER_COURSE[course["id"]]:
            violations += 1
    
    # HC4: No two courses in same room at same time
    for i in range(N_COURSES):
        for j in range(i + 1, N_COURSES):
            if (chromo[i] == chromo[j] and 
                room_assignment[i] == room_assignment[j]):
                violations += 1
    
    return violations
```

### Soft Constraints (Should be minimized)

1. **One course per day** - Students should attend at most 1 course per day
2. **No consecutive courses** - Students should not attend 3 or more consecutive courses
3. **Avoid last period** - Avoid scheduling courses in the last period of the day

These are counted as violations in the fitness function.

---

## Usage Guide

### Using the Toronto Benchmark Dataset

1. **Choose a benchmark instance** (e.g., `car-f-92`)
2. **Read the `.crs` file** to get course enrollments
3. **Read the `.stu` file** to get student enrollments
4. **Build the conflict matrix** from student enrollments
5. **Run your timetabling algorithm** (e.g., GA)
6. **Evaluate the solution** against hard and soft constraints

### Using the Instance Generator

> [!WARNING]
> The instance generator is a **Windows executable** (`instanceGenerator.exe`)

**Steps:**
1. Run `instanceGenerator.exe` on a Windows machine
2. Follow the on-screen instructions to configure:
   - Number of exams
   - Number of students
   - Number of periods
   - Density (how many courses each student takes)
3. The tool generates:
   - `.stu` file (student enrollments)
   - `.exm` file (exam data)

**Folder Organization:**
- `lp/` - Large problem instances (more students per exam)
- `sp/` - Small problem instances (fewer students per exam)

**Naming Convention:**
- `lp10` - Large problem with 10 exams
- `sp20` - Small problem with 20 exams

---

## Conclusion

The timetable generator system provides:
1. **Real-world benchmark datasets** from universities for testing and evaluation
2. **A synthetic instance generator** for creating custom problem instances
3. **A genetic algorithm implementation** that solves the exam timetabling problem by:
   - Representing solutions as chromosomes (timeslot assignments)
   - Using repair mechanisms to maintain feasibility
   - Optimizing soft constraints through evolutionary operations
   - Applying local search for refinement

The problem is formulated as a **Constraint Satisfaction Problem (CSP)** where the goal is to find a timetable that satisfies all hard constraints while minimizing soft constraint violations. The GA approach provides a robust, flexible solution that can handle large-scale problem instances effectively.

---

## Key Takeaways

| Aspect | Description |
|--------|-------------|
| **Problem Type** | Constraint Satisfaction Problem (CSP) / Optimization |
| **Complexity** | NP-hard |
| **Solution Method** | Genetic Algorithm with Repair |
| **Chromosome** | Array of timeslot assignments |
| **Fitness** | Number of soft constraint violations |
| **Data Sources** | Toronto benchmarks + Instance generator |
| **File Formats** | `.crs` (courses), `.stu` (students), `.exm` (exams) |
| **Key Challenge** | Balancing feasibility (hard constraints) and quality (soft constraints) |

---

*Report generated for the Timetable Generator project located at `/home/krish/Dev/notes/genetic_algorithms/dataset`*
