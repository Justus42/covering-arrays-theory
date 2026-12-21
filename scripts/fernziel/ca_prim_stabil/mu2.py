#!/usr/bin/env python3
"""mu2.py -- Programm 2 fuer mu(PRS(p+1, t-1)), p prim; unabhaengig von mu.c.

Methode: dividierte Differenzen statt Dualwoerter, Normierung ueber Nullstellen statt Nebenklassen.
- w|_S liegt in X|_S (X = Polynome vom Grad <= t-2 auf F_p, an unendlich der x^{t-2}-Koeffizient) genau dann,
  wenn fuer affines S die (t-1)-te dividierte Differenz verschwindet, bzw. fuer S = {oo} + (t-1) affine Punkte
  die (t-2)-te dividierte Differenz gleich w(oo) ist.
- Normierung: Nach Ball 2012 (MDS-Vermutung fuer Primkoerper, k <= p) ist mu >= 1, jedes w mit m(w) >= 1 stimmt mit
  einem Codewort auf einer t-Menge Z ueberein. Abziehen und PGL(2,p) (monomiale Automorphismen von X, erhalten
  Nullstellenmengen) bringen Z auf {oo, 0, 1, lam, z_5, ..., z_t}, lam aus einem Vertreter je Bahn der
  anharmonischen Gruppe {l, 1/l, 1-l, 1/(1-l), l/(l-1), (l-1)/l}. Skalar: erste freie Koordinate != 0 ist 1.
- Ausgabe: min m ueber diese Woerter (= mu, falls mu >= 1) und wie oft er angenommen wird.
Aufruf: python3 mu2.py p t
"""
import sys, itertools, time
import numpy as np

def main():
    p, t = int(sys.argv[1]), int(sys.argv[2])
    inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]
    INF = p                       # Position p = unendlich
    n = p + 1
    sets = list(itertools.combinations(range(n), t))
    M = np.zeros((len(sets), n), dtype=np.int64)
    for r, S in enumerate(sets):
        aff = [x for x in S if x != INF]
        for i in aff:
            den = 1
            for j in aff:
                if j != i: den = den * (i - j) % p
            M[r, i] = inv[den]
        if INF in S: M[r, INF] = p - 1      # (t-2)-te dividierte Differenz - w(oo)
    # anharmonische Bahnvertreter
    seen, reps = set(), []
    for l in range(2, p):
        if l in seen: continue
        orb = {l, inv[l], (1 - l) % p, inv[(1 - l) % p], l * inv[(l - 1) % p] % p, (l - 1) * inv[l] % p}
        seen |= orb; reps.append(l)
    best, cnt, nwords = None, 0, 0
    Mf = M.T.astype(np.float64)
    T0 = time.time()
    for lam in reps:
        rest = [x for x in range(2, p) if x != lam]
        for extra in itertools.combinations(rest, t - 4):
            zeros = {INF, 0, 1, lam, *extra}
            free = [x for x in range(n) if x not in zeros]
            f = len(free)
            # fuehrende Eins an Stelle l der freien Koordinaten; Rest frei; vektorisiert ueber die letzten v Stellen
            for lead in range(f):
                tail = f - 1 - lead
                v = min(tail, 6); outer = tail - v
                inner = np.array(list(itertools.product(range(p), repeat=v)), dtype=np.int64).reshape(-1, v) if v else np.zeros((1, 0), np.int64)
                for pre in itertools.product(range(p), repeat=outer):
                    W = np.zeros((inner.shape[0], n), dtype=np.float64)
                    W[:, free[lead]] = 1
                    for q, val in enumerate(pre): W[:, free[lead + 1 + q]] = val
                    if v: W[:, [free[lead + 1 + outer + q] for q in range(v)]] = inner
                    for a in range(0, W.shape[0], 200000):
                        Y = W[a:a + 200000] @ Mf
                        m = (np.fmod(Y, p) == 0).sum(axis=1)
                        mn = int(m.min()); c = int((m == mn).sum())
                        nwords += m.shape[0]
                        if best is None or mn < best: best, cnt = mn, c
                        elif mn == best: cnt += c
    print(f"mu2.py p={p} t={t}: Vertreter lam = {reps}, normierte Woerter {nwords}, min m = {best} ({cnt} Woerter)")
    print(f"  Laufzeit {time.time()-T0:.0f} s", file=sys.stderr)
    from math import comb
    print(f"  Vergleich C(p, t-1)/p = {comb(p, t-1)//p}")

main()
