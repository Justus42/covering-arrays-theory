#!/usr/bin/env python3
"""Entscheidung (SAT, CaDiCaL): gibt es eine Schicht S in [q]^q, |S| = q^(q-2)+c, mit M(S) >= m?
Kodierung wie schicht_cpsat.py: m_{I,w} (w ueber Richtung I gematcht), Faserparitaet gerade,
Faserbelegung = 1 + e_{I,z}, sum_z e_{I,z} = c, Matchkanten je Faser <= e_{I,z}.
Aufruf: schicht_sat.py q c m   (Zeitgrenze von aussen, z. B. timeout)   (gibt bei SAT die Schicht aus und prueft M mit networkx)"""
import sys, itertools, time
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
import networkx as nx

q, c, mt = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
T = float(sys.argv[4]) if len(sys.argv) > 4 else 600
n = q; Q = q ** (n - 2)
words = list(itertools.product(range(q), repeat=n)); NW = len(words)
pairs = list(itertools.combinations(range(n), 2))
pool = IDPool(start_from=NW + 1); cl = []
X = lambda i: i + 1
mv = {}
def xor_even(lits):
    # Paritaet gerade ueber Kette von Hilfsvariablen
    acc = lits[0]
    for l in lits[1:]:
        z = pool.id(); a = acc
        cl.extend([[-z, a, l], [-z, -a, -l], [z, -a, l], [z, a, -l]]); acc = z
    cl.append([-acc])
allm = []
for I in pairs:
    fib = {}
    for i, w in enumerate(words):
        fib.setdefault(tuple(w[j] for j in range(n) if j not in I), []).append(i)
    for key, lst in fib.items():
        xs = [X(i) for i in lst]
        cl.append(xs)                                    # Surjektivitaet
        # Belegung <= 1 + c
        cl.extend(CardEnc.atmost(xs, bound=1 + c, vpool=pool, encoding=EncType.seqcounter).clauses)
        ms = []
        for i in lst:
            v = pool.id(); mv[(I, i)] = v; ms.append(v); cl.append([-v, X(i)])
        xor_even(ms)
        allm.extend(ms)
    # Gesamtueberschuss je Richtung: sum x = Q + c ist global; Faser-Ueberschuss automatisch
for i in range(NW):
    cl.extend(CardEnc.atmost([mv[(I, i)] for I in pairs], bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
cl.extend(CardEnc.equals([X(i) for i in range(NW)], bound=Q + c, vpool=pool, encoding=EncType.totalizer).clauses)
cl.extend(CardEnc.atleast(allm, bound=2 * mt, vpool=pool, encoding=EncType.totalizer).clauses)
cl.append([X(0)])                                        # Symmetriebruch: 0...0 in S
t0 = time.time()
with Solver(name='cadical153', bootstrap_with=cl) as s:
    r = s.solve()
    dt = time.time() - t0
    if r is True:
        mdl = set(v for v in s.get_model() if v > 0)
        S = [words[i] for i in range(NW) if X(i) in mdl]
        Gr = nx.Graph(); Gr.add_nodes_from(range(len(S)))
        for I in pairs:
            fb = {}
            for k, x in enumerate(S): fb.setdefault(tuple(x[j] for j in range(n) if j not in I), []).append(k)
            assert len(fb) == Q
            for l in fb.values():
                for a, b in itertools.combinations(l, 2): Gr.add_edge(a, b)
        Mx = len(nx.max_weight_matching(Gr, maxcardinality=True))
        print(f"q={q} c={c} M>={mt}: SAT, Zeuge mit M={Mx} [{dt:.0f}s]  S={S}")
    elif r is False:
        print(f"q={q} c={c} M>={mt}: UNSAT [{dt:.0f}s]")
    else:
        print(f"q={q} c={c} M>={mt}: offen nach {T:.0f}s")
