#!/usr/bin/env python3
"""Pilot: binaerer Quotient BIN(q) fuer q = 1 (mod 4).

Gesucht: eine Funktion t auf den 3-Mengen einer (q+2)-Menge N mit Werten in
{0,1}, so dass
  (i)  jedes Paar {A,B} in gerade vielen Tripeln mit t = 1 liegt;
  (ii) fuer A und B != B' gilt t(A,B,C) != t(A,B',C) fuer genau (q-1)/2 der
       q-1 Stellen C ausserhalb {A,B,B'}.
Gleichwertig: jede Schnittmatrix C_A = ((-1)^t(A,B,C))_{B,C} ist eine
symmetrische Konferenzmatrix der Ordnung q+1 (T4_STRUKTUR_FABLE.md, Teil 2,
Punkt 1).  Notwendig fuer Loesungen von MP+(q), die ueber einer abelschen
Gruppe gerader Ordnung entwickelt sind.

Aufruf: pilot_bin.py Q [--conf N] [--witness DATEI]
"""
import argparse
import sys
import time
from itertools import combinations as C

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def build(q):
    n = q + 2
    h = (q - 1) // 2
    N = range(n)
    T = {frozenset(s): k + 1 for k, s in enumerate(C(N, 3))}
    top = len(T)
    cl = []

    def xor(a, b):
        nonlocal top
        top += 1
        z = top
        cl.extend([[-z, a, b], [-z, -a, -b], [z, -a, b], [z, a, -b]])
        return z
    for A, B in C(N, 2):                 # (i) gerade Paargrade
        acc = None
        for X in N:
            if X in (A, B):
                continue
            v = T[frozenset((A, B, X))]
            acc = v if acc is None else xor(acc, v)
        cl.append([-acc])
    for A in N:                          # (ii)
        rest = [x for x in N if x != A]
        for B, B2 in C(rest, 2):
            ds = [xor(T[frozenset((A, B, X))], T[frozenset((A, B2, X))])
                  for X in rest if X not in (B, B2)]
            enc = CardEnc.equals(lits=ds, bound=h, top_id=top,
                                 encoding=EncType.seqcounter)
            top = max(top, enc.nv)
            cl.extend(enc.clauses)
    return cl, T, top


def verify(q, t):
    n = q + 2
    h = (q - 1) // 2
    N = range(n)
    g = lambda *s: t[frozenset(s)]
    for A, B in C(N, 2):
        assert sum(g(A, B, X) for X in N if X not in (A, B)) % 2 == 0
    for A in N:
        rest = [x for x in N if x != A]
        for B, B2 in C(rest, 2):
            assert sum(g(A, B, X) != g(A, B2, X)
                       for X in rest if X not in (B, B2)) == h
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("--conf", type=int, default=0)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--witness")
    a = ap.parse_args()
    cl, T, top = build(a.q)
    t0 = time.process_time()
    with Solver(name=a.solver, bootstrap_with=cl) as s:
        if a.conf:
            s.conf_budget(a.conf)
            res = s.solve_limited()
        else:
            res = s.solve()
        st = s.accum_stats() or {}
        model = s.get_model() if res else None
    dt = time.process_time() - t0
    status = {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[res]
    extra = ""
    if res:
        pos = set(v for v in model if v > 0)
        t = {s: int(v in pos) for s, v in T.items()}
        ones = sorted(tuple(sorted(s)) for s, v in t.items() if v)
        deg = {}
        for s in ones:
            for e in C(s, 2):
                deg[e] = deg.get(e, 0) + 1
        hist = {}
        for e in C(range(a.q + 2), 2):
            d = deg.get(e, 0)
            hist[d] = hist.get(d, 0) + 1
        extra = " zeuge_geprueft=%s tripel=%d paargrade=%s" % (
            verify(a.q, t), len(ones), dict(sorted(hist.items())))
        if a.witness:
            with open(a.witness, "w") as out:
                for s in ones:
                    out.write("%d %d %d\n" % s)
    print("BIN q=%d vars=%d clauses=%d status=%s conflicts=%s cpu=%.1fs%s"
          % (a.q, top, len(cl), status, st.get("conflicts"), dt, extra))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
