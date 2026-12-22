#!/usr/bin/env python3
"""Pilot: Paarwort-Geruest ueber alle Schichten (Modell MP(q), q ungerade).

Objekt: n = q+2 Koordinaten; zu jedem Koordinatenpaar e ein Buendel aus q-1
Woertern mit Nullstellen genau e und Werten 1..q-1 sonst.  Notwendige
Bedingungen fuer die Woerter eines (q+2, q^4, q-1)_q-Codes, die mit einem
festen Codewort (Nullwort) an genau zwei Stellen uebereinstimmen
(T4_STRUKTUR_FABLE.md, Saetze 1 und 2):

  B   je Buendel und Spalte: die q-1 Woerter tragen alle Werte genau einmal;
  H   Buendel {A,B}, {A,B'}: je zwei Woerter stimmen ausserhalb an genau 0
      oder 2 Stellen ueberein (Horozykel-Regel);
  P2  zwei Punkte (x,c), (y,c') und A: genau 0 oder 2 Woerter mit Nullstelle
      A gehen durch beide (0 oder 2 Tangenten);
  D   disjunkte Paare: hoechstens 3 Uebereinstimmungen.

Symmetrie: der Wortindex im Buendel e ist der Wert an der kleinsten
Koordinate ausserhalb von e (ohne Verlust, wegen B).  Dazu Symbolnamen je
Spalte x >= 1 (abschaltbar mit --no-sym), siehe build().

Aufruf: pilot_mp.py Q [--no-p2] [--no-d] [--no-sym] [--conf N]
                   [--solver NAME] [--cnf DATEI] [--proof DATEI]
Ausgabe: eine Zeile mit Status (SAT / UNSAT / UNKNOWN), Konflikten, Zeit.
Ein SAT-Zeuge wird unabhaengig von der CNF nachgeprueft (mp_model.verify).
"""
import argparse
import sys
import time
from itertools import combinations as C

from pysat.solvers import Solver

from mp_model import verify


class F:
    def __init__(self):
        self.n = 0
        self.cl = []

    def new(self):
        self.n += 1
        return self.n

    def add(self, c):
        self.cl.append(c)

    def amo(self, lits):
        lits = list(lits)
        if len(lits) <= 6:
            for a, b in C(lits, 2):
                self.add([-a, -b])
            return
        s = [self.new() for _ in lits[:-1]]
        self.add([-lits[0], s[0]])
        for i in range(1, len(lits) - 1):
            self.add([-lits[i], s[i]])
            self.add([-s[i - 1], s[i]])
            self.add([-lits[i], -s[i - 1]])
        self.add([-lits[-1], -s[-1]])

    def exactly_one(self, lits):
        lits = list(lits)
        self.add(lits)
        self.amo(lits)

    def atmost(self, lits, k):
        lits = list(lits)
        if k >= len(lits):
            return
        if len(lits) <= 9:
            for bad in C(lits, k + 1):
                self.add([-z for z in bad])
            return
        n = len(lits)
        s = [[self.new() for _ in range(k)] for _ in range(n)]
        for i in range(n):
            self.add([-lits[i], s[i][0]])
            if i > 0:
                for j in range(k):
                    self.add([-s[i - 1][j], s[i][j]])
                for j in range(1, k):
                    self.add([-lits[i], -s[i - 1][j - 1], s[i][j]])
                self.add([-lits[i], -s[i - 1][k - 1]])

    def zero_or_two(self, lits):
        lits = list(lits)
        self.atmost(lits, 2)
        for a in lits:
            self.add([-a] + [b for b in lits if b != a])


def build(q, p2=True, dis=True, sym=True):
    f = F()
    n = q + 2
    N = list(range(n))
    vals = list(range(1, q))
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
    if sym:
        # Symbolnamen je Spalte x >= 1: im kleinsten Buendel e0, das 0 und x
        # meidet, hat das Wort lam (Wert lam an Spalte 0) auch an x den Wert
        # lam.  Ohne Verlust: Umbenennung der Symbole von Spalte x.
        for x in N[1:]:
            e0 = min((e for e in pairs if 0 not in e and x not in e),
                     key=sorted)
            for lam in vals:
                f.add([W[e0, lam, x, lam]])
    for e, e2 in C(pairs, 2):
        h = len(e & e2)
        R = [x for x in N if x not in e | e2]
        if h == 0 and (not dis or len(R) <= 3):
            continue
        for lam in vals:
            for mu in vals:
                g = []
                for x in R:
                    b = f.new()
                    g.append(b)
                    for c in vals:
                        f.add([-W[e, lam, x, c], -W[e2, mu, x, c], b])
                        if h == 1:
                            f.add([-b, -W[e, lam, x, c], W[e2, mu, x, c]])
                            f.add([-b, W[e, lam, x, c], -W[e2, mu, x, c]])
                if h == 1:
                    f.zero_or_two(g)
                else:
                    f.atmost(g, 3)
    if p2:
        for A in N:
            rest = [x for x in N if x != A]
            for x, y in C(rest, 2):
                for c in vals:
                    for c2 in vals:
                        lits = []
                        for B in rest:
                            if B in (x, y):
                                continue
                            e = frozenset((A, B))
                            for lam in vals:
                                a = f.new()
                                f.add([-W[e, lam, x, c], -W[e, lam, y, c2],
                                       a])
                                f.add([-a, W[e, lam, x, c]])
                                f.add([-a, W[e, lam, y, c2]])
                                lits.append(a)
                        f.zero_or_two(lits)
    return f, W, pairs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("--no-p2", action="store_true")
    ap.add_argument("--no-d", action="store_true")
    ap.add_argument("--no-sym", action="store_true")
    ap.add_argument("--conf", type=int, default=0)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--witness")
    ap.add_argument("--cnf", help="DIMACS-Datei schreiben")
    ap.add_argument("--proof", help="DRUP-Beweis schreiben (glucose4)")
    a = ap.parse_args()
    q = a.q
    f, W, pairs = build(q, not a.no_p2, not a.no_d, not a.no_sym)
    if a.cnf:
        with open(a.cnf, "w") as out:
            out.write("c pilot_mp.py q=%d p2=%d d=%d sym=%d\n" %
                      (q, not a.no_p2, not a.no_d, not a.no_sym))
            out.write("p cnf %d %d\n" % (f.n, len(f.cl)))
            for cl in f.cl:
                out.write(" ".join(map(str, cl)) + " 0\n")
    t0 = time.process_time()
    with Solver(name=a.solver, bootstrap_with=f.cl,
                with_proof=bool(a.proof)) as s:
        if a.conf:
            try:
                s.conf_budget(a.conf)
                res = s.solve_limited()
            except NotImplementedError:
                res = s.solve()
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
        extra = " zeuge_geprueft=%s" % verify(q, words, not a.no_p2,
                                               not a.no_d)
        if a.witness:
            with open(a.witness, "w") as out:
                for (e, lam) in sorted(words, key=lambda k: (sorted(k[0]),
                                                             k[1])):
                    w = words[e, lam]
                    out.write(" ".join(str(w.get(x, 0))
                                       for x in range(q + 2)) + "\n")
    print("MP q=%d p2=%d d=%d sym=%d solver=%s vars=%d clauses=%d status=%s "
          "conflicts=%s cpu=%.1fs%s" % (
              q, not a.no_p2, not a.no_d, not a.no_sym, a.solver, f.n,
              len(f.cl), status, st.get("conflicts"), dt, extra))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
