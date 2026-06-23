# Constraint Satisfaction Problem (CSP)

The definition of constraint satisfaction problem is:
![Definition|500](./images/defn.png)

A **Constraint Satisfaction Problem (CSP)** is a type of mathematical problem where you need to find values for a set of variables that satisfy a given set of rules or **constraints**.

---

## Example

Consider the classic **map coloring problem**:

* **Variables (V):** Each region on a map → $$V = \{\text{Region1}, \text{Region2}, \dots\}$$
* **Domains (D):** Colors each region can take → $D = \{\text{red, green, blue}\}$
* **Constraints (C):** Neighboring regions must not share the same color.

The task is to assign a color (from the domain) to each region (variable) so that **no constraint is violated**.

---

## **Key Properties of CSPs**

1. **Finite search space** – The domains are usually finite, so theoretically, all possibilities can be checked.
2. **Solution = variable assignment** – A valid assignment gives each variable a value from its domain such that all constraints are satisfied.
3. **Possibility of multiple or no solutions** – Some CSPs have many valid solutions, while others might have none.

---

## **Real-World Examples**

* **Scheduling:** Assigning time slots to classes or jobs so that no conflicts occur.
* **Sudoku:** Filling the grid where each number 1–9 appears exactly once in each row, column, and subgrid.
* **Resource allocation:** Assigning tasks to workers or machines while respecting capacity limits.

