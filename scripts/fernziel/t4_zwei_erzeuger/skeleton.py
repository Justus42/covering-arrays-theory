"""One word per pair/triple, with prescribed zero set. No leave constraints."""

from itertools import combinations as choose
from pysat.solvers import Solver
from pysat.formula import IDPool
import sys

q, budget = map(int, sys.argv[1:])
coords = range(q + 1)
words = [frozenset(t) for size in (2, 3) for t in choose(coords, size)]
s = Solver(name="cadical195")
pool = IDPool()


def var(i, x, c):
    return pool.id((i, x, c))


for x in coords:
    a, b = [i for i in coords if i != x][:2]
    canon = 0
    for i, t in enumerate(words):
        if x in t:
            continue
        options = [var(i, x, c) for c in range(1, q)]
        s.add_clause(options)
        for u, v in choose(options, 2):
            s.add_clause([-u, -v])
        if {a, b} <= t:
            s.add_clause([options[canon]])
            canon += 1
    assert canon == q - 1
for i, j in choose(range(len(words)), 2):
    a, b = words[i], words[j]
    cap = 2 - len(a & b)
    flags = []
    for x in coords:
        if x in a | b:
            continue
        flag = [pool.id(("match", i, j, x))] if cap else []
        flags.extend(flag)
        for c in range(1, q):
            s.add_clause([-var(i, x, c), -var(j, x, c)] + flag)
    if cap:
        for bad in choose(flags, cap + 1):
            s.add_clause([-z for z in bad])
print("skeleton", q, len(words), s.nof_vars(), s.nof_clauses(), flush=True)
s.conf_budget(budget)
result = s.solve_limited()
print(result, s.accum_stats(), flush=True)
if result:
    m = set(s.get_model())
    solution = [
        [
            0 if x in t else next(c for c in range(1, q) if var(i, x, c) in m)
            for x in coords
        ]
        for i, t in enumerate(words)
    ]
    assert all(sum(x == y for x, y in zip(a, b)) <= 2 for a, b in choose(solution, 2))
    for w in solution:
        print(*w)
