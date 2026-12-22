"""Einzelfaerbung c_P (q = 11) als SAT mit vorgegebener Teilbelegung.

Eingabe je Zeile: Kennung, dann 220 Objektfarben (-1 = frei); Objekte wie in
common.hpp (55 Paare, dann 165 Tripel). Modell wie Astra general.py (eine Seite):
genau eine Farbe je Objekt, je (Paar e, Farbe X) genau ein Objekt S ⊇ e mit X,
Restgrad <= 2 je (Punkt, Farbe). Nur Messung (Konfliktbudget, deterministisch)."""
import sys, time
from itertools import combinations
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical195

n, NC = 11, 10
pairs = list(combinations(range(n), 2))
triples = list(combinations(range(n), 3))
objs = [frozenset(p) for p in pairs] + [frozenset(t) for t in triples]


def model(fixed):
    pool = IDPool()
    v = lambda o, X: pool.id((o, X))
    cnf = CNF()
    for o in range(len(objs)):
        lits = [v(o, X) for X in range(NC)]
        cnf.extend(CardEnc.equals(lits, 1, vpool=pool, encoding=EncType.pairwise).clauses)
    for e in pairs:
        se = set(e)
        over = [o for o, S in enumerate(objs) if se <= S]
        assert len(over) == 10
        for X in range(NC):
            cnf.extend(CardEnc.equals([v(o, X) for o in over], 1, vpool=pool, encoding=EncType.pairwise).clauses)
    for A in range(n):
        at = [i for i, p in enumerate(pairs) if A in p]
        for X in range(NC):
            for a, b, c in combinations(at, 3):
                cnf.append([-v(a, X), -v(b, X), -v(c, X)])
    for o, X in enumerate(fixed):
        if X >= 0:
            cnf.append([v(o, X)])
    return cnf, v


budget = int(sys.argv[1]) if len(sys.argv) > 1 else 100000  # Konfliktbudget
for line in sys.stdin:
    f = line.split()
    key, fixed = f[0], list(map(int, f[1:]))
    cnf, v = model(fixed)
    t0 = time.time()
    with Cadical195(bootstrap_with=cnf.clauses) as s:
        s.conf_budget(int(budget))
        r = s.solve_limited()
        st = s.accum_stats()
        if r:
            m = set(x for x in s.get_model() if x > 0)
            col = [next(X for X in range(NC) if v(o, X) in m) for o in range(len(objs))]
            sizes = sorted(sum(1 for o in range(55, 220) if col[o] == X) for X in range(NC))
            print(key, "SAT", round(time.time() - t0, 1), "s, Klassengroessen", sizes, flush=True)
            print("FARBUNG", key, " ".join(map(str, col)), flush=True)
        else:
            print(key, "UNSAT" if r is False else "UNKNOWN", round(time.time() - t0, 1), "s", st.get("conflicts"), flush=True)
