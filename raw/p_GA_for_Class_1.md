---
id: p_GA_for_Class_1
aliases: []
tags: []
source:
  - - ./../assets/GA_for_Class_1.pdf
---


Keywords: course scheduling system, accuracy, running speed, computer algorithm

# 1. Intro

Common course schedulers use:
- Hill climbing algo
- tabu search algo
- ant colony algo
- simulated annealing algo

> [!GOAL]
> Create an efficient method for creating schedules

Common constraints:
1. Two or more teachers cant be assigned a class in the same classroom at a time.
2. Teachers should have multiple classes on the same day, and these classrooms should be in the *same area*


This algorithm was created under the `three-tier architecture` based on the `B/S mode`.

Main functions:
- Basic Management
- Information management of course programmes
- Scheduling management
- Printing schedules
- System management




# 2. Conditional Constraints

## Definition

The definition of [[contraint_satisfaction_problem]] is:
![Definition|500](./../images/defn.png)



## Scheduling problems

Two types of constraints:
1. `Hard Constraints`
2. `Soft Constraints`


### Hard Constraint

A constraint that cant be violated.

When a hard constraint in conflict, conflict should be rearranged or removed, including restrictions on various resources

Examples:
- H1: Two different courses can't be assigned in the same class simultaneously.
- H2: Each course must be assigned to a time period and a class


### Soft Constraint

These are user preference, such as teachers' preference for a class time and class location.

Examples:
- S1: In basic education, the distribution of courses is required to be as uniform as possible (for example, all subjects are covered in daily courses), but in higher education, courses are required to be as concentrated as possible.
- S2: All courses in any one course should be assigned to the same classroom. If this is not possible, then the number of occupied classrooms should be as small as possible


## Other algorithms

### Hill climbing algorithm

It is a `heuristic local optimisation method`.

- Improvement on *depth-first search algorithm*
- Uses `feedback Information` to help generate solution decisions

It works by comparing the current node value with the neighbour node vaules
- If current node is larger than neighbours -> local optimal solution.
- Else the larger node is set as the current node.

So it finds the local optimal solution or even the global solution


### Ant colony algorithm

Ants always find the shortest route between the nest and the food.

This method relies on the postive feedback to get a better solution


### Simulated annealing (SA)

<!-- TODO: Research on this-->

---

### Comparison
![ Comparison of algorithms ](./../images/comparison.png)



---


# Genetic Algorithm

Genetic algorithm can automatically adjust and optimise the search direction and automatically obtain the data.

Has good `parallel execution` and `automatic search` capabilities.

Find the optimal solution by determining the fitness function and genetic factors

In the case the algorithm cannot limit the convergence of the function, the method of **optimising the probability** is adopted, and the efficiency is improved with **parallel search**


## Mathematical model

![Math model|500](./../images/math_model.png)



## Operational flow

1. Select an appropriate method to encode the system parameters.
2. Convert the realatively optimised solution set into a chromosome.
3. Determine the *initial population* and `adaptation function`.
4. Genetically manipulate the design system.
5. Set the parameters like size of group and *probability of genetic manipulation*
6. Check termination params


![Operational flow](./../images/op_flow.png)




