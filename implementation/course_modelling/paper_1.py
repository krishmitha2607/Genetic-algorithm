import random
from pprint import pprint

# ============================================
# DATASET
# ============================================
N_COURSES = 12
N_STUDENTS = 50
N_ROOMS = 6
N_DAYS = 5
N_PERIODS = 9
TOTAL_TIMESLOTS = N_DAYS * N_PERIODS  # 45

ROOMS = [
    {"id": "R1", "capacity": 30, "features": ["projector", "whiteboard"]},
    {"id": "R2", "capacity": 25, "features": ["projector", "whiteboard", "audio_system"]},
    {"id": "R3", "capacity": 40, "features": ["projector", "whiteboard"]},
    {"id": "R4", "capacity": 20, "features": ["computer_lab", "projector"]},
    {"id": "R5", "capacity": 15, "features": ["lab_equipment", "whiteboard"]},
    {"id": "R6", "capacity": 35, "features": ["projector", "whiteboard", "video_conference", "audio_system"]},
]

COURSES = [
    {"id": "C1", "name": "Data Structures", "required_features": ["projector", "whiteboard"]},
    {"id": "C2", "name": "Database Systems", "required_features": ["computer_lab", "projector"]},
    {"id": "C3", "name": "Operating Systems", "required_features": ["projector", "whiteboard"]},
    {"id": "C4", "name": "Computer Networks", "required_features": ["projector", "whiteboard"]},
    {"id": "C5", "name": "Software Engineering", "required_features": ["projector", "whiteboard", "audio_system"]},
    {"id": "C6", "name": "Physics Lab", "required_features": ["lab_equipment", "whiteboard"]},
    {"id": "C7", "name": "Web Technologies", "required_features": ["computer_lab", "projector"]},
    {"id": "C8", "name": "Machine Learning", "required_features": ["projector", "whiteboard"]},
    {"id": "C9", "name": "Algorithms", "required_features": ["projector", "whiteboard"]},
    {
        "id": "C10",
        "name": "Artificial Intelligence",
        "required_features": ["projector", "whiteboard", "video_conference"],
    },
    {"id": "C11", "name": "Mobile App Development", "required_features": ["computer_lab", "projector"]},
    {"id": "C12", "name": "Cybersecurity", "required_features": ["projector", "whiteboard"]},
]

STUDENT_ENROLLMENTS = {
    "S1": ["C1", "C2", "C5", "C8"],
    "S2": ["C1", "C3", "C6", "C9"],
    "S3": ["C2", "C4", "C7", "C10"],
    "S4": ["C1", "C5", "C8", "C12"],
    "S5": ["C3", "C6", "C9", "C11"],
    "S6": ["C2", "C4", "C7"],
    "S7": ["C1", "C8", "C12"],
    "S8": ["C5", "C6", "C10"],
    "S9": ["C3", "C9", "C11"],
    "S10": ["C1", "C2", "C4", "C8"],
    "S11": ["C5", "C7", "C10", "C12"],
    "S12": ["C3", "C6", "C9"],
    "S13": ["C1", "C4", "C11"],
    "S14": ["C2", "C8", "C12"],
    "S15": ["C5", "C6", "C7", "C10"],
    "S16": ["C1", "C3", "C9", "C11"],
    "S17": ["C2", "C4", "C8"],
    "S18": ["C5", "C10", "C12"],
    "S19": ["C3", "C6", "C7", "C9"],
    "S20": ["C1", "C2", "C11"],
    "S21": ["C4", "C8", "C12"],
    "S22": ["C5", "C6", "C10"],
    "S23": ["C1", "C7", "C9"],
    "S24": ["C2", "C3", "C11"],
    "S25": ["C4", "C8", "C12"],
    "S26": ["C1", "C5", "C6", "C10"],
    "S27": ["C2", "C7", "C9"],
    "S28": ["C3", "C8", "C11"],
    "S29": ["C4", "C6", "C12"],
    "S30": ["C1", "C5", "C10"],
    "S31": ["C2", "C7", "C9", "C11"],
    "S32": ["C3", "C4", "C8"],
    "S33": ["C5", "C6", "C12"],
    "S34": ["C1", "C10"],
    "S35": ["C2", "C7", "C9"],
    "S36": ["C3", "C4", "C11"],
    "S37": ["C5", "C8", "C12"],
    "S38": ["C1", "C6", "C10"],
    "S39": ["C2", "C7", "C9"],
    "S40": ["C3", "C4", "C8", "C11"],
    "S41": ["C5", "C6", "C12"],
    "S42": ["C1", "C10"],
    "S43": ["C2", "C7", "C9"],
    "S44": ["C3", "C8", "C11"],
    "S45": ["C4", "C5", "C12"],
    "S46": ["C1", "C6", "C10"],
    "S47": ["C2", "C7", "C9"],
    "S48": ["C3", "C4", "C11"],
    "S49": ["C5", "C8", "C12"],
    "S50": ["C1", "C6", "C10"],
}

# GA parameters
POP_SIZE = 100
MAX_GENERATIONS = 10
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.04
TOURNAMENT_SIZE = 5


# conflict_matrix[i][j] = True if Course i and Course j share students
def make_conflict_matrix():
    matrix = [[False] * N_COURSES for _ in range(N_COURSES)]

    for student, courses in STUDENT_ENROLLMENTS.items():
        # For each pair of courses this student takes
        for i in range(len(courses)):
            for j in range(i + 1, len(courses)):
                course1 = courses[i]
                course2 = courses[j]

                # Convert "C1" to index 0, "C2" to index 1, etc.
                idx1 = int(course1[1:]) - 1
                idx2 = int(course2[1:]) - 1

                # Mark that these courses conflict
                matrix[idx1][idx2] = True
                matrix[idx2][idx1] = True

    return matrix


def count_students_per_course():
    counts = {}
    for course in COURSES:
        course_id = course["id"]
        counts[course_id] = 0

    for student, courses in STUDENT_ENROLLMENTS.items():
        for course_id in courses:
            counts[course_id] += 1

    return counts


CONFLICT_MATRIX = make_conflict_matrix()
STUDENTS_PER_COURSE = count_students_per_course()

print("Conflict Matrix created!")
print("Example: Do C1 and C2 conflict?", CONFLICT_MATRIX[0][1])
print("Students per course:", STUDENTS_PER_COURSE)
print()

# Example chromosome: [5, 12, 8, 30, 15, 22, 18, 35, 40, 3, 25, 44]
#                      C1  C2  C3  C4  C5  C6  C7  C8  C9 C10 C11 C12


def gen_rand_gene():
    return random.randint(0, TOTAL_TIMESLOTS - 1)


def gen_rand_chromo():
    chromo = []
    for _ in range(N_COURSES):
        chromo.append(gen_rand_gene())
    return chromo


def gen_rand_pop(pop_size=POP_SIZE):
    pop = []
    for _ in range(pop_size):
        chromo = gen_rand_chromo()
        pop.append(chromo)
    return pop


def assign_rooms():
    """
    For each course in the chromosome, assign a suitable room.
    Returns a list of room IDs, one for each course.
    """
    room_assignment = []

    for course_idx in range(N_COURSES):
        course = COURSES[course_idx]

        # Find rooms that have the required features
        suitable_rooms = []
        for room in ROOMS:
            # Check if room has all required features
            has_features = all(feat in room["features"] for feat in course["required_features"])
            # Check if room is big enough
            has_capacity = room["capacity"] >= STUDENTS_PER_COURSE[course["id"]]

            if has_features and has_capacity:
                suitable_rooms.append(room["id"])

        # Pick a random suitable room
        if suitable_rooms:
            room_assignment.append(random.choice(suitable_rooms))
        else:
            # If no suitable room, just pick any room (this is bad but we'll fix it)
            room_assignment.append(ROOMS[0]["id"])

    return room_assignment


def check_hard_constraints(chromo, room_assignment):
    """
    Returns number of violations.

    HARD CONSTRAINTS (must be satisfied):
    1. No student attends two courses at same time
    2. Room has required features
    3. Room capacity is sufficient
    4. No two courses in same room at same time
    """
    violations = 0

    # HARD Constraint 1: No student can attend two courses at the same time
    for course1_idx in range(N_COURSES):
        for course2_idx in range(course1_idx + 1, N_COURSES):
            # Do these courses share students?
            if CONFLICT_MATRIX[course1_idx][course2_idx]:
                # Are they at the same time?
                if chromo[course1_idx] == chromo[course2_idx]:
                    violations += 1

    # HARD Constraint 2 & 3: Room features and capacity
    for course_idx in range(N_COURSES):
        course = COURSES[course_idx]
        room_id = room_assignment[course_idx]
        room = next(r for r in ROOMS if r["id"] == room_id)

        # Check features
        has_features = all(feat in room["features"] for feat in course["required_features"])
        if not has_features:
            violations += 1

        # Check capacity
        if room["capacity"] < STUDENTS_PER_COURSE[course["id"]]:
            violations += 1

    # HARD Constraint 4: No two courses in the same room at the same time
    for course1_idx in range(N_COURSES):
        for course2_idx in range(course1_idx + 1, N_COURSES):

            # having same timeslot and same room
            if (
                chromo[course1_idx] == chromo[course2_idx]
                and room_assignment[course1_idx] == room_assignment[course2_idx]
            ):
                violations += 1

    return violations


def repair(chromo, room_assignment):
    max_attempts = 100

    for attempt in range(max_attempts):
        violations = check_hard_constraints(chromo, room_assignment)

        if violations == 0:
            break

        problem_course = random.randint(0, N_COURSES - 1)

        chromo[problem_course] = gen_rand_gene()

        # Try a new room
        course = COURSES[problem_course]
        suitable_rooms = []
        for room in ROOMS:
            has_features = all(feat in room["features"] for feat in course["required_features"])
            has_capacity = room["capacity"] >= STUDENTS_PER_COURSE[course["id"]]
            if has_features and has_capacity:
                suitable_rooms.append(room["id"])

        if suitable_rooms:
            room_assignment[problem_course] = random.choice(suitable_rooms)


def timeslot_to_day_period(timeslot):
    """Convert timeslot number to (day, period)"""
    day = timeslot // N_PERIODS + 1
    period = timeslot % N_PERIODS + 1
    return day, period


def calc_fitness(chromo):
    """
    Calculate fitness = number of SOFT constraint violations.

    SOFT CONSTRAINTS:
    1. Student should attend only 1 course per day
    2. Student shouldn't attend 3+ consecutive courses
    3. Avoid scheduling courses in last period
    """
    violations = 0

    for student, course_ids in STUDENT_ENROLLMENTS.items():
        # Build this student's schedule
        schedule = []
        for course_id in course_ids:
            course_idx = int(course_id[1:]) - 1  # "C1" -> index 0
            timeslot = chromo[course_idx]
            day, period = timeslot_to_day_period(timeslot)
            schedule.append((day, period, course_id))

        schedule.sort()

        # SOFT Constraint 1: Student should attend only 1 course per day
        days = [day for day, period, _ in schedule]
        unique_days = len(set(days))
        total_courses = len(days)
        violations += total_courses - unique_days

        # SOFT Constraint 2: Student shouldn't attend 3+ consecutive courses
        for i in range(len(schedule) - 2):
            day1, period1, _ = schedule[i]
            day2, period2, _ = schedule[i + 1]
            day3, period3, _ = schedule[i + 2]

            # Check if all 3 are on same day and consecutive periods
            if day1 == day2 == day3:
                if period2 == period1 + 1 and period3 == period2 + 1:
                    violations += 1

        # SOFT Constraint 3: Avoid last period (period 9)
        for day, period, _ in schedule:
            if period == N_PERIODS:
                violations += 1

    return violations


def tournament_select(population, fitness_scores):
    tournament = random.sample(range(len(population)), TOURNAMENT_SIZE)
    best_idx = min(tournament, key=lambda i: fitness_scores[i])
    return population[best_idx]


def crossover(parent1, parent2):
    if random.random() > CROSSOVER_RATE:
        # No crossover, return copies
        return parent1[:], parent2[:]

    point = random.randint(1, N_COURSES - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2


def mutate(chromo):
    if random.random() < MUTATION_RATE:
        idx = random.randint(0, N_COURSES - 1)
        chromo[idx] = gen_rand_gene()


# swap two timeslots
def local_search(chromo, room_assignment):
    best_chromo = chromo[:]
    best_fitness = calc_fitness(best_chromo)

    for _ in range(50):  # Try 50 swaps
        neighbor = best_chromo[:]
        i, j = random.sample(range(N_COURSES), 2)
        neighbor[i], neighbor[j] = neighbor[j], neighbor[i]

        # Check if it's better
        fitness = calc_fitness(neighbor)
        if fitness < best_fitness:
            best_chromo = neighbor
            best_fitness = fitness

    return best_chromo


def run_ga():
    """Main GA loop"""
    print("Creating initial population...")
    population = gen_rand_pop(POP_SIZE)

    # Assign rooms to each chromosome
    room_assignments = []
    for chromo in population:
        room_assignment = assign_rooms()
        room_assignments.append(room_assignment)

    # Repair all to make them feasible
    print("Repairing initial population...")
    for i in range(POP_SIZE):
        repair(population[i], room_assignments[i])

    # Calculate initial fitness
    fitness_scores = [calc_fitness(chromo) for chromo in population]
    best_idx = min(range(POP_SIZE), key=lambda i: fitness_scores[i])
    best_chromo = population[best_idx][:]
    best_room_assignment = room_assignments[best_idx][:]
    best_fitness = fitness_scores[best_idx]

    print(f"Initial best fitness: {best_fitness}")
    print()

    # Evolution loop
    for gen in range(MAX_GENERATIONS):
        new_population = []
        new_room_assignments = []

        # Keep the best (elitism)
        new_population.append(best_chromo[:])
        new_room_assignments.append(best_room_assignment[:])

        # Create new generation
        while len(new_population) < POP_SIZE:
            # Selection
            parent1 = tournament_select(population, fitness_scores)
            parent2 = tournament_select(population, fitness_scores)

            # Crossover
            child1, child2 = crossover(parent1, parent2)

            # Mutation
            mutate(child1)
            mutate(child2)

            # Assign rooms
            room1 = assign_rooms()
            room2 = assign_rooms()

            # Repair
            repair(child1, room1)
            repair(child2, room2)

            new_population.append(child1)
            new_population.append(child2)
            new_room_assignments.append(room1)
            new_room_assignments.append(room2)

        # Trim to population size
        new_population = new_population[:POP_SIZE]
        new_room_assignments = new_room_assignments[:POP_SIZE]

        # Local search on 10 random individuals
        for i in random.sample(range(POP_SIZE), min(10, POP_SIZE)):
            new_population[i] = local_search(new_population[i], new_room_assignments[i])

        # Update population
        population = new_population
        room_assignments = new_room_assignments

        # Calculate fitness
        fitness_scores = [calc_fitness(chromo) for chromo in population]

        # Update best
        current_best_idx = min(range(POP_SIZE), key=lambda i: fitness_scores[i])
        if fitness_scores[current_best_idx] < best_fitness:
            best_chromo = population[current_best_idx][:]
            best_room_assignment = room_assignments[current_best_idx][:]
            best_fitness = fitness_scores[current_best_idx]

        # Print progress
        if gen % 50 == 0:
            print(f"Generation {gen}: Best fitness = {best_fitness}")

        # Stop if perfect
        if best_fitness == 0:
            print(f"Perfect solution at generation {gen}!")
            break

    return best_chromo, best_room_assignment, best_fitness


# ============================================
# DISPLAY RESULTS
# ============================================


def display_timetable(chromo, room_assignment):
    """Show the final timetable"""
    print("\n" + "=" * 80)
    print("FINAL TIMETABLE")
    print("=" * 80)

    for course_idx in range(N_COURSES):
        course = COURSES[course_idx]
        timeslot = chromo[course_idx]
        day, period = timeslot_to_day_period(timeslot)
        room = room_assignment[course_idx]

        print(f"{course['id']} {course['name']:30s} | Day {day} Period {period} | Room {room}")

    print("=" * 80)


if __name__ == "__main__":
    print("SIMPLE COURSE TIMETABLING GA")
    print(f"Population: {POP_SIZE}, Generations: {MAX_GENERATIONS}")
    print()

    best_chromo, best_rooms, best_fitness = run_ga()

    print()
    display_timetable(best_chromo, best_rooms)
    print(f"\nFinal fitness: {best_fitness} violations")
