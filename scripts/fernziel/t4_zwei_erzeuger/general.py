"""General two-generator CNF. None means conflict budget exhausted."""

from pysat.solvers import Solver
from pysat.formula import IDPool
from itertools import combinations as C
import sys

q = int(sys.argv[1])
n = q - 1
T = list(C(range(q), 3))
E = list(C(range(q), 2))
B = [t for t in E + T if n not in t]
s = Solver(name="cadical195")
v = IDPool()


def var(a, b, x):
    return v.id((a, b, x))


def amo(l):
    for i, j in C(l, 2):
        s.add_clause([-i, -j])


def ex(l):
    s.add_clause(l)
    amo(l)


for a in range(2):
    for t in T + E:
        ex([var(a, t, x) for x in range(n)])
    for x in range(n):
        for e in E:
            ex([var(a, t, x) for t in [e] + T if set(e) <= set(t)])
        for i in range(q):
            for r in C([var(a, e, x) for e in E if i in e], 3 if q % 2 else 2):
                s.add_clause([-z for z in r])
    # Rename colours independently at the pair 01.
    for x, t in enumerate([t for t in T + E if {0, 1} <= set(t)]):
        s.add_clause([var(a, t, x)])
# A collision at one side forces the opposite sign from the other.
for t, u in C(B, 2):
    if len(set(t) & set(u)) != 1:
        continue
    b = v.id(("b", t, u))
    for a in range(2):
        for x in range(n):
            s.add_clause([-var(a, t, x), -var(a, u, x), b if a else -b])
print(q, s.nof_vars(), s.nof_clauses(), flush=True)

s.conf_budget(int(sys.argv[2]))
result = s.solve_limited()
print(result, s.accum_stats(), flush=True)
if result:
    m = set(s.get_model())
    for a in range(2):
        print(
            [
                " ".join(
                    "".join(format(i, "x") for i in t) for t in T if var(a, t, x) in m
                )
                for x in range(n)
            ]
        )
