import random
from pprint import pprint

#     A   B   C   D   E   F   G   H
# "A":{"A": 0, "B":12, "C":29, "D":22, "E":25, "F":30, "G":35, "H":20 }
# "B":{"A":12, "B": 0, "C":15, "D":18, "E":28, "F":27, "G":26, "H":24 }
# "C":{"A":29, "B":15, "C": 0, "D":35, "E":12, "F":14, "G":20, "H":18 }
# "D":{"A":22, "B":18, "C":35, "D": 0, "E":16, "F":19, "G":23, "H":15 }
# "E":{"A":25, "B":28, "C":12, "D":16, "E": 0, "F":17, "G":21, "H":30 }
# "F":{"A":30, "B":27, "C":14, "D":19, "E":17, "F": 0, "G":11, "H":26 }
# "G":{"A":35, "B":26, "C":20, "D":23, "E":21, "F":11, "G": 0, "H":13 }
# "H":{"A":20, "B":24, "C":18, "D":15, "E":30, "F":26, "G":13, "H": 0 }
#
#
# Cities: A, B, C, D, E, F, G, H
#
# find a Hamiltonian cycle that starts and ends at A
# minimizes total cost
#
# Hard constraint (must satisfy)
#     B must be visited before F in the tour (i.e., in the cyclic order from the start A, B appears earlier than F).
#
#
# Soft constraint (penalty)
# Using the edge D — E (in either direction) incurs a penalty of 40 per use
#
# objective_cost(tour) = tour_length(tour) + 40 * I(D–E used)

graph = {
    "A": {"A": 0, "B": 12, "C": 29, "D": 22, "E": 25, "F": 30, "G": 35, "H": 20},
    "B": {"A": 12, "B": 0, "C": 15, "D": 18, "E": 28, "F": 27, "G": 26, "H": 24},
    "C": {"A": 29, "B": 15, "C": 0, "D": 35, "E": 12, "F": 14, "G": 20, "H": 18},
    "D": {"A": 22, "B": 18, "C": 35, "D": 0, "E": 16, "F": 19, "G": 23, "H": 15},
    "E": {"A": 25, "B": 28, "C": 12, "D": 16, "E": 0, "F": 17, "G": 21, "H": 30},
    "F": {"A": 30, "B": 27, "C": 14, "D": 19, "E": 17, "F": 0, "G": 11, "H": 26},
    "G": {"A": 35, "B": 26, "C": 20, "D": 23, "E": 21, "F": 11, "G": 0, "H": 13},
    "H": {"A": 20, "B": 24, "C": 18, "D": 15, "E": 30, "F": 26, "G": 13, "H": 0},
}


CITIES = ["A", "B", "C", "D", "E", "F", "G", "H"]
CITY_LEN = 8
POP = 100
ITR = 1000
ELITE = 2
MUTATE_RATE = 0.3
TOURNAMENT = 2


# fix violated hard constraints
def repair(chromo):
    a_index = chromo.index("A")
    if a_index != 0:
        temp_val = chromo[0]
        chromo[a_index] = temp_val
        chromo[0] = "A"

    b_index = chromo.index("B")
    f_index = chromo.index("F")

    if b_index < f_index:
        return chromo

    chromo[f_index] = "B"
    chromo[b_index] = "F"

    return chromo


def gen_rand_pop():
    pop = []

    for _ in range(POP):
        candidates = CITIES.copy()
        ind = []

        while len(candidates) > 0:
            city = candidates.pop(random.randrange(0, len(candidates)))
            ind.append(city)

        ind = repair(ind)
        pop.append(ind)

    return pop


def fitness(chromo: list[str]):
    penalty = 0
    cost = 0

    for i in range(len(chromo)):
        a = chromo[i]
        b = chromo[(i + 1) % CITY_LEN]
        cost += graph[a][b]

        # hard constraint violation
        if {a, b} == {"D", "E"}:
            penalty += 40

    return 1 / (1 + cost + penalty)


def tournament_select(pop, fitnesses, k=TOURNAMENT):
    best = None
    for _ in range(k):
        idx = random.randrange(len(pop))
        if best is None or fitnesses[idx] > fitnesses[best]:
            best = idx

    return pop[best]


# implementation of order crossover:
# you take a slice from parent 1, and then fill in the slice with the element from parent 2
def crossover_ox(p1, p2):
    n = len(p1)
    a, b = sorted(random.sample(range(n), 2))

    # start with empty child
    child = [None] * n

    # 1) copy slice from p1
    child[a : b + 1] = p1[a : b + 1]

    # 2) fill remaining from p2 in order
    ptr = 0
    for i in range(n):
        if child[i] is None:

            # find next unused gene in p2
            while p2[ptr] in child:
                ptr += 1
            child[i] = p2[ptr]
            ptr += 1

    return repair(child)


def mutate(chromo):
    if random.random() > MUTATE_RATE:
        return chromo

    a, b = sorted(random.sample(range(len(chromo)), 2))
    chromo[a], chromo[b] = chromo[b], chromo[a]

    return repair(chromo)


best_ever_tour = None
best_ever_cost = float("inf")

for run in range(10):  # 10 independent runs

    pop = gen_rand_pop()
    paired = []

    for _ in range(ITR):
        # Calculate fitnesses
        paired = [(x, fitness(x)) for x in pop]
        paired.sort(key=lambda x: x[1], reverse=True)

        sorted_pop = [x[0] for x in paired]
        sorted_fitness = [x[1] for x in paired]

        # Choose elites
        elites = sorted_pop[:ELITE]
        new_pop = elites.copy()

        while len(new_pop) < POP:
            # Select parents
            p1 = tournament_select(sorted_pop, sorted_fitness)
            p2 = tournament_select(sorted_pop, sorted_fitness)

            # Crossover
            c1 = crossover_ox(p1, p2)
            c2 = crossover_ox(p2, p1)

            # Mutate
            c1 = mutate(c1)
            c2 = mutate(c2)

            new_pop.append(c1)
            if len(new_pop) < POP:
                new_pop.append(c2)

        pop = new_pop
        # pprint(pop)

        current_best = paired[0]
        current_cost = 1 / current_best[1] - 1

        if current_cost < best_ever_cost:
            best_ever_cost = current_cost
            best_ever_tour = current_best[0].copy()

    print(f"Run {run+1}: Best cost = {1/paired[0][1] - 1}")

print(f"\nBest across all runs: {best_ever_tour} with cost {best_ever_cost}")
