#!/usr/bin/env python3
"""Packungsabstand: vc(S) = |S| - alpha(S).

Konfliktgraph auf S: x ~ y, wenn x und y in einer gemeinsamen 2-Flaeche
liegen (Hamming-Abstand 2).  alpha(S) = groesste Packung in S (hoechstens ein
Punkt je 2-Flaeche), vc(S) = |S| - alpha(S) = kleinste Knotenueberdeckung.
Es gilt e <= vc(S) <= min(e + tau(S), C(r,2) e).

Satz 5' (Bericht §2):  N_{>=2}(S) <= vc(S) r(q+r-2)/2,
                       sigma_r(S) <= vc(S) r(r-2)(q+r-2)/2.
Beides wird hier fuer jede gerechnete Menge zugesichert (nur wenn alpha
OPTIMAL ist; sonst mit der oberen Loeserschranke fuer alpha, d. h. der
unteren fuer vc, als Hinweis ausgegeben).

Aufruf:
  packung.py datei <q> <r> <suche-Ausgabe ...>
  packung.py schnitte <q> <suche-Ausgabe r=q+1> [zeit oberste Stufe]
"""
import sys
from collections import Counter
from itertools import combinations

from ortools.sat.python import cp_model

from kugel import Huelle
from tau import lies_suche


def alpha(H, S, zeit=60.0):
    S = sorted(set(S))
    pos = {i: n for n, i in enumerate(S)}
    M = cp_model.CpModel()
    x = [M.NewBoolVar(f"x{n}") for n in range(len(S))]
    gesehen = set()
    for i in S:
        for k in H.fl_von[i]:
            if k in gesehen:
                continue
            gesehen.add(k)
            v = [x[pos[j]] for j in H.flaechen[k] if j in pos]
            if len(v) >= 2:
                M.AddAtMostOne(v)
    M.Maximize(sum(x))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_search_workers = 4
    sol.parameters.random_seed = 1
    st = sol.StatusName(sol.Solve(M))
    return round(sol.ObjectiveValue()), round(sol.BestObjectiveBound()), st


def pruefe(H, S, zeit=60.0):
    q, r = H.q, H.r
    a = H.auswertung(S)
    al, ob, st = alpha(H, S, zeit)
    vc, vc_lb = len(set(S)) - al, len(set(S)) - ob
    n2 = sum(v for k, v in a["N"].items() if k >= 2)
    if st == "OPTIMAL":
        assert a["e"] <= vc <= (r * (r - 1) // 2) * a["e"]
        assert 2 * n2 <= vc * r * (q + r - 2), (n2, vc)
        assert 2 * a["sigma"] <= vc * r * (r - 2) * (q + r - 2)
    return a, n2, vc, vc_lb, st


def main():
    modus, q = sys.argv[1], int(sys.argv[2])
    if modus == "datei":
        r = int(sys.argv[3])
        H = Huelle(q, r)
        g = r * (r - 2) * (q + r - 2) / 2
        print(f"# packung.py datei q={q} r={r}; Satz 5': sigma <= vc * {g:g}")
        for pfad in sys.argv[4:]:
            S, _ = lies_suche(pfad, H)
            a, n2, vc, lb, st = pruefe(H, S)
            print(f"{pfad.split('/')[-1]}: e={a['e']} sigma={a['sigma']} "
                  f"N>=2={n2} vc={vc} ({st}, vc >= {lb}) vc/e={vc/a['e']:.3f} "
                  f"sigma/vc={a['sigma']/vc:.3f} sigma/e={a['sigma']/a['e']:.3f}",
                  flush=True)
    else:
        zeit = float(sys.argv[4]) if len(sys.argv) > 4 else 300.0
        n = q + 1
        H = Huelle(q, n)
        b = q ** (q - 1)
        T, kopf = lies_suche(sys.argv[3], H)
        s = len(T) - b
        print(f"# packung.py schnitte q={q} |T|={len(T)} s={s} ({sys.argv[3].split('/')[-1]})")
        add = H.add
        for r in range(3, q + 1):
            Hr = Huelle(q, r)
            te = tv = nopt = 0
            mx = (0.0, 0, 0)
            paare = Counter()
            for R in combinations(range(n), r):
                flachs = {}
                for i in T:
                    x = H.L[i]
                    key = tuple(c for t, c in enumerate(x) if t not in R)
                    c = 0
                    for v in key:
                        c = add[c][v]
                    y = [x[t] for t in R]
                    y[0] = add[y[0]][c]
                    flachs.setdefault(key, []).append(Hr.idx[tuple(y)])
                for S in flachs.values():
                    e = len(S) - q ** (r - 2)
                    if e == 0:
                        continue
                    a, n2, vc, lb, st = pruefe(Hr, S, 30.0)
                    nopt += st != "OPTIMAL"
                    te += e
                    tv += vc
                    paare[(e, vc)] += 1
                    if vc / e > mx[0]:
                        mx = (vc / e, e, vc)
            print(f"  r={r}: Summe e={te} Summe vc={tv} vc/e={tv/te:.3f} "
                  f"(trivial <= {r*(r-1)//2}); max vc_G/e_G={mx[0]:.3f} bei "
                  f"e={mx[1]}, vc={mx[2]}; alpha nicht OPTIMAL: {nopt}", flush=True)
            if r <= 4:
                print(f"     (e_G, vc_G): Anzahl = {dict(sorted(paare.items()))}")
        a, n2, vc, lb, st = pruefe(H, T, zeit)
        h = (q - 1) * b - s
        assert a["sigma"] == n * h, "oberste Stufe: jedes (p, m) bedient"
        print(f"  r={n} (oberste Stufe): e=s={s} vc(T)={vc} ({st}, vc >= {lb}) "
              f"vc/s={vc/s:.3f}; Kugelpackung: vc >= s + b/(q+1) = {s + b/(q+1):.1f}; "
              f"Satz 5': vc >= 2h/((q-1)(2q-1)) = {2*h/((q-1)*(2*q-1)):.1f}; "
              f"N>=2={n2} <= vc*r(q+r-2)/2 = {vc*n*(2*q-1)/2:g}")
    print("alle Zusicherungen bestanden")


if __name__ == "__main__":
    main()
