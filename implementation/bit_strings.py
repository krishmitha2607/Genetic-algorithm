# 1. Initialize random population
#
# 2. Repeat until termination:
#
#
#     a. Evaluate fitness
#     b. Sort by fitness
#     c. Copy top 2 elites (no mutation, no crossover)
#
#     d. Compute roulette wheel probabilities on full population
#
#     e. For child_count = population_size - 2:
#            - Select parent1 via roulette
#            - Select parent2 via roulette
#            - If parent1 == elite, still allowed but child ≠ elite
#            - Apply crossover (prob ~ 0.8)
#            - Apply per-bit mutation (prob ~ 0.01)
#            - Add child to new population
#
#     f. New population = elites + children
#
# 3. End

import random
from pprint import pprint

POP = 5
POP = 100
STR_SIZE = 10
ITR = 100
ELITE = 2
CROSS_PT = 4
CROSS_RATE = 0.8
MUTATE_RATE = 0.2
TARGET = "1" * STR_SIZE


# generate a random population
def gen_rand_pop(pop_size, str_size=STR_SIZE):
    pop = []

    for _ in range(pop_size):
        # returns a number between 0 and str_size -1
        core_bits = random.getrandbits(str_size)

        b_str = f"{core_bits:0{str_size}b}"
        pop.append(b_str)

    return pop


# fitness function here is number of 1s
def fitness(b_str):
    return b_str.count("1")


# Select two parents using roulette select
def roulette_select(pop, cum_prob):
    p1 = pop[0]
    p2 = pop[0]

    choice = random.random()
    for i, item in enumerate(cum_prob):
        if choice < item:
            p1 = pop[i]
            break

    choice = random.random()
    for i, item in enumerate(cum_prob):
        if choice < item:
            p2 = pop[i]
            break

    return p1, p2


# Single point crossover
def crossover(p1, p2):
    if random.random() > CROSS_RATE:
        return p1, p2

    cross_pt = random.randrange(0, STR_SIZE)
    return p1[:cross_pt] + p2[cross_pt:], p1[cross_pt:] + p2[:cross_pt]


# Mutation
def mutate(p):
    res = ""

    for gene in p:
        if random.random() < MUTATE_RATE:
            if gene == "0":
                res += "1"
            else:
                res += "0"
        else:
            res += gene

    return res


pop = gen_rand_pop(POP, STR_SIZE)
itr_count = 0

# pprint(pop)

for itr_count in range(100):
    # Evaluate and sort by fitness
    paired = [(ind, fitness(ind)) for ind in pop]
    paired.sort(key=lambda x: x[1], reverse=True)

    # Check convergence
    if paired[0][0] == TARGET:
        print(f"Converged! Best: {paired[0][0]} (fitness={paired[0][1]})")
        break

    # Roulette wheel probabilities
    total_fitness = sum(f for _, f in paired)
    if total_fitness == 0:
        print("All individuals have zero fitness")
        break

    prob = [f / total_fitness for _, f in paired]
    cum_prob = []
    running = 0
    for p in prob:
        running += p
        cum_prob.append(running)

    # Build new population
    pop = [ind for ind, _ in paired]
    elites = pop[:ELITE]
    new_pop = elites.copy()

    # Generate children
    while len(new_pop) < POP:
        p1, p2 = roulette_select(pop, cum_prob)

        c1, c2 = crossover(p1, p2)
        c1 = mutate(c1)

        new_pop.append(c1)
        if len(new_pop) < POP:  # Only add c2 if needed
            c2 = mutate(c2)
            new_pop.append(c2)

    pop = new_pop[:POP]  # Ensure exact size
    itr_count += 1

    pprint(pop)

print(f"Took {itr_count + 1} iterations, Best: {paired[0][0]}")
