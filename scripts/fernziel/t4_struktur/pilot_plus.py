#!/usr/bin/env python3
"""Pilot: eine Seite des Paarwort-Geruests (Modell MP+(q), q ungerade).

Wie MP(q) (pilot_mp.py), aber mit nur h = (q-1)/2 Symbolen je Spalte und h
Woertern je Buendel, und mit der schaerferen Regel

  H+  Buendel {A,B}, {A,B'}: je zwei Woerter stimmen an genau 2 der q-1
      gemeinsamen Stellen ueberein.

Zwei Kopien einer Loesung von MP+(q) auf disjunkten Symbolhaelften geben
eine Loesung von B, H, P2 des vollen Geruests (T4_STRUKTUR_FABLE.md,
Teil 2, Punkt 1).  Die Umkehrung gilt nicht: MP+(q) setzt voraus, dass die
Seiten aller q+2 Sichten uebereinstimmen.  HL(q) liefert fuer
q = 3 (mod 4) eine Loesung (Woerter mit quadratischem lam).

Aufruf: pilot_plus.py Q [--d] [--conf N] [--solver NAME]
                     [--cnf DATEI] [--proof DATEI]
--d nimmt die Regel D (disjunkte Paare, hoechstens 3) dazu.  --dmax 5 ist
die Positivkontrolle dieser Klauseln: HL(7) hat hoechstens 5 gleiche Stellen.
"""
import argparse
import sys
import time
from itertools import combinations as C

from pysat.solvers import Solver

import mp_model
from pilot_mp import F


def build(q, dis=False, dmax=3):
    f = F()
    n = q + 2
    N = list(range(n))
    h = (q - 1) // 2
    vals = list(range(1, h + 1))
    pairs = [frozenset(e) for e in C(N, 2)]
    W = {}
    for e in pairs:
        for lam in vals:
            for x in N:
                if x not in e:
                    for c in vals:
                        W[e, lam, x, c] = f.new()
    for e in pairs:
        ref = min(x for x in N if x not in e)
        for lam in vals:
            f.add([W[e, lam, ref, lam]])
            for x in N:
                if x not in e:
                    f.exactly_one([W[e, lam, x, c] for c in vals])
        for x in N:
            if x not in e:
                for c in vals:
                    f.exactly_one([W[e, lam, x, c] for lam in vals])
    for x in N[1:]:
        e0 = min((e for e in pairs if 0 not in e and x not in e), key=sorted)
        for lam in vals:
            f.add([W[e0, lam, x, lam]])
    for e, e2 in C(pairs, 2):
        k = len(e & e2)
        R = [x for x in N if x not in e | e2]
        if k == 0 and (not dis or len(R) <= dmax):
            continue
        for lam in vals:
            for mu in vals:
                g = []
                for x in R:
                    b = f.new()
                    g.append(b)
                    for c in vals:
                        f.add([-W[e, lam, x, c], -W[e2, mu, x, c], b])
                        if k == 1:
                            f.add([-b, -W[e, lam, x, c], W[e2, mu, x, c]])
                            f.add([-b, W[e, lam, x, c], -W[e2, mu, x, c]])
                if k == 1:
                    f.atmost(g, 2)
                    for a in g:                      # mindestens zwei
                        f.add([b for b in g if b != a])
                else:
                    f.atmost(g, dmax)
    return f, W


def verify(q, words, dis, dmax=3):
    h = (q - 1) // 2
    vals = set(range(1, h + 1))
    for e in {e for e, _ in words}:
        for x in range(q + 2):
            if x not in e:
                assert {words[e, lam][x] for lam in vals} == vals
    for (k1, w1), (k2, w2) in C(words.items(), 2):
        k = len(k1[0] & k2[0])
        a = sum(1 for x in w1 if x in w2 and w1[x] == w2[x])
        assert (k == 2 and a == 0) or (k == 1 and a == 2) or \
            (k == 0 and (a <= dmax or not dis))
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("--d", action="store_true")
    ap.add_argument("--dmax", type=int, default=3,
                    help="Schranke in D (Vorgabe 3; 5 ist Positivkontrolle)")
    ap.add_argument("--conf", type=int, default=0)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--witness")
    ap.add_argument("--cnf", help="DIMACS-Datei schreiben")
    ap.add_argument("--proof", help="DRUP-Beweis schreiben (glucose4)")
    a = ap.parse_args()
    q = a.q
    f, W = build(q, a.d, a.dmax)
    if a.cnf:
        with open(a.cnf, "w") as out:
            out.write("c pilot_plus.py q=%d d=%d dmax=%d\n" %
                      (q, a.d, a.dmax))
            out.write("p cnf %d %d\n" % (f.n, len(f.cl)))
            for cl in f.cl:
                out.write(" ".join(map(str, cl)) + " 0\n")
    t0 = time.process_time()
    with Solver(name=a.solver, bootstrap_with=f.cl,
                with_proof=bool(a.proof)) as s:
        if a.conf:
            s.conf_budget(a.conf)
            res = s.solve_limited()
        else:
            res = s.solve()
        st = s.accum_stats() or {}
        model = s.get_model() if res else None
        if a.proof and res is False:
            with open(a.proof, "w") as out:
                for line in s.get_proof():
                    out.write(line + "\n")
    dt = time.process_time() - t0
    status = {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[res]
    extra = ""
    if res:
        pos = set(v for v in model if v > 0)
        words = {}
        for (e, lam, x, c), v in W.items():
            if v in pos:
                words.setdefault((e, lam), {})[x] = c
        extra = " zeuge_geprueft=%s" % verify(q, words, a.d, a.dmax)
        # zwei Kopien auf disjunkten Symbolhaelften: Regeln des vollen
        # Geruests mit dem unabhaengigen Pruefer
        h = (q - 1) // 2
        full = dict(words)
        for (e, lam), w in words.items():
            full[e, lam + h] = {x: c + h for x, c in w.items()}
        bad, dmax = mp_model.violations(q, full)
        extra += " verdoppelt_B/H/P2/D=%d/%d/%d/%d" % (
            bad["B"], bad["H"], bad["P2"], bad["D"])
        if a.witness:
            with open(a.witness, "w") as out:
                for (e, lam) in sorted(words, key=lambda k: (sorted(k[0]),
                                                             k[1])):
                    w = words[e, lam]
                    out.write(" ".join(str(w.get(x, 0))
                                       for x in range(q + 2)) + "\n")
    print("MP+ q=%d d=%d dmax=%d solver=%s vars=%d clauses=%d status=%s "
          "conflicts=%s cpu=%.1fs%s" % (q, a.d, a.dmax, a.solver, f.n,
                                        len(f.cl), status,
                           st.get("conflicts"), dt, extra))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
