"""Research-oriented hybrid GA for university exam/course timetabling.

A chromosome is one (timeslot, room_index) pair per course. Lower objective
values are better. No third-party packages are required.
"""
from __future__ import annotations
import argparse, csv, json, math, multiprocessing as mp, random
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

@dataclass
class Individual:
    genes: list[tuple[int, int]]
    objectives: tuple[float, float, float] = (math.inf, math.inf, math.inf)
    rank: int = 10**9
    crowding: float = 0.0

    def clone(self):
        return Individual(self.genes[:], self.objectives, self.rank, self.crowding)

class TimetablingProblem:
    def __init__(self, courses, students_per_course, conflicts, rooms, days=5, periods_per_day=9,
                 enrollments=None, soft_weights=None):
        self.courses = courses
        self.students_per_course = students_per_course
        self.conflicts = conflicts
        self.rooms = rooms
        self.days, self.periods_per_day = days, periods_per_day
        self.n_slots = days * periods_per_day
        self.n = len(courses)
        self.allowed_slots = {i: set(range(self.n_slots)) for i in range(self.n)}
        self.enrollments = enrollments or {}
        self.soft_weights = {'max_two_per_day': 3.0, 'consecutive': 2.0, 'last_period': 1.0,
                             **(soft_weights or {})}
        if not self.n or not rooms:
            raise ValueError('At least one course and one room are required.')
        if len(conflicts) != self.n or any(len(r) != self.n for r in conflicts):
            raise ValueError('Conflict matrix dimensions do not match courses.')
        for i, c in enumerate(courses):
            if c['id'] not in students_per_course:
                raise ValueError(f"Missing enrollment count for course {c['id']}")

    def feasible_timeslots(self, i):
        return sorted(self.allowed_slots.get(i, set(range(self.n_slots))))

    def update_enrollment(self, course_id, new_count):
        if course_id not in self.students_per_course or int(new_count) < 0:
            raise ValueError('Unknown course or invalid enrollment count.')
        self.students_per_course[course_id] = int(new_count)

    def block_timeslot(self, course_id, timeslot):
        i = self.courses_index.get(course_id)
        if i is None or not 0 <= int(timeslot) < self.n_slots:
            raise ValueError('Unknown course or timeslot out of range.')
        self.allowed_slots[i].discard(int(timeslot))
        if not self.allowed_slots[i]:
            raise ValueError(f'No available timeslots remain for {course_id}.')

    def allow_timeslot(self, course_id, timeslot):
        i = self.courses_index.get(course_id)
        if i is None or not 0 <= int(timeslot) < self.n_slots:
            raise ValueError('Unknown course or timeslot out of range.')
        self.allowed_slots[i].add(int(timeslot))

    def feasible_rooms(self, i):
        c = self.courses[i]
        count = self.students_per_course[c['id']]
        required = c.get('required_features', [])
        return [r for r, room in enumerate(self.rooms)
                if room['capacity'] >= count and set(required).issubset(room.get('features', []))]

    def evaluate(self, ind):
        hard = 0
        # Course/student conflict in same timeslot.
        for i in range(self.n):
            ti, ri = ind.genes[i]
            if not (0 <= ti < self.n_slots and 0 <= ri < len(self.rooms)):
                hard += 1
            elif ti not in self.allowed_slots.get(i, set(range(self.n_slots))):
                hard += 1
                continue
            if not self.feasible_rooms(i) or ri not in self.feasible_rooms(i):
                hard += 1
            for j in range(i + 1, self.n):
                tj, rj = ind.genes[j]
                if self.conflicts[i][j] and ti == tj:
                    hard += 1
                if ti == tj and ri == rj:
                    hard += 1
        # Objective 2: student-facing soft violations.
        soft = 0.0
        if self.enrollments:
            for enrolled in self.enrollments.values():
                course_index = self.courses_index
                valid = [course_index[c] for c in enrolled if c in course_index]
                by_day = defaultdict(list)
                for i in valid:
                    t = ind.genes[i][0]
                    by_day[t // self.periods_per_day].append(t % self.periods_per_day)
                    if t % self.periods_per_day == self.periods_per_day - 1:
                        soft += self.soft_weights['last_period']
                for periods in by_day.values():
                    if len(periods) > 2:
                        soft += (len(periods) - 2) * self.soft_weights['max_two_per_day']
                    periods.sort()
                    soft += sum(self.soft_weights['consecutive'] for a, b in zip(periods, periods[1:]) if b-a == 1)
        else:
            # Toronto .stu data are converted to enrollment lists by parser.
            for i in range(self.n):
                for j in range(i+1, self.n):
                    if self.conflicts[i][j]:
                        ti, tj = ind.genes[i][0], ind.genes[j][0]
                        if ti // self.periods_per_day == tj // self.periods_per_day:
                            soft += 0.25 * self.soft_weights['max_two_per_day']
                        if abs(ti-tj) == 1:
                            soft += self.soft_weights['consecutive']
                        if ti % self.periods_per_day == self.periods_per_day-1 or tj % self.periods_per_day == self.periods_per_day-1:
                            soft += 0.5 * self.soft_weights['last_period']
        # Objective 3: room utilisation imbalance (lower is more balanced).
        usage = Counter()
        for i, (t, r) in enumerate(ind.genes):
            if 0 <= r < len(self.rooms):
                usage[r] += self.students_per_course[self.courses[i]['id']]
        loads = [usage[r] / max(1, self.rooms[r]['capacity']) for r in range(len(self.rooms))]
        mean = sum(loads)/len(loads)
        imbalance = sum((x-mean)**2 for x in loads)/len(loads)
        ind.objectives = (float(hard), float(soft), float(imbalance))
        return ind.objectives

    @property
    def courses_index(self):
        return {c['id']: i for i, c in enumerate(self.courses)}

    def repair(self, ind, rng):
        # Greedy conflict-aware repair; retains a valid room whenever possible.
        order = sorted(range(self.n), key=lambda i: sum(self.conflicts[i]), reverse=True)
        placed = {}
        for i in order:
            rooms = self.feasible_rooms(i)
            if not rooms:
                continue
            candidates = self.feasible_timeslots(i); rng.shuffle(candidates)
            if not candidates: candidates = list(range(self.n_slots))
            best = None; best_cost = math.inf
            for t in candidates:
                for r in rooms:
                    cost = sum(1 for j in placed if self.conflicts[i][j] and placed[j][0] == t)
                    cost += sum(1 for j in placed if placed[j] == (t, r))
                    if cost < best_cost:
                        best, best_cost = (t, r), cost
                    if cost == 0: break
                if best_cost == 0: break
            if best is not None:
                ind.genes[i] = best; placed[i] = best
        return ind

    def validate(self, ind):
        self.evaluate(ind)
        return {'hard_violations': int(ind.objectives[0]), 'soft_score': ind.objectives[1],
                'room_imbalance': ind.objectives[2], 'feasible': ind.objectives[0] == 0}

# NSGA-II multi-objective ranking and crowding distance.
def dominates(a, b):
    return all(x <= y for x, y in zip(a.objectives, b.objectives)) and any(x < y for x, y in zip(a.objectives, b.objectives))

def nsga_rank(pop):
    fronts, domination_count, dominated = [[]], [0]*len(pop), [[] for _ in pop]
    for p in range(len(pop)):
        for q in range(len(pop)):
            if p == q: continue
            if dominates(pop[p], pop[q]): dominated[p].append(q)
            elif dominates(pop[q], pop[p]): domination_count[p] += 1
        if domination_count[p] == 0:
            pop[p].rank = 0; fronts[0].append(p)
    k = 0
    while k < len(fronts) and fronts[k]:
        nxt=[]
        for p in fronts[k]:
            for q in dominated[p]:
                domination_count[q] -= 1
                if domination_count[q] == 0:
                    pop[q].rank = k+1; nxt.append(q)
        if nxt: fronts.append(nxt)
        k += 1
    for front in fronts:
        if not front: continue
        for idx in front: pop[idx].crowding = 0.0
        for m in range(3):
            ordered = sorted(front, key=lambda i: pop[i].objectives[m])
            pop[ordered[0]].crowding = pop[ordered[-1]].crowding = math.inf
            lo, hi = pop[ordered[0]].objectives[m], pop[ordered[-1]].objectives[m]
            if hi == lo: continue
            for x in range(1, len(ordered)-1):
                pop[ordered[x]].crowding += (pop[ordered[x+1]].objectives[m]-pop[ordered[x-1]].objectives[m])/(hi-lo)
    return [[pop[i] for i in f] for f in fronts if f]

def select_parent(pop, rng, method='tournament'):
    if method == 'roulette':
        # Rank-based roulette avoids negative/zero raw fitness problems.
        weights = [1.0/(1+p.rank) for p in pop]
        return rng.choices(pop, weights=weights, k=1)[0]
    if method == 'rank':
        ordered = sorted(pop, key=lambda p: (p.rank, -p.crowding))
        return rng.choice(ordered[:max(2, len(ordered)//2)])
    a,b = rng.sample(pop, 2)
    return min((a,b), key=lambda p: (p.rank, -p.crowding))

def crossover(a, b, rng, mode='multi_point'):
    n=len(a.genes)
    if n < 2: return a.clone(), b.clone()
    x,y=a.clone(),b.clone()
    if mode == 'uniform':
        for i in range(n):
            if rng.random()<0.5: x.genes[i],y.genes[i]=y.genes[i],x.genes[i]
    elif mode == 'single_point':
        p=rng.randrange(1,n); x.genes[p:],y.genes[p:]=y.genes[p:],x.genes[p:]
    else:
        cuts=sorted(rng.sample(range(1,n), min(2,n-1)))
        if len(cuts)==1: cuts.append(n)
        p,q=cuts; x.genes[p:q],y.genes[p:q]=y.genes[p:q],x.genes[p:q]
    return x,y

class HybridGeneticAlgorithm:
    def __init__(self, problem, population_size=60, generations=200, crossover_rate=.85,
                 mutation_rate=.08, selection='tournament', crossover='multi_point',
                 local_search=True, tabu_size=20, adaptive=True, seed=42,
                 tabu_enabled=True, tabu_neighborhood_size=8):
        self.p = problem
        self.size = max(4, int(population_size))
        self.generations = int(generations)
        if self.generations < 1:
            raise ValueError("generations must be at least 1")
        self.pc = crossover_rate
        self.pm = mutation_rate
        self.selection = selection
        self.cross = crossover
        self.local_search = local_search
        self.tabu_size = max(1, int(tabu_size))
        self.tabu_neighborhood_size = max(1, int(tabu_neighborhood_size))
        self.adaptive = adaptive
        self.tabu_enabled = tabu_enabled

        # Keep the evolutionary random stream independent from local search.
        # This makes paired runs comparable when local search is enabled.
        self.rng = random.Random(seed)
        self.local_rng = random.Random(seed + 1000003)
        self.history = []
        self.tabu = []

    def make_individual(self):
        genes = []
        for i in range(self.p.n):
            rooms = self.p.feasible_rooms(i) or list(range(len(self.p.rooms)))
            slots = self.p.feasible_timeslots(i) or list(range(self.p.n_slots))
            genes.append((self.rng.choice(slots), self.rng.choice(rooms)))
        ind = Individual(genes)
        self.p.repair(ind, self.rng)
        self.p.evaluate(ind)
        return ind

    def mutate(self, ind, rate):
        for i in range(self.p.n):
            if self.rng.random() < rate:
                rooms = self.p.feasible_rooms(i) or list(range(len(self.p.rooms)))
                t, r = ind.genes[i]
                if self.rng.random() < .7:
                    slots = self.p.feasible_timeslots(i) or list(range(self.p.n_slots))
                    ind.genes[i] = (self.rng.choice(slots), r)
                else:
                    ind.genes[i] = (t, self.rng.choice(rooms))
        return ind

    def local_improve(self, ind, steps=10):
        """Apply neighbourhood search, optionally using a Tabu Search strategy.

        Without tabu, this is best-improvement local search: only improving
        neighbours are accepted. With tabu enabled, the search generates a
        neighbourhood, rejects recently reversed moves (unless aspiration
        applies), and may accept a non-improving move to escape a local optimum.

        Tabu memory stores move attributes rather than complete schedules.
        It is scoped to this local-search trajectory.
        """
        current = ind.clone()
        self.p.evaluate(current)
        best = current.clone()
        self.tabu = []

        for _ in range(max(0, int(steps))):
            candidates = []

            for _ in range(self.tabu_neighborhood_size):
                cand = current.clone()
                old_genes = list(current.genes)
                move_type = self.local_rng.random()

                if move_type < .55:
                    # Reassign one lecture to a different time/room.
                    i = self.local_rng.randrange(self.p.n)
                    rooms = self.p.feasible_rooms(i) or list(range(len(self.p.rooms)))
                    slots = self.p.feasible_timeslots(i) or list(range(self.p.n_slots))
                    cand.genes[i] = (
                        self.local_rng.choice(slots),
                        self.local_rng.choice(rooms),
                    )
                elif move_type < .85 and self.p.n > 1:
                    # Swap the timeslots of two lectures.
                    i, j = self.local_rng.sample(range(self.p.n), 2)
                    ti, ri = cand.genes[i]
                    tj, rj = cand.genes[j]
                    cand.genes[i] = (tj, ri)
                    cand.genes[j] = (ti, rj)
                elif self.p.n > 2:
                    # Segment reversal.
                    i, j = sorted(self.local_rng.sample(range(self.p.n), 2))
                    cand.genes[i:j + 1] = reversed(cand.genes[i:j + 1])

                self.p.repair(cand, self.local_rng)
                self.p.evaluate(cand)

                changes = tuple(
                    (idx, old_genes[idx], cand.genes[idx])
                    for idx in range(self.p.n)
                    if old_genes[idx] != cand.genes[idx]
                )
                if not changes:
                    continue

                reverse_move = tuple(
                    (idx, new_gene, old_gene)
                    for idx, old_gene, new_gene in changes
                )
                candidates.append((cand, changes, reverse_move))

            if not candidates:
                break

            admissible = []
            for cand, move, reverse_move in candidates:
                is_tabu = self.tabu_enabled and move in self.tabu
                aspiration = (
                    self.tabu_enabled
                    and (
                        dominates(cand, best)
                        or cand.objectives < best.objectives
                    )
                )
                if not is_tabu or aspiration:
                    admissible.append((cand, reverse_move))

            if not admissible:
                break

            # Lexicographic ordering follows the project's objective priority:
            # hard violations, official soft score, then room imbalance.
            selected, selected_reverse_move = min(
                admissible, key=lambda item: item[0].objectives
            )

            if self.tabu_enabled:
                # Tabu Search can move to a worse neighbour temporarily.
                current = selected.clone()
                self.tabu.append(selected_reverse_move)
                if len(self.tabu) > self.tabu_size:
                    self.tabu.pop(0)
            else:
                # Baseline local search accepts only a genuine improvement.
                if (
                    dominates(selected, current)
                    or selected.objectives < current.objectives
                ):
                    current = selected.clone()
                else:
                    break

            if dominates(current, best) or current.objectives < best.objectives:
                best = current.clone()

        return best

    def run(self):
        pop = [self.make_individual() for _ in range(self.size)]
        nsga_rank(pop)
        best_scalar = math.inf
        stagnant = 0

        for gen in range(self.generations):
            rate = (
                min(.35, self.pm * (1.0 + min(3.0, stagnant / 12)))
                if self.adaptive else self.pm
            )
            crossover_rate = (
                max(.55, min(.95, self.pc * (
                    1.0 + (.03 if stagnant >= 5 else -.01)
                )))
                if self.adaptive else self.pc
            )

            children = []
            while len(children) < self.size:
                p1 = select_parent(pop, self.rng, self.selection)
                p2 = select_parent(pop, self.rng, self.selection)

                if self.rng.random() < crossover_rate:
                    c1, c2 = crossover(p1, p2, self.rng, self.cross)
                else:
                    c1, c2 = p1.clone(), p2.clone()

                for child in (c1, c2):
                    self.mutate(child, rate)
                    self.p.repair(child, self.rng)
                    self.p.evaluate(child)

                    # The local-search decision uses its own random stream,
                    # so it does not perturb the evolutionary GA sequence.
                    if self.local_search and self.local_rng.random() < .25:
                        child = self.local_improve(child, steps=5)

                    children.append(child)
                    if len(children) >= self.size:
                        break

            combined = pop + children
            fronts = nsga_rank(combined)
            new_population = []

            for front in fronts:
                if len(new_population) + len(front) <= self.size:
                    new_population.extend(front)
                else:
                    front.sort(key=lambda x: x.crowding, reverse=True)
                    remaining = self.size - len(new_population)
                    new_population.extend(front[:remaining])
                    break

            pop = new_population
            nsga_rank(pop)
            generation_best = min(
                pop,
                key=lambda x: (
                    x.objectives[0], x.objectives[1], x.objectives[2]
                )
            )
            scalar = (
                generation_best.objectives[0] * 1e9
                + generation_best.objectives[1] * 1e3
                + generation_best.objectives[2]
            )
            stagnant = stagnant + 1 if scalar >= best_scalar else 0
            best_scalar = min(best_scalar, scalar)

            self.history.append({
                'generation': gen,
                'hard': generation_best.objectives[0],
                'soft': generation_best.objectives[1],
                'room_imbalance': generation_best.objectives[2],
                'mutation_rate': rate,
                'crossover_rate': crossover_rate,
                'pareto_size': len(fronts[0]) if fronts else 0,
            })

            if generation_best.objectives[0] == 0 and generation_best.objectives[1] == 0:
                break

        pareto = nsga_rank(pop)[0]
        best = min(
            pareto,
            key=lambda x: (x.objectives[0], x.objectives[1], x.objectives[2])
        )
        return best, pareto

# Optional process-parallel independent GA runs. Each worker evolves an independent island.
def _island_worker(args):
    problem, kwargs, seed = args
    kwargs=dict(kwargs); kwargs['seed']=seed
    ga=HybridGeneticAlgorithm(problem,**kwargs); best,front=ga.run()
    return best, front, ga.history

def run_parallel_islands(problem, workers=2, **kwargs):
    workers=max(1,int(workers))
    seeds=[kwargs.pop('seed',42)+i*997 for i in range(workers)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        results=list(pool.map(_island_worker,[(problem,kwargs,s) for s in seeds]))
    candidates=[x[0] for x in results]
    nsga_rank(candidates)
    return min(candidates,key=lambda x:(x.objectives[0],x.objectives[1],x.objectives[2])), results


class ITCCourseTimetablingProblem(TimetablingProblem):
    """ITC-2007 curriculum-based course timetabling model.

    Each chromosome gene represents one lecture (not one whole course).
    Hard constraints: teacher/curriculum/course conflicts, room occupancy,
    and unavailable periods. Official soft constraints: room capacity,
    minimum working days, and curriculum compactness.
    """
    def __init__(self, courses, students_per_course, conflicts, rooms,
                 days, periods_per_day, course_specs, curricula, unavailable):
        self.course_specs = course_specs
        self.curricula = curricula
        self.unavailable = unavailable
        super().__init__(courses, students_per_course, conflicts, rooms,
                         days=days, periods_per_day=periods_per_day)
        for i, event in enumerate(self.courses):
            cid = event['course_id']
            blocked = self.unavailable.get(cid, set())
            self.allowed_slots[i] = {
                day * self.periods_per_day + period
                for day in range(self.days)
                for period in range(self.periods_per_day)
                if (day, period) not in blocked
            }

    def feasible_rooms(self, i):
        # ITC room capacity is a SOFT constraint, not a hard restriction.
        return list(range(len(self.rooms)))

    def evaluate(self, ind):
        hard = 0
        # Hard constraints: no teacher/curriculum/course clashes, no room clash,
        # and no assignment to an unavailable period.
        for i, (ti, ri) in enumerate(ind.genes):
            if not (0 <= ti < self.n_slots and 0 <= ri < len(self.rooms)):
                hard += 1
                continue
            if ti not in self.allowed_slots[i]:
                hard += 1
            for j in range(i + 1, self.n):
                tj, rj = ind.genes[j]
                if ti == tj and self.conflicts[i][j]:
                    hard += 1
                if ti == tj and ri == rj:
                    hard += 1

        # ITC-2007 soft objective (lower is better).
        soft = 0.0
        # S1: room capacity penalty (one point per student above capacity).
        for i, (slot, room_idx) in enumerate(ind.genes):
            if 0 <= room_idx < len(self.rooms):
                event = self.courses[i]
                enrolled = self.students_per_course[event['id']]
                soft += max(0, enrolled - self.rooms[room_idx]['capacity'])

        # S2: minimum working days (5 points per missing day per course).
        course_days = defaultdict(set)
        for i, (slot, _room) in enumerate(ind.genes):
            course_days[self.courses[i]['course_id']].add(slot // self.periods_per_day)
        for cid, spec in self.course_specs.items():
            missing = max(0, spec['min_days'] - len(course_days[cid]))
            soft += 5 * missing

        # S3: room stability (one point for each additional room used by a course).
        course_rooms = defaultdict(set)
        for i, (_slot, room_idx) in enumerate(ind.genes):
            course_rooms[self.courses[i]['course_id']].add(room_idx)
        for used_rooms in course_rooms.values():
            soft += max(0, len(used_rooms) - 1)

        # S4: curriculum compactness (2 points for each isolated lecture).
        for curriculum_courses in self.curricula.values():
            by_day = defaultdict(set)
            for i, event in enumerate(self.courses):
                if event['course_id'] in curriculum_courses:
                    slot = ind.genes[i][0]
                    by_day[slot // self.periods_per_day].add(slot % self.periods_per_day)
            for periods in by_day.values():
                for period in periods:
                    if (period - 1 not in periods) and (period + 1 not in periods):
                        soft += 2

        # Additional research objective: room-load imbalance.
        usage = Counter()
        for i, (_slot, room_idx) in enumerate(ind.genes):
            if 0 <= room_idx < len(self.rooms):
                usage[room_idx] += self.students_per_course[self.courses[i]['id']]
        loads = [usage[r] / max(1, self.rooms[r]['capacity']) for r in range(len(self.rooms))]
        mean = sum(loads) / len(loads) if loads else 0.0
        imbalance = sum((x - mean) ** 2 for x in loads) / len(loads) if loads else 0.0
        ind.objectives = (float(hard), float(soft), float(imbalance))
        return ind.objectives


def parse_itc_course_dataset(path):
    """Parse an ITC-2007 curriculum-based .ctt benchmark file."""
    lines = Path(path).read_text(encoding='utf-8-sig').splitlines()
    headers = {}
    sections = defaultdict(list)
    section = None
    known_sections = {'COURSES', 'ROOMS', 'CURRICULA', 'UNAVAILABILITY_CONSTRAINTS'}
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith('#') or line == 'END.':
            continue
        if line.endswith(':') and line[:-1] in known_sections:
            section = line[:-1]
            continue
        if section is None and ':' in line:
            key, value = line.split(':', 1)
            headers[key.strip().lower()] = value.strip()
        elif section:
            sections[section].append(line)

    try:
        days = int(headers['days'])
        periods_per_day = int(headers['periods_per_day'])
        int(headers['courses']); int(headers['rooms'])
    except (KeyError, ValueError) as exc:
        raise ValueError(f'Invalid or incomplete ITC .ctt header in {path}') from exc

    course_specs = {}
    for line in sections['COURSES']:
        parts = line.split()
        if len(parts) != 5:
            raise ValueError(f'Invalid course row: {line}')
        cid, teacher, lectures, min_days, students = parts
        course_specs[cid] = {
            'teacher': teacher, 'lectures': int(lectures),
            'min_days': int(min_days), 'students': int(students)
        }

    rooms = []
    for line in sections['ROOMS']:
        parts = line.split()
        if len(parts) != 2:
            raise ValueError(f'Invalid room row: {line}')
        rooms.append({'id': parts[0], 'capacity': int(parts[1]), 'features': []})

    curricula = {}
    for line in sections['CURRICULA']:
        parts = line.split()
        if len(parts) < 2:
            raise ValueError(f'Invalid curriculum row: {line}')
        name, count = parts[0], int(parts[1])
        members = parts[2:]
        if len(members) != count:
            raise ValueError(f'Curriculum {name}: expected {count} courses, got {len(members)}')
        curricula[name] = set(members)

    unavailable = defaultdict(set)
    for line in sections['UNAVAILABILITY_CONSTRAINTS']:
        parts = line.split()
        if len(parts) != 3:
            raise ValueError(f'Invalid unavailability row: {line}')
        cid, day, period = parts[0], int(parts[1]), int(parts[2])
        if cid not in course_specs or not (0 <= day < days and 0 <= period < periods_per_day):
            raise ValueError(f'Invalid unavailability constraint: {line}')
        unavailable[cid].add((day, period))

    # Create one chromosome gene for every required lecture.
    events, counts = [], {}
    for cid, spec in course_specs.items():
        for lecture_no in range(1, spec['lectures'] + 1):
            event_id = f'{cid}#L{lecture_no}'
            events.append({'id': event_id, 'name': cid, 'course_id': cid,
                           'course_code': cid, 'lecture_no': lecture_no})
            counts[event_id] = spec['students']

    # Course-level conflict graph expanded to lecture-level events.
    course_conflicts = {cid: set() for cid in course_specs}
    teacher_courses = defaultdict(list)
    for cid, spec in course_specs.items():
        teacher_courses[spec['teacher']].append(cid)
    for taught in teacher_courses.values():
        for a in taught:
            course_conflicts[a].update(x for x in taught if x != a)
    for members in curricula.values():
        for a in members:
            course_conflicts[a].update(x for x in members if x != a)
    event_idx = {event['id']: i for i, event in enumerate(events)}
    conflicts = [[False] * len(events) for _ in events]
    for i, a in enumerate(events):
        for j in range(i + 1, len(events)):
            b = events[j]
            if a['course_id'] == b['course_id'] or b['course_id'] in course_conflicts[a['course_id']]:
                conflicts[i][j] = conflicts[j][i] = True

    problem = ITCCourseTimetablingProblem(
        events, counts, conflicts, rooms, days, periods_per_day,
        course_specs, curricula, unavailable
    )
    return problem

def parse_toronto(crs_path, stu_path):
    courses=[]; counts={}
    for line in Path(crs_path).read_text().splitlines():
        parts=line.split()
        if len(parts)>=2:
            cid=parts[0]; count=int(parts[1]); courses.append({'id':cid,'name':cid}); counts[cid]=count
    idx={c['id']:i for i,c in enumerate(courses)}; conflicts=[[False]*len(courses) for _ in courses]
    enrollments={}
    for sid,line in enumerate(Path(stu_path).read_text().splitlines()):
        ids=[x for x in line.split() if x in idx]; enrollments[f'S{sid+1}']=ids
        for a in range(len(ids)):
            for b in range(a+1,len(ids)):
                i,j=idx[ids[a]],idx[ids[b]]; conflicts[i][j]=conflicts[j][i]=True
    return courses,counts,conflicts,enrollments

def make_demo_rooms(courses, counts, number=None):
    # Toronto benchmark files do not include room capacities/features.
    n=number or max(5,math.ceil(len(courses)/8))
    max_count=max(counts.values())
    return [{'id':f'R{i+1}','capacity':max_count+25,'features':[]} for i in range(n)]

def save_outputs(best, problem, out_dir, history=None):
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True)
    with (out/'timetable.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f)
        is_course_instance = isinstance(problem, ITCCourseTimetablingProblem)
        w.writerow(['course_id','lecture','timeslot','day','period','room'] if is_course_instance
                   else ['course_id','timeslot','day','period','room'])
        for i,(slot,room) in enumerate(best.genes):
            event=problem.courses[i]
            row=[event.get('course_code', event['id']), slot,
                 slot//problem.periods_per_day+1,
                 slot%problem.periods_per_day+1,problem.rooms[room]['id']]
            if is_course_instance:
                row.insert(1, event.get('lecture_no', ''))
            w.writerow(row)
    (out/'metrics.json').write_text(json.dumps(problem.validate(best),indent=2),encoding='utf-8')
    if history is not None:
        with (out/'convergence.csv').open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=history[0].keys() if history else ['generation']); w.writeheader(); w.writerows(history)

def main():
    ap=argparse.ArgumentParser(description='Hybrid multi-objective GA timetable generator')
    ap.add_argument('--problem',choices=['exam','course'],default='exam',
                    help='Dataset family: Toronto examination timetabling or ITC course timetabling')
    ap.add_argument('--dataset',default='car-s-91',help='Dataset ID (e.g. car-s-91 for exam, comp01 for course)')
    ap.add_argument('--population',type=int,default=60)
    ap.add_argument('--generations',type=int,default=200); ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--seed',type=int,default=42); ap.add_argument('--selection',choices=['tournament','rank','roulette'],default='tournament')
    ap.add_argument('--crossover',choices=['single_point','multi_point','uniform'],default='multi_point')
    ap.add_argument('--out',default='outputs'); ap.add_argument('--no-local-search',action='store_true')
    args=ap.parse_args(); root=Path(__file__).resolve().parents[2]
    if args.problem == 'course':
        dataset_path = root/'dataset_course'/f'{args.dataset}.ctt'
        if not dataset_path.exists():
            ap.error(f'Course dataset not found: {dataset_path}')
        p = parse_itc_course_dataset(dataset_path)
    else:
        base=root/'dataset_exam'/'toronto'/args.dataset
        crs, stu = Path(str(base)+'.crs'), Path(str(base)+'.stu')
        if not crs.exists() or not stu.exists():
            ap.error(f'Toronto dataset files not found: {crs} and {stu}')
        courses,counts,conflicts,enrollments=parse_toronto(str(crs),str(stu))
        rooms=make_demo_rooms(courses,counts)
        p=TimetablingProblem(courses,counts,conflicts,rooms,enrollments=enrollments)
    kw=dict(population_size=args.population,generations=args.generations,selection=args.selection,
            crossover=args.crossover,local_search=not args.no_local_search,seed=args.seed)
    if args.workers>1:
        best,_=run_parallel_islands(p,workers=args.workers,**kw); history=None
    else:
        ga=HybridGeneticAlgorithm(p,**kw); best,pareto=ga.run(); history=ga.history
    save_outputs(best,p,args.out,history)
    print('Problem:', args.problem, '| Dataset:', args.dataset)
    print('Best objectives (hard, soft, room imbalance):',best.objectives)
    print('Validation:',p.validate(best)); print('Saved timetable and metrics to',args.out)

if __name__=='__main__': main()
