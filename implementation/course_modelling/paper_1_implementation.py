# Given data:
# - N courses
# - T = 45 minutes
# - 5 days and 9 periods each
# - R rooms (each with a set of F features and capacity)
# - M students
# - A set of features required by each course

# Given hard constraints:
# - Student cant be assigned to more than one course at a time
# - Room should satisfy the features required by the course
# - No. of students attending the course should <= the capacity of the room
# - No more than one course should be assigned to a room at a time

# Given soft constraints:
# - Student has to attend only one course in a day
# - Student has to attend moree than two courses consecutively
# - Student has to attend a course in last period in any day


"""
Course Timetabling GA - Test Dataset
=====================================
Configuration:
- 5 days, 9 periods per day = 45 total time slots
- Each period = 45 minutes
"""

# ============================================
# BASIC PARAMETERS
# ============================================
N_COURSES = 12
N_STUDENTS = 50
N_ROOMS = 6
N_DAYS = 5
N_PERIODS = 9
PERIOD_DURATION = 45  # minutes

# ============================================
# FEATURES
# ============================================
# Available features in the system
FEATURES = ["projector", "whiteboard", "computer_lab", "lab_equipment", "audio_system", "video_conference"]

# ============================================
# ROOMS
# ============================================
# Format: (room_id, capacity, [features])
ROOMS = [
    {"id": "R1", "capacity": 30, "features": ["projector", "whiteboard"]},
    {"id": "R2", "capacity": 25, "features": ["projector", "whiteboard", "audio_system"]},
    {"id": "R3", "capacity": 40, "features": ["projector", "whiteboard"]},
    {"id": "R4", "capacity": 20, "features": ["computer_lab", "projector"]},
    {"id": "R5", "capacity": 15, "features": ["lab_equipment", "whiteboard"]},
    {"id": "R6", "capacity": 35, "features": ["projector", "whiteboard", "video_conference", "audio_system"]},
]

# ============================================
# COURSES
# ============================================
# Format: (course_id, required_features)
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

# ============================================
# STUDENT ENROLLMENTS
# ============================================
# Format: student_id -> [list of course_ids they're enrolled in]
# Each student enrolled in 3-5 courses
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

# course_map = {
#     1: COURSES[0],
#     2: COURSES[1],
#     3: COURSES[2],
#     4: COURSES[3],
#     5: COURSES[4],
#     6: COURSES[5],
#     7: COURSES[6],
#     8: COURSES[7],
#     9: COURSES[8],
#     10: COURSES[9],
#     11: COURSES[10],
#     12: COURSES[11],
# }


from pprint import pprint
from random import randrange

POP_SIZE = 10
CHROMO_SIZE = len(COURSES)


def gen_rand_gene():
    gene = (randrange(1, N_DAYS), randrange(1, N_PERIODS))
    return gene


def gen_rand_pop(pop_size=POP_SIZE, chromo_size=CHROMO_SIZE):
    """Generate a random initial population"""
    pop = []

    while len(pop) != pop_size:
        chromo = []

        while len(chromo) != chromo_size:
            gene = gen_rand_gene()

            # fixes Hard constraint 1
            if gene in chromo:
                continue

            chromo.append(gene)
        pop.append(chromo)

    return pop


def repair(chromo: list):
    """Repair broken chromosomes"""

    # Constraint 1: no repeating time slots

    # Find the repeating timeslot
    for idx, slot in enumerate(chromo):
        if chromo.count(slot) > 1:
            chromo[idx] = gen_rand_gene()


# def assign_rooms(chromo):


def validate(chromo, assigned_rooms):
    """validate all hard constraints in a chromosome"""

    # 1. Hard constraint 1 -> no two courses at the same time
    if len(chromo) != len(set(chromo)):
        repair(chromo)

        # in case the repair created more violations
        validate(chromo, assigned_rooms)

    # 2. Hard constraint 2 -> rooms should satisfy requirements


pop = gen_rand_pop()
pprint(pop)


# # ============================================
# # DERIVED DATA (for convenience)
# # ============================================
# # Calculate number of students per course
# COURSE_ENROLLMENTS = {}
# for course_id in [c["id"] for c in COURSES]:
#     COURSE_ENROLLMENTS[course_id] = sum(
#         1 for student_courses in STUDENT_ENROLLMENTS.values() if course_id in student_courses
#     )
#
# # Print summary
# print("=" * 50)
# print("TIMETABLING PROBLEM - TEST DATASET")
# print("=" * 50)
# print(f"Courses: {N_COURSES}")
# print(f"Students: {N_STUDENTS}")
# print(f"Rooms: {N_ROOMS}")
# print(f"Time slots: {N_DAYS} days × {N_PERIODS} periods = {N_DAYS * N_PERIODS}")
# print(f"Period duration: {PERIOD_DURATION} minutes")
# print("\n" + "=" * 50)
# print("COURSE ENROLLMENT COUNTS")
# print("=" * 50)
# for course_id, count in sorted(COURSE_ENROLLMENTS.items()):
#     course_name = next(c["name"] for c in COURSES if c["id"] == course_id)
#     print(f"{course_id} ({course_name}): {count} students")
#
# print("\n" + "=" * 50)
# print("ROOM CAPACITIES VS COURSE NEEDS")
# print("=" * 50)
# for course in COURSES:
#     suitable_rooms = [r for r in ROOMS if all(f in r["features"] for f in course["required_features"])]
#     max_capacity = max([r["capacity"] for r in suitable_rooms]) if suitable_rooms else 0
#     enrolled = COURSE_ENROLLMENTS[course["id"]]
#     status = "✓" if max_capacity >= enrolled else "✗ PROBLEM!"
#     print(f"{course['id']}: {enrolled} students, max room capacity: {max_capacity} {status}")
#
# print("\n" + "=" * 50)
# print("CONSTRAINTS TO IMPLEMENT")
# print("=" * 50)
# print("HARD CONSTRAINTS:")
# print("1. Student cannot attend multiple courses simultaneously")
# print("2. Room must have all required features for the course")
# print("3. Room capacity >= number of enrolled students")
# print("4. Each room can only host one course per time slot")
# print("\nSOFT CONSTRAINTS:")
# print("1. Student should attend only ONE course per day (minimize violations)")
# print("2. Student should NOT attend more than 2 consecutive courses")
# print("3. Student should NOT have a course in the last period (period 9)")
# print("=" * 50)
