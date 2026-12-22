#!/usr/bin/env python3
"""Pilot: MP+(q), entwickelt ueber einer abelschen Gruppe G der Ordnung
h = (q-1)/2.

Gesucht: Potentiale phi_e : N - e -> G fuer jedes Paar e der (q+2)-Menge N,
so dass fuer |e & e'| = 1 die Differenz phi_e - phi_e' auf den q-1
gemeinsamen Stellen jedes Gruppenelement genau zweimal annimmt.  Die Woerter
g + phi_e (g in G) erfuellen dann MP+(q), zwei Kopien davon die Regeln B, H,
P2 des vollen Geruests.  HL(q) ist fuer q = 3 (mod 4) von dieser Form
(G = Quadrate von F_q^*).

Eichung ohne Verlust: phi_e ist 0 an der kleinsten Stelle ausserhalb e
(Konstante je Buendel); fuer jede Spalte x >= 1 ist phi_{e0}(x) = 0 im
kleinsten Buendel e0, das 0 und x meidet (Konstante je Spalte).

Aufruf: pilot_grp.py Q GRUPPE [--cyc] [--conf N]   GRUPPE z. B. 4, 2x2, 6

--cyc verlangt zusaetzlich phi_{e+1}(x+1) = phi_e(x) (Drehung der q+2
Koordinaten); dann entfaellt die Eichung je Spalte.
"""
import argparse
import sys
import time
from itertools import combinations as C
from itertools import product

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def group(spec):
    mods = [int(m) for m in spec.split("x")]
    els = list(product(*[range(m) for m in mods]))
    idx = {e: k for k, e in enumerate(els)}

    def sub(a, b):
        return idx[tuple((x - y) % m for x, y, m in zip(els[a], els[b],
                                                         mods))]
    return len(els), sub


def build(q, spec, cyc=False):
    h, sub = group(spec)
    assert 2 * h + 1 == q
    n = q + 2
    N = list(range(n))
    pairs = [frozenset(e) for e in C(N, 2)]
    top = 0
    P = {}
    cl = []
    if cyc:
        # phi_{e+1}(x+1) = phi_e(x): Variablen je Bahn der Drehung x -> x+1
        orb = {}
        for e in pairs:
            for x in N:
                if x in e:
                    continue
                key = min((tuple(sorted((a + s) % n for a in e)),
                           (x + s) % n) for s in range(n))
                if key not in orb:
                    vs = []
                    for g in range(h):
                        top += 1
                        vs.append(top)
                    orb[key] = vs
                    cl.append(vs)
                    cl.extend([-a, -b] for a, b in C(vs, 2))
                for g in range(h):
                    P[e, x, g] = orb[key][g]
        for d in range(1, n // 2 + 1):       # Konstante je Buendelbahn
            cl.append([P[frozenset((0, d)), min(x for x in N
                                                if x not in (0, d)), 0]])
    else:
        for e in pairs:
            for x in N:
                if x not in e:
                    vs = []
                    for g in range(h):
                        top += 1
                        P[e, x, g] = top
                        vs.append(top)
                    cl.append(vs)
                    cl.extend([-a, -b] for a, b in C(vs, 2))
            cl.append([P[e, min(x for x in N if x not in e), 0]])
        for x in N[1:]:
            e0 = min((e for e in pairs if 0 not in e and x not in e),
                     key=sorted)
            cl.append([P[e0, x, 0]])
    for e, e2 in C(pairs, 2):
        if len(e & e2) != 1:
            continue
        R = [x for x in N if x not in e | e2]
        D = {}
        for x in R:
            ds = []
            for g in range(h):
                top += 1
                D[x, g] = top
                ds.append(top)
            cl.extend([-a, -b] for a, b in C(ds, 2))
            for a in range(h):
                for b in range(h):
                    cl.append([-P[e, x, a], -P[e2, x, b], D[x, sub(a, b)]])
        for g in range(h):
            enc = CardEnc.equals(lits=[D[x, g] for x in R], bound=2,
                                 top_id=top, encoding=EncType.seqcounter)
            top = max(top, enc.nv)
            cl.extend(enc.clauses)
    return cl, P, top, h, sub


def verify(q, phi, h, sub):
    for (e, f1), (e2, f2) in C(phi.items(), 2):
        if len(e & e2) != 1:
            continue
        cnt = [0] * h
        for x in f1:
            if x in f2:
                cnt[sub(f1[x], f2[x])] += 1
        assert cnt == [2] * h
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("group")
    ap.add_argument("--conf", type=int, default=0)
    ap.add_argument("--cyc", action="store_true",
                    help="nur Loesungen, die unter x -> x+1 mod q+2 fest "
                    "bleiben")
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--witness")
    a = ap.parse_args()
    cl, P, top, h, sub = build(a.q, a.group, a.cyc)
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
        phi = {}
        for (e, x, g), v in P.items():
            if v in pos:
                phi.setdefault(e, {})[x] = g
        extra = " zeuge_geprueft=%s" % verify(a.q, phi, h, sub)
        if a.witness:
            with open(a.witness, "w") as out:
                for e in sorted(phi, key=sorted):
                    out.write(" ".join("." if x in e else str(phi[e][x])
                                       for x in range(a.q + 2)) + "\n")
    print("GRP q=%d G=%s cyc=%d vars=%d clauses=%d status=%s conflicts=%s "
          "cpu=%.1fs%s" % (a.q, a.group, a.cyc, top, len(cl), status,
                           st.get("conflicts"), dt, extra))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
