"""A2: Hebungen ebener (p-1)-Boegen zu p-Boegen in PG(3,p).

Ein p-Bogen K in PG(3,p) mit Punkt P0 = e4 projiziert von P0 auf einen (p-1)-Bogen A in PG(2,p).
Umgekehrt ist K = {e4} u {(a, lam_a) : a in A}. Normierung: w -> w + l(x,y,z), w -> c w
(Stabilisator von e4 und der Projektion) erlaubt lam = 0 auf e1, e2, e3 und lam = 1 auf (1,1,1).
Vollstaendige Rueckverfolgung ueber die restlichen p-5 Werte.
Aufruf: python3 a2_hebung.py p   -> fuer jede Klasse aus A1 (ausserhalb von Kegelschnitten) und
zur Kontrolle fuer einen Kegelschnittbogen: Zahl der Hebungen, davon auf einer Normkurve.
"""
import sys
import itertools
from geom import det, norm, frame_map, apply, points, on_conic
import a1_ebene
from normkurve import on_twisted_cubic


def to_frame(A, p):
    for q4 in itertools.permutations(A, 4):
        g = frame_map(q4, p)
        if g is not None:
            img = [norm(apply(g, v, p), p) for v in A]
            fr = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
            rest = [v for v in img if v not in fr]
            return fr + sorted(rest)
    raise ValueError


def lifts(A, p):
    A = to_frame(A, p)
    fixed = [A[0] + (0,), A[1] + (0,), A[2] + (0,), A[3] + (1,)]
    rest = A[4:]
    out = []

    def ok(newpt, chosen):
        for tri in itertools.combinations(chosen, 3):
            if det([newpt, *tri], p) == 0:
                return False
        return True

    def rec(chosen, i):
        if i == len(rest):
            out.append([(0, 0, 0, 1)] + list(chosen))
            return
        for lam in range(p):
            v = rest[i] + (lam,)
            if ok(v, chosen):
                chosen.append(v)
                rec(chosen, i + 1)
                chosen.pop()

    rec(fixed, 0)
    return out


def main():
    p = int(sys.argv[1])
    pts, idx, lm, res = a1_ebene.search(p, p - 1)
    non = {}
    con = None
    for a in res:
        P = [pts[i] for i in a]
        if on_conic(P, p):
            if con is None:
                con = P
        else:
            non.setdefault(a1_ebene.canon(P, p), True)
    print(f"A2 p={p}: Klassen ebener (p-1)-Boegen ausserhalb von Kegelschnitten: {len(non)}")
    tot = 0
    for c in sorted(non):
        L = lifts(list(c), p)
        tc = sum(1 for K in L if on_twisted_cubic(K, p))
        tot += len(L)
        print(f"  Klasse {list(c)[:6]}...: Hebungen zu p-Boegen {len(L)}, davon auf Normkurve {tc}")
    L = lifts(con, p)
    tc = sum(1 for K in L if on_twisted_cubic(K, p))
    print(f"  Kontrolle Kegelschnittbogen: Hebungen {len(L)}, davon auf Normkurve {tc}")
    print(f"  p-Boegen in PG(3,p) mit nicht-konischer Projektion (normiert): {tot}")
    return non


if __name__ == "__main__":
    main()
