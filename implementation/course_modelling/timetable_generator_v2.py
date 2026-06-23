import copy
import math
import random
from abc import ABC, abstractmethod


class Constraint(ABC):
    def __init__(self, name, weight=1.0):
        self.name = name
        self.weight = weight

    @abstractmethod
    def check(self, timetable, problem):
        pass


class HardConstraint(Constraint):
    def __init__(self, name):
        super().__init__(name, weight=float("inf"))


class SoftConstraint(Constraint):
    def __init__(self, name, weight=1.0):
        super().__init__(name, weight)


class Timetable:
    def __init__(self, num_courses, num_timeslots, num_rooms):
        self.num_courses = num_courses
        self.num_timeslots = num_timeslots
        self.num_rooms = num_rooms
        # Chromosome: list of (timeslot, room) for each course
        self.genes = [
            (random.randint(0, num_timeslots - 1), random.randint(0, num_rooms - 1)) for _ in range(num_courses)
        ]
        self.fitness = None
        self.hard_violations = 0
        self.soft_violations = 0

    def copy(self):
        new_tt = Timetable(self.num_courses, self.num_timeslots, self.num_rooms)
        new_tt.genes = copy.deepcopy(self.genes)
        new_tt.fitness = self.fitness
        new_tt.hard_violations = self.hard_violations
        new_tt.soft_violations = self.soft_violations
        return new_tt


class TimetableProblem:
    def __init__(self, courses, students_per_course, conflict_matrix, rooms, num_timeslots):
        self.courses = courses  # List of course info
        self.students_per_course = students_per_course  # dict: course_id -> count
        self.conflict_matrix = conflict_matrix  # 2D array
        self.rooms = rooms  # List of room info
        self.num_timeslots = num_timeslots
        self.hard_constraints = []
        self.soft_constraints = []
        self.num_courses = len(courses)

    def add_hard_constraint(self, constraint):
        self.hard_constraints.append(constraint)

    def add_soft_constraint(self, constraint):
        self.soft_constraints.append(constraint)

    def evaluate(self, timetable):
        hard_violations = 0
        for hc in self.hard_constraints:
            hard_violations += hc.check(timetable, self)

        soft_violations = 0
        for sc in self.soft_constraints:
            soft_violations += sc.check(timetable, self) * sc.weight

        timetable.hard_violations = hard_violations
        timetable.soft_violations = soft_violations
        # Fitness: lower is better. Hard violations are heavily penalized.
        timetable.fitness = (hard_violations * 1000000) + soft_violations
        return timetable.fitness


# --- Concrete Constraints ---


class NoStudentConflict(HardConstraint):
    def __init__(self):
        super().__init__("No student attends two courses at same time")

    def check(self, timetable, problem):
        violations = 0
        for i in range(problem.num_courses):
            for j in range(i + 1, problem.num_courses):
                if problem.conflict_matrix[i][j]:
                    if timetable.genes[i][0] == timetable.genes[j][0]:
                        violations += 1
        return violations


class RoomCapacity(HardConstraint):
    def __init__(self):
        super().__init__("Room capacity must be sufficient")

    def check(self, timetable, problem):
        violations = 0
        for i in range(problem.num_courses):
            room_idx = timetable.genes[i][1]
            course_id = problem.courses[i]["id"]
            if problem.rooms[room_idx]["capacity"] < problem.students_per_course[course_id]:
                violations += 1
        return violations


class RoomFeatures(HardConstraint):
    def __init__(self):
        super().__init__("Room must have required features")

    def check(self, timetable, problem):
        violations = 0
        for i in range(problem.num_courses):
            room_idx = timetable.genes[i][1]
            required = problem.courses[i].get("required_features", [])
            available = problem.rooms[room_idx].get("features", [])
            if not all(feat in available for feat in required):
                violations += 1
        return violations


class OneCoursePerRoom(HardConstraint):
    def __init__(self):
        super().__init__("No two courses in same room at same time")

    def check(self, timetable, problem):
        violations = 0
        occupied = {}  # (timeslot, room) -> course_idx
        for i in range(problem.num_courses):
            key = timetable.genes[i]
            if key in occupied:
                violations += 1
            else:
                occupied[key] = i
        return violations


class MaxTwoExamsPerDay(SoftConstraint):
    def __init__(self, weight=10.0, periods_per_day=5):
        super().__init__("Students should have at most 2 exams per day", weight)
        self.periods_per_day = periods_per_day

    def check(self, timetable, problem):
        violations = 0
        for i in range(problem.num_courses):
            for j in range(i + 1, problem.num_courses):
                if problem.conflict_matrix[i][j]:
                    day_i = timetable.genes[i][0] // self.periods_per_day
                    day_j = timetable.genes[j][0] // self.periods_per_day
                    if day_i == day_j:
                        violations += 1
        return violations


class NoConsecutiveExams(SoftConstraint):
    def __init__(self, weight=5.0):
        super().__init__("Students should not have consecutive exams", weight)

    def check(self, timetable, problem):
        violations = 0
        for i in range(problem.num_courses):
            for j in range(i + 1, problem.num_courses):
                if problem.conflict_matrix[i][j]:
                    ts1 = timetable.genes[i][0]
                    ts2 = timetable.genes[j][0]
                    if abs(ts1 - ts2) == 1:
                        violations += 1
        return violations


# --- GA Implementation ---


class GeneticAlgorithm:
    def __init__(self, problem, pop_size=100, mutation_rate=0.05, crossover_rate=0.8, elitism=True):
        self.problem = problem
        self.pop_size = pop_size
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.elitism = elitism
        self.population = []

    def initialize(self):
        self.population = [
            Timetable(self.problem.num_courses, self.problem.num_timeslots, len(self.problem.rooms))
            for _ in range(self.pop_size)
        ]
        for tt in self.population:
            self.problem.evaluate(tt)

    def select(self):
        tournament_size = 5
        competitors = random.sample(self.population, tournament_size)
        return min(competitors, key=lambda x: x.fitness)

    def crossover(self, parent1, parent2):
        if random.random() > self.crossover_rate:
            return parent1.copy(), parent2.copy()

        child1 = parent1.copy()
        child2 = parent2.copy()
        cp = random.randint(1, self.problem.num_courses - 1)
        child1.genes[cp:], child2.genes[cp:] = parent2.genes[cp:], parent1.genes[cp:]
        return child1, child2

    def mutate(self, timetable):
        for i in range(self.problem.num_courses):
            if random.random() < self.mutation_rate:
                if random.random() < 0.5:
                    timetable.genes[i] = (random.randint(0, self.problem.num_timeslots - 1), timetable.genes[i][1])
                else:
                    timetable.genes[i] = (timetable.genes[i][0], random.randint(0, len(self.problem.rooms) - 1))

    def run(self, generations=100, local_search_rate=0.1):
        self.initialize()
        ls = LocalSearch(self.problem)

        for gen in range(generations):
            new_pop = []
            if self.elitism:
                best = min(self.population, key=lambda x: x.fitness)
                new_pop.append(best.copy())

            while len(new_pop) < self.pop_size:
                p1 = self.select()
                p2 = self.select()
                c1, c2 = self.crossover(p1, p2)
                self.mutate(c1)
                self.mutate(c2)

                if random.random() < local_search_rate:
                    c1 = ls.hill_climbing(c1, iterations=5)
                if random.random() < local_search_rate:
                    c2 = ls.hill_climbing(c2, iterations=5)

                self.problem.evaluate(c1)
                self.problem.evaluate(c2)
                new_pop.append(c1)
                new_pop.append(c2)

            self.population = new_pop[: self.pop_size]
            best = min(self.population, key=lambda x: x.fitness)
            if gen % 10 == 0:
                print(
                    f"Gen {gen}: Best Fitness = {best.fitness} (Hard: {best.hard_violations}, Soft: {best.soft_violations})"
                )

            if best.fitness == 0:
                print(f"Optimal solution found at Gen {gen}")
                break

        return min(self.population, key=lambda x: x.fitness)


# --- Local Search ---


class LocalSearch:
    def __init__(self, problem):
        self.problem = problem

    def get_neighbors(self, timetable, num_neighbors=20):
        neighbors = []
        for _ in range(num_neighbors):
            neighbor = timetable.copy()
            strategy = random.random()

            if strategy < 0.4:
                # 1. Random move: Change one course's timeslot or room
                idx = random.randint(0, self.problem.num_courses - 1)
                if random.random() < 0.5:
                    neighbor.genes[idx] = (random.randint(0, self.problem.num_timeslots - 1), neighbor.genes[idx][1])
                else:
                    neighbor.genes[idx] = (neighbor.genes[idx][0], random.randint(0, len(self.problem.rooms) - 1))
            elif strategy < 0.7:
                # 2. Swap: Swap timeslots of two random courses
                i, j = random.sample(range(self.problem.num_courses), 2)
                ts_i, r_i = neighbor.genes[i]
                ts_j, r_j = neighbor.genes[j]
                neighbor.genes[i] = (ts_j, r_i)
                neighbor.genes[j] = (ts_i, r_j)
            else:
                # 3. Targeted move: Change both TS and Room
                idx = random.randint(0, self.problem.num_courses - 1)
                neighbor.genes[idx] = (
                    random.randint(0, self.problem.num_timeslots - 1),
                    random.randint(0, len(self.problem.rooms) - 1),
                )

            self.problem.evaluate(neighbor)
            neighbors.append(neighbor)
        return neighbors

    def hill_climbing(self, timetable, iterations=100):
        current = timetable
        for _ in range(iterations):
            neighbors = self.get_neighbors(current, num_neighbors=5)
            best_neighbor = min(neighbors, key=lambda x: x.fitness)
            if best_neighbor.fitness < current.fitness:
                current = best_neighbor
        return current

    def simulated_annealing(self, timetable, initial_temp=100.0, cooling_rate=0.95, iterations=1000):
        current = timetable
        best = current
        temp = initial_temp

        for i in range(iterations):
            neighbors = self.get_neighbors(current, num_neighbors=1)
            neighbor = neighbors[0]

            delta = neighbor.fitness - current.fitness
            if delta < 0 or random.random() < math.exp(-delta / temp if temp > 0 else -float("inf")):
                current = neighbor
                if current.fitness < best.fitness:
                    best = current

            temp *= cooling_rate
            if temp < 0.01:
                break
        return best

    def tabu_search(self, timetable, tabu_size=10, iterations=100):
        current = timetable
        best = current
        tabu_list = []

        for _ in range(iterations):
            neighbors = self.get_neighbors(current, num_neighbors=20)
            non_tabu_neighbors = [n for n in neighbors if tuple(n.genes) not in tabu_list]

            if not non_tabu_neighbors:
                non_tabu_neighbors = neighbors

            current = min(non_tabu_neighbors, key=lambda x: x.fitness)
            if current.fitness < best.fitness:
                best = current

            tabu_list.append(tuple(current.genes))
            if len(tabu_list) > tabu_size:
                tabu_list.pop(0)
        return best


# --- Data Parsers ---


def parse_toronto_data(crs_file, stu_file):
    courses = []
    with open(crs_file, "r") as f:
        for line in f:
            parts = line.split()
            if parts:
                courses.append({"id": parts[0], "students": int(parts[1])})

    num_courses = len(courses)
    course_id_to_idx = {c["id"]: i for i, c in enumerate(courses)}
    conflict_matrix = [[False] * num_courses for _ in range(num_courses)]
    students_per_course = {c["id"]: c["students"] for c in courses}

    with open(stu_file, "r") as f:
        for line in f:
            enrolled = line.split()
            indices = [course_id_to_idx[eid] for eid in enrolled if eid in course_id_to_idx]
            for i in range(len(indices)):
                for j in range(i + 1, len(indices)):
                    idx1, idx2 = indices[i], indices[j]
                    conflict_matrix[idx1][idx2] = conflict_matrix[idx2][idx1] = True
    return courses, students_per_course, conflict_matrix


def parse_instance_generator_data(exm_file, stu_file):
    courses = []
    with open(exm_file, "r") as f:
        for line in f:
            parts = line.split()
            if parts:
                courses.append({"id": parts[0], "students": int(parts[1])})

    num_courses = len(courses)
    course_id_to_idx = {c["id"]: i for i, c in enumerate(courses)}
    conflict_matrix = [[False] * num_courses for _ in range(num_courses)]
    students_per_course = {c["id"]: c["students"] for c in courses}

    with open(stu_file, "r") as f:
        for line in f:
            enrolled = line.split()
            indices = [course_id_to_idx[eid] for eid in enrolled if eid in course_id_to_idx]
            for i in range(len(indices)):
                for j in range(i + 1, len(indices)):
                    idx1, idx2 = indices[i], indices[j]
                    conflict_matrix[idx1][idx2] = conflict_matrix[idx2][idx1] = True
    return courses, students_per_course, conflict_matrix


def generate_mock_rooms(num_courses, avg_students_per_course):
    num_rooms = math.ceil(num_courses / 5)
    rooms = []
    for i in range(num_rooms):
        rooms.append(
            {
                "id": f"R{i+1}",
                "capacity": random.randint(int(avg_students_per_course * 0.8), int(avg_students_per_course * 2)),
                "features": ["projector", "whiteboard"] if random.random() > 0.3 else [],
            }
        )
    return rooms


def display_timetable(timetable, problem):
    print("\n" + "=" * 60)
    print(f"{'Course ID':<15} | {'Timeslot':<10} | {'Room':<10}")
    print("-" * 60)
    for i in range(problem.num_courses):
        course_id = problem.courses[i]["id"]
        ts, room_idx = timetable.genes[i]
        room_id = problem.rooms[room_idx]["id"]
        print(f"{course_id:<15} | {ts:<10} | {room_id:<10}")
    print("=" * 60)


if __name__ == "__main__":
    # Example usage with Instance Generator data
    exm_path = "dataset/instanceGenerator/sp/sp10.exm"
    stu_path = "dataset/instanceGenerator/sp/sp10.stu"

    print(f"Parsing {exm_path}...")
    courses, students_per_course, conflict_matrix = parse_instance_generator_data(exm_path, stu_path)

    num_courses = len(courses)
    avg_students = sum(students_per_course.values()) / num_courses
    rooms = generate_mock_rooms(num_courses, avg_students)

    problem = TimetableProblem(courses, students_per_course, conflict_matrix, rooms, num_timeslots=45)
    problem.add_hard_constraint(NoStudentConflict())
    problem.add_hard_constraint(RoomCapacity())
    problem.add_hard_constraint(OneCoursePerRoom())
    problem.add_soft_constraint(MaxTwoExamsPerDay(weight=10, periods_per_day=9))
    problem.add_soft_constraint(NoConsecutiveExams(weight=5))

    print("Starting Hybrid GA...")
    ga = GeneticAlgorithm(problem, pop_size=50)
    best_tt = ga.run(generations=100, local_search_rate=0.2)

    print(f"GA Best Fitness: {best_tt.fitness} (Hard: {best_tt.hard_violations}, Soft: {best_tt.soft_violations})")

    print("Applying Advanced Local Search (Tabu Search)...")
    ls = LocalSearch(problem)
    best_tt = ls.tabu_search(best_tt, iterations=100, tabu_size=15)
    print(f"Final Fitness: {best_tt.fitness} (Hard: {best_tt.hard_violations}, Soft: {best_tt.soft_violations})")

    display_timetable(best_tt, problem)
