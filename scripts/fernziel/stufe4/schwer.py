#!/usr/bin/env python3
"""Schwere Punkte: Test der Vermutung HP und der Groessen aus Lemma 6.

Fuer S im r-Flach und Schwelle K:
   schwere Flaeche:  u_F >= K;   M_K = Zahl der schweren Flaechen
   H_K = Punkte von S auf mindestens einer schweren Flaeche
   nu_K(x) = Zahl der Koordinaten i, zu denen x auf einer schweren Flaeche
             F_ij(x) liegt;  Lemma 6:
   N_{>=2} <= (K-1) C(r,2) e + (q-1)/2 * sum_x nu_K(x)        (geprueft)
Vermutung HP (lineare Huelle, r >= 4):  |H_K| <= e + M_K fuer jedes K >= 2.

Aufruf:
  schwer.py datei <q> <r> <suche-Ausgabe> ...      einzelne S
  schwer.py schnitte <q> <suche-Ausgabe mit r=q+1> alle r-Flach-Schnitte, 4<=r<=q
"""
import sys
from itertools import combinations

from kugel import Huelle
from tau import lies_suche


def schwer(H, S):
    """Liefert e, N_{>=2} und je K: (|H_K|, M_K, sum nu_K, Lemma-6-Grenze)."""
    q, r = H.q, H.r
    S = set(S)
    uu = H.u(S)
    e = len(S) - q ** (r - 2)
    k = H.kvec(S)
    n2 = sum(1 for v in k if v >= 2)
    out = {}
    for K in range(2, q + 1):
        HK = set()
        nu = {}
        M = 0
        for (o, rest), v in H.flaechen.items():
            if uu[(o, rest)] >= K:
                M += 1
                for i in v:
                    if i in S:
                        HK.add(i)
                        nu.setdefault(i, set()).update(o)
        snu = sum(len(c) for c in nu.values())
        grenze = (K - 1) * (r * (r - 1) // 2) * e + (q - 1) * snu / 2
        assert n2 <= grenze, (K, n2, grenze)          # Lemma 6
        out[K] = (len(HK), M, snu, grenze)
    return e, n2, out


def zeile(name, H, S):
    e, n2, out = schwer(H, S)
    teile = []
    schlecht = []
    for K, (h, M, snu, g) in out.items():
        teile.append(f"K={K}: |H|={h} M={M} |H|-M={h-M} sum_nu={snu}")
        if h - M > e:
            schlecht.append(K)
    print(f"{name} q={H.q} r={H.r} e={e} N>=2={n2}")
    for t in teile:
        print("    ", t)
    print("     HP verletzt bei K =", schlecht if schlecht else "keinem K")
    return e, out


def main():
    if sys.argv[1] == "datei":
        q, r = int(sys.argv[2]), int(sys.argv[3])
        H = Huelle(q, r)
        for pfad in sys.argv[4:]:
            S, _ = lies_suche(pfad, H)
            zeile(pfad.split("/")[-1], H, S)
        return
    q = int(sys.argv[2])
    H = Huelle(q, q + 1)
    T, kopf = lies_suche(sys.argv[3], H)
    n = q + 1
    add = H.add
    print(f"# schwer.py schnitte q={q} |T|={len(T)} s={len(T)-q**(q-1)} ({sys.argv[3].split('/')[-1]})")
    for r in range(4, q + 1):
        Hr = Huelle(q, r)
        worst = {K: None for K in range(2, q + 1)}
        numax = {K: (0.0, 0, 0) for K in range(2, q + 1)}
        nfl = verl = 0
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
                e, n2, out = schwer(Hr, S)
                nfl += 1
                for K, (h, M, snu, g) in out.items():
                    d = h - M - e
                    if worst[K] is None or d > worst[K][0]:
                        worst[K] = (d, e, h, M)
                    if d > 0:
                        verl += 1
                    if e > 0 and snu / e > numax[K][0]:
                        numax[K] = (snu / e, e, snu)
        print(f"  r={r}: {nfl} Flachs, Verletzungen von HP (Flach, K): {verl}")
        for K, (d, e, h, M) in worst.items():
            print(f"     K={K}: max(|H_K| - M_K - e) = {d}  bei e={e}, |H_K|={h}, M_K={M};"
                  f"  max sum_nu_K/e = {numax[K][0]:.3f} bei e={numax[K][1]}"
                  f"  (trivial <= {r*(r-1)}*K/(K-1), Matching-Flach: r = {r})")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
