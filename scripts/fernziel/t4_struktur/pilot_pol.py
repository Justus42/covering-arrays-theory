#!/usr/bin/env python3
"""Pilot: Geruest einer Schicht (Opus, scripts/fernziel/t4_sat/encode.py,
Modell skel) mit Zusatzklauseln aus T4_STRUKTUR_FABLE.md, Abschnitt 5.

Zusaetze (q ungerade), alle Folgerungen aus der Existenz der Laguerre-Ebene:

  def    volle Definition der Uebereinstimmungsbits (g <=> gleiche Werte);
         keine neue Aussage, nur Voraussetzung fuer "genau eins";
  pol    Pol einer Sekante: zu A und {C,D} genau ein B = pol_A(CD) ausserhalb
         {A,C,D}; fuer festes (A,B) bilden die {C,D} mit Pol B ein perfektes
         Matching von K - {A,B}.  Genau-eins-Regel in der Ableitung in (A,0):
         x_AB und x_ACD (B nicht in CD) stimmen an genau einer weiteren
         Stelle ueberein oder B ist der Pol; x_ACD und x_AC'D' (disjunkt)
         stimmen an genau einer weiteren Stelle ueberein oder haben
         denselben Pol;
  trans  Beruehrtransitivitaet in Punkten (P,X) ausserhalb des Bogens: fuer
         drei Woerter mit gleichem Wert an P ist "keine weitere
         Uebereinstimmung" transitiv.

Aufruf: pilot_pol.py Q --sym S --case K [--add def,pol,trans] [--conf N]
"""
import argparse
import importlib.util
import os
import sys
import time
from itertools import combinations as C

from pysat.solvers import Solver

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "encode", os.path.join(HERE, "..", "t4_sat", "encode.py"))
encode = importlib.util.module_from_spec(spec)
spec.loader.exec_module(encode)


def augment(f, info, q, add):
    coords = list(range(q + 1))
    words = info["words"]
    w = info["w"]
    vals = range(1, q)
    gbit = {}

    def G(S, T, x):
        """Bit 'S und T gleich an x' mit voller Definition."""
        key = (S, T, x) if sorted(S) < sorted(T) or (
            sorted(S) == sorted(T)) else (T, S, x)
        if key in gbit:
            return gbit[key]
        a, b = key[0], key[1]
        name = ("g", tuple(sorted(a)), tuple(sorted(b)), x)
        name2 = ("g", tuple(sorted(b)), tuple(sorted(a)), x)
        if name in f.names:
            g = f.names[name]
            fresh = False
        elif name2 in f.names:
            g = f.names[name2]
            fresh = False
        else:
            g = f.new()
            fresh = True
        for c in vals:
            if fresh:
                f.add([-w(a, x, c), -w(b, x, c), g])
            f.add([-g, -w(a, x, c), w(b, x, c)])
            f.add([-g, w(a, x, c), -w(b, x, c)])
        gbit[key] = g
        return g

    if "pol" in add:
        pol = {}
        for A in coords:
            rest = [x for x in coords if x != A]
            for Cc, D in C(rest, 2):
                lits = []
                for B in rest:
                    if B in (Cc, D):
                        continue
                    pol[A, frozenset((Cc, D)), B] = f.new()
                    lits.append(pol[A, frozenset((Cc, D)), B])
                f.exactly_one(lits)
            for B in rest:
                for Cc in rest:
                    if Cc == B:
                        continue
                    f.exactly_one([pol[A, frozenset((Cc, D)), B]
                                   for D in rest if D not in (B, Cc)])
            # Tangente x_AB gegen Sekante x_ACD
            for B in rest:
                S = frozenset((A, B))
                for Cc, D in C(rest, 2):
                    if B in (Cc, D):
                        continue
                    T = frozenset((A, Cc, D))
                    out = [x for x in coords if x not in S | T]
                    gs = [G(S, T, x) for x in out]
                    p = pol[A, frozenset((Cc, D)), B]
                    f.add([p] + gs)
                    for g in gs:
                        f.add([-p, -g])
            # zwei Sekanten ohne gemeinsamen Bogenpunkt ausser A
            secs = [frozenset(e) for e in C(rest, 2)]
            for e1, e2 in C(secs, 2):
                if e1 & e2:
                    continue
                S, T = frozenset(e1 | {A}), frozenset(e2 | {A})
                out = [x for x in coords if x not in S | T]
                gs = [G(S, T, x) for x in out]
                for B in rest:
                    if B in e1 or B in e2:
                        continue
                    p1, p2 = pol[A, e1, B], pol[A, e2, B]
                    for g in gs:
                        f.add([-p1, -p2, -g])
                    f.add([-p1, p2] + gs)
                    f.add([p1, -p2] + gs)
                # Pol von e1 in e2 (oder umgekehrt): nicht parallel
                f_extra = [pol[A, e1, B] for B in e2] + \
                          [pol[A, e2, B] for B in e1]
                for p in f_extra:
                    f.add([-p] + gs)
    if "trans" in add:
        for P in coords:
            ws = [S for S in words if P not in S]
            par = {}

            def PAR(S, T):
                key = (S, T) if (S, T) in par or (T, S) not in par else (T, S)
                if key in par:
                    return par[key]
                if S & T:
                    par[S, T] = None        # gemeinsame Nullstelle
                    return None
                d = f.new()
                gP = G(S, T, P)
                out = [x for x in coords if x not in S | T and x != P]
                gs = [G(S, T, x) for x in out]
                f.add([-d, gP])
                for g in gs:
                    f.add([-d, -g])
                f.add([-gP, d] + gs)        # genau eins: parallel oder treffen
                par[S, T] = d
                return d
            for S, T, U in C(ws, 3):
                a, b, c = PAR(S, T), PAR(T, U), PAR(S, U)
                for x, y, z in ((a, b, c), (a, c, b), (b, c, a)):
                    if x is None or y is None:
                        continue
                    f.add([-x, -y] + ([z] if z is not None else []))
    elif "def" in add:
        for name, g in list(f.names.items()):
            if name[0] == "g":
                S, T, x = frozenset(name[1]), frozenset(name[2]), name[3]
                for c in vals:
                    f.add([-g, -w(S, x, c), w(T, x, c)])
                    f.add([-g, w(S, x, c), -w(T, x, c)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("--sym", type=int, default=4)
    ap.add_argument("--case", type=int, default=0)
    ap.add_argument("--add", default="")
    ap.add_argument("--conf", type=int, default=0)
    ap.add_argument("--solver", default="cadical195")
    a = ap.parse_args()
    f, info, _ = encode.build(["skel", str(a.q), "--sym", str(a.sym),
                               "--case", str(a.case)])
    n0 = len(f.clauses)
    add = set(x for x in a.add.split(",") if x)
    if add:
        augment(f, info, a.q, add)
    t0 = time.process_time()
    with Solver(name=a.solver, bootstrap_with=f.clauses) as s:
        if a.conf:
            s.conf_budget(a.conf)
            res = s.solve_limited()
        else:
            res = s.solve()
        st = s.accum_stats() or {}
    dt = time.process_time() - t0
    status = {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[res]
    print("skel q=%d sym=%d case=%d add=%s vars=%d clauses=%d (+%d) "
          "status=%s conflicts=%s cpu=%.1fs" %
          (a.q, a.sym, a.case, ",".join(sorted(add)) or "-", f.n,
           len(f.clauses), len(f.clauses) - n0, status,
           st.get("conflicts"), dt))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
