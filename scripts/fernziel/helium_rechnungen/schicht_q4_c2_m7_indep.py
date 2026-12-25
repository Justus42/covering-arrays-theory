#!/usr/bin/env python3
"""Independent cross-check for Part 3 (q=4, c=2, M>=7) using the original
schicht_sat.py xor_even matching encoding + ONLY the minimal 4-case symmetry breaking
(A1, A2, B1, B2) from pigeonhole + S_4 wr S_4 (NO extra F_2 breaking, NO mf variables).
"""
import sys
import time
import itertools
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
import networkx as nx

q, c, n, Q = 4, 2, 4, 16
WORDS = list(itertools.product(range(q), repeat=n))
W2I = {w: i for i, w in enumerate(WORDS)}
NW = len(WORDS)
PAIRS = list(itertools.combinations(range(n), 2))


def solve_indep(case, mt=7):
    f1 = (0, 0)
    f2 = (0, 1) if case[0] == 'A' else (1, 1)
    w1a = (0, 0, 0, 0)
    w1b = (0, 0, 0, 1) if case[1] == '1' else (0, 0, 1, 1)

    pool = IDPool(start_from=NW + 1)
    cl = []
    X = lambda i: i + 1
    mv = {}

    def xor_even(lits):
        acc = lits[0]
        for l in lits[1:]:
            z = pool.id()
            a = acc
            cl.extend([[-z, a, l], [-z, -a, -l], [z, -a, l], [z, a, -l]])
            acc = z
        cl.append([-acc])

    allm = []
    for I in PAIRS:
        fib = {}
        for i, w in enumerate(WORDS):
            fib.setdefault(tuple(w[j] for j in range(n) if j not in I), []).append(i)
        for key, lst in fib.items():
            xs = [X(i) for i in lst]
            cl.append(xs)
            cl.extend(CardEnc.atmost(xs, bound=1 + c, vpool=pool, encoding=EncType.seqcounter).clauses)
            ms = []
            for i in lst:
                v = pool.id()
                mv[(I, i)] = v
                ms.append(v)
                cl.append([-v, X(i)])
            xor_even(ms)
            allm.extend(ms)
    for i in range(NW):
        cl.extend(CardEnc.atmost([mv[(I, i)] for I in PAIRS], bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
    cl.extend(CardEnc.equals([X(i) for i in range(NW)], bound=Q + c, vpool=pool, encoding=EncType.totalizer).clauses)
    cl.extend(CardEnc.atleast(allm, bound=2 * mt, vpool=pool, encoding=EncType.totalizer).clauses)

    # Minimal 4-case symmetry breaking on I_0 = (2, 3):
    # F_1 = (0, 0) has EXACTLY {w1a, w1b}, both matched in I_0.
    # F_2 has size EXACTLY 2, both matched in I_0.
    for a in range(q):
        for b in range(q):
            w = (0, 0, a, b)
            wi = W2I[w]
            if w in (w1a, w1b):
                cl.append([X(wi)])
                cl.append([mv[((2, 3), wi)]])
            else:
                cl.append([-X(wi)])
    f2_words = [W2I[(f2[0], f2[1], a, b)] for a in range(q) for b in range(q)]
    cl.extend(CardEnc.equals([X(i) for i in f2_words], bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)
    cl.extend(CardEnc.equals([mv[((2, 3), i)] for i in f2_words], bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)

    t0 = time.time()
    with Solver(name='cadical195', bootstrap_with=cl) as s:
        r = s.solve()
        dt = time.time() - t0
        if r is True:
            mdl = set(v for v in s.get_model() if v > 0)
            S = [WORDS[i] for i in range(NW) if X(i) in mdl]
            Gr = nx.Graph()
            Gr.add_nodes_from(range(len(S)))
            for I in PAIRS:
                fb = {}
                for k, x in enumerate(S):
                    fb.setdefault(tuple(x[j] for j in range(n) if j not in I), []).append(k)
                assert len(fb) == Q
                for l in fb.values():
                    for a, b in itertools.combinations(l, 2):
                        Gr.add_edge(a, b)
            Mx = len(nx.max_weight_matching(Gr, maxcardinality=True))
            print(f"[INDEP xor_even] q=4 c=2 M>={mt} case={case}: SAT M={Mx} [{dt:.2f}s]", flush=True)
        else:
            print(f"[INDEP xor_even] q=4 c=2 M>={mt} case={case}: UNSAT [{dt:.2f}s]", flush=True)


if __name__ == '__main__':
    cases = sys.argv[1:] if len(sys.argv) > 1 else ['A1', 'A2', 'B1', 'B2']
    for c_name in cases:
        solve_indep(c_name, 7)
