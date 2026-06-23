# ### Course Timetabling Problem (Basic)
#
# ### Courses
#  CS101 – Intro to Programming
#  CS102 – Data Structures
#  MATH201 – Calculus
#  PHYS101 – Physics I
#  ENG101 – English Composition
#
# Each course must be assigned:
# - exactly one time slot
# - exactly one room
#

# ### Resources
#
# Time Slots (3 total):
# 1. Monday 9:00 AM
# 2. Monday 2:00 PM
# 3. Wednesday 9:00 AM
#
# Rooms (2 total):
# - Room A (capacity: 30)
# - Room B (capacity: 50)
#
#
# Hard Constraints:
#     - No two courses in the same room at the same time.
#
# Soft Constraints:
#     - Prefer morning slots (9:00 AM) for MATH201 and PHYS101.


# Chromo representation: [(timeslot, room), ...]


from pprint import pprint
from random import choice

# Courses
courses = ["CS101", "CS102", "MATH201", "PHYS101", "ENG101"]

# Time slots: 0=Mon 9AM, 1=Mon 2PM, 2=Wed 9AM
timeslots = [0, 1, 2]

# Rooms: 0=Room A (30), 1=Room B (50)
rooms = [0, 1]
room_capacities = [30, 50]


POP_SIZE = 5


def gen_random_pop(pop_size=POP_SIZE):
    pop = []

    while len(pop) != pop_size:
        chromo = []

        while len(chromo) != len(courses):
            gene = (choice(timeslots), choice(rooms))
            if gene in chromo:
                continue

            chromo.append(gene)
        pop.append(chromo)

    # return repair(pop)
    return pop


pprint(gen_random_pop())
