#!/usr/bin/env python3
"""Kontrolle der Stufe-3-Bilanz an echten T in der vollen Huelle (r = q+1).

Geprueft wird je T (per Zusicherung):
  (1) je 3-Typ: Summe der e_G ueber alle 3-Flachs = s
  (2) jede Kollision liegt in einem 3-Flach mit e_G >= 1 (Lemma 2)
  (3) je (Loch p, Spitze m): Kollisionszahl >= 1 + Summe_j E_{F_mj(p)}  (Nr. 120)
  (4) je 3-Flach: bedient(G) <= min((q+e+3)e, 3qe, 3(q^2-q-e))       (Satz 1) 
  (5) Summe_G bedient(G) >= (q+1) |L \\ T|
  (6) s >= 6(q-1)b / (rho q(q-1) + 6) mit rho = bewiesene Schranke fuer rho_3

T: gierig ausgeduennte Huelle (Zufallsreihenfolge, Seeds) und, falls
angegeben, ein Minimum per CP-SAT.

Aufruf: global_check.py <name> <q> <seeds> [opt <zeit>]
"""
import math
import random
import sys
from collections import Counter, defaultdict
from itertools import combinations

from flach import Flach, huelle_gruppe, loese


def pruefe(fl, T, label):
    q, r, L = fl.q, fl.r, fl.L
    b = q ** (q - 1)
    T = set(T)
    s = len(T) - b
    u = {k: sum(1 for i in v if i in T) for k, v in fl.flaechen.items()}
    assert min(u.values()) >= 1
    # (1) 3-Flach-Ueberschuesse
    eG = Counter()
    for i in T:
        x = L[i]
        for tau in combinations(range(r), 3):
            eG[(tau, tuple(a for t, a in enumerate(x) if t not in tau))] += 1
    for tau in combinations(range(r), 3):
        tot = sum(v - q for (t2, _), v in eG.items() if t2 == tau)
        assert tot == s, (tot, s)
    bed = defaultdict(set)
    koll = 0
    for i, p in enumerate(L):
        if i in T:
            continue
        for m in range(r):
            k = 0
            for c in range(q):
                if c == p[m]:
                    continue
                js = [j for j in range(r) if j != m and fl.nachbar(p, m, c, j) in T]
                k += len(js) * (len(js) - 1) // 2
                for j, j2 in combinations(js, 2):
                    tau = tuple(sorted((m, j, j2)))
                    key = (tau, tuple(a for t, a in enumerate(p) if t not in tau))
                    assert eG[key] - q >= 1          # (2)
                    bed[key].add((i, m))
            E = sum(u[(tuple(sorted((m, j))), tuple(a for t, a in enumerate(p)
                    if t not in (m, j)))] - 1 for j in range(r) if j != m)
            assert k >= 1 + E                        # (3)
            koll += k
    summe = 0
    rmax = 0.0
    hist = Counter()
    for key, v in eG.items():
        e = v - q
        sg = len(bed.get(key, ()))
        assert sg <= min((q + e + 3) * e, 3 * q * e, 3 * (q * q - q - e))   # (4)
        summe += sg
        hist[e] += 1
        if e:
            rmax = max(rmax, sg / e)
    hL = len(L) - len(T)
    assert summe >= (q + 1) * hL                     # (5)
    rho = (q + math.sqrt(13 * q * q + 36)) / 2
    neu = 6 * (q - 1) * b / (rho * q * (q - 1) + 6)
    alt = 2 * (q - 1) * b / (q ** 3 - q ** 2 + 2)
    assert s >= neu                                  # (6)
    print(f"{label}: q={q} |T|={len(T)} s={s} Loecher={hL} Kollisionen={koll} "
          f"Summe_bedient={summe} (q+1)hL={(q+1)*hL} max bedient/e={rmax:.3f} "
          f"Nr.121={alt:.3f} Stufe3={neu:.3f} e_G-Histogramm={dict(sorted(hist.items()))}",
          flush=True)


def gierig(fl, seed):
    rng = random.Random(seed)
    T = set(range(len(fl.L)))
    cnt = {k: len(v) for k, v in fl.flaechen.items()}
    von = defaultdict(list)
    for k, v in fl.flaechen.items():
        for i in v:
            von[i].append(k)
    order = list(T)
    rng.shuffle(order)
    for _ in range(2):
        for i in order:
            if i in T and all(cnt[k] > 1 for k in von[i]):
                T.remove(i)
                for k in von[i]:
                    cnt[k] -= 1
    return T


def main():
    name, q, seeds = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    fl = Flach(huelle_gruppe(name, q, q + 1), q, q + 1)
    print(f"# Huelle {name}, q={q}, r={q+1}, |L|={len(fl.L)}")
    pruefe(fl, range(len(fl.L)), "T = L")
    for sd in range(seeds):
        pruefe(fl, gierig(fl, sd), f"gierig seed={sd}")
    if "opt" in sys.argv:
        zeit = float(sys.argv[sys.argv.index("opt") + 1])
        M, s, _ = fl.modell(mit_bedient=False)
        M.Minimize(sum(s))
        sol, st = loese(M, zeit)
        T = [i for i in range(len(fl.L)) if sol.Value(s[i])]
        pruefe(fl, T, f"CP-SAT {st} (untere Schranke |T| >= {round(sol.BestObjectiveBound())})")
    print("ALLE ZUSICHERUNGEN BESTANDEN")


if __name__ == "__main__":
    main()
