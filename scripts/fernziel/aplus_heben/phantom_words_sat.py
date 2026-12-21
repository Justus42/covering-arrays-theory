#!/usr/bin/env python3
"""phantom_words_sat.py -- zweites, unabhaengiges Programm zu phantom_grid_sat.py.

Andere Kodierung: eine Boolesche Variable je Wort w in [q]^k (Wort gewaehlt oder nicht),
Zaehlbedingung je Spaltenpaar und Tupel als Totalizer 'genau', anderer Loeser (Glucose 4).
Frage (t = 2): Gibt es eine Menge L von Woertern, x = 0 nicht in L, so dass jedes
Paar-Tupel genau einmal vorkommt, das Nulltupel genau 1 + m mal (m = 1 Phantom,
m = 2 Doppelphantom)? Wiederholte Woerter: fuer m = 1 ausgeschlossen (ein doppeltes
Wort verdoppelt ein Nicht-Null-Tupel); fuer m = 2 ebenso, da nur das Nulltupel
mehrfach vorkommen darf und w != 0 ein Nicht-Null-Paar-Tupel hat (k >= 3).
Normierung wie dort: die q Woerter mit w_0 = 1 sind (1, b, tau_{r_2}(b), ..., tau_{r_{k-1}}(b)).
Aufruf: phantom_words_sat.py k q m r2,...,r_{k-1}
"""
import sys, itertools, time
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Glucose4

def tau(r, b):
    if r == 0 or b not in (0, r): return b
    return r if b == 0 else 0

def main():
    k, q, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    pat = list(map(int, sys.argv[4].split(',')))
    assert len(pat) == k - 2
    words = [w for w in itertools.product(range(q), repeat=k) if any(w)]
    pool = IDPool()
    X = {w: pool.id(w) for w in words}
    clauses = []
    for i, j in itertools.combinations(range(k), 2):
        bucket = {}
        for w in words:
            bucket.setdefault((w[i], w[j]), []).append(X[w])
        for (a, b), lits in bucket.items():
            need = 1 + m if (a, b) == (0, 0) else 1
            clauses += CardEnc.equals(lits=lits, bound=need, vpool=pool, encoding=EncType.totalizer).clauses
    forced = [(1, b) + tuple(tau(r, b) for r in pat) for b in range(q)]
    for w in forced: clauses.append([X[w]])
    # alle anderen Woerter mit w_0 = 1, w_1 = b sind dann durch 'genau einmal' ausgeschlossen
    t0 = time.time()
    with Glucose4(bootstrap_with=clauses) as s:
        res = s.solve()
        print(f"k={k} q={q} m={m} pat={tuple(pat)} words={len(words)} clauses={len(clauses)} -> {'SAT' if res else 'UNSAT'} ({time.time()-t0:.1f}s)", flush=True)
        if res:
            mod = set(l for l in s.get_model() if l > 0)
            for w in words:
                if X[w] in mod: print('  ', ''.join(map(str, w)))

if __name__ == '__main__':
    main()
