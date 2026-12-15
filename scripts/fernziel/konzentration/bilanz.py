#!/usr/bin/env python3
"""Pruefung von Lemma V (Partnerbilanz) an einem T der obersten Stufe.

Fuer zwei verschiedene Typen t, t' sei G(t, t') die Familie der Flachs vom Typ
t ∪ t' (3-Flachs bei gemeinsamer Koordinate, 4-Flachs sonst).  Mit Schwelle h:
  H_t      = Sum_{F vom Typ t, u_F > h} (u_F - 1),   Lambda_t = s - H_t,
  K_{t,t'} = Sum der (u_F - 1) schwerer Flaechen F vom Typ t, deren Flach
             vom Typ t ∪ t' eine schwere Flaeche vom Typ t' enthaelt.
Lemma V: H_t + H_t' <= s + K_{t,t'} fuer alle geordneten Paare, und
  phi_h <= 1 / (2 - pbar),  pbar = Sum K / ((#Typen - 1) * Sum H)  (alle Paare)
                            bzw. nur Nachbarpaare (gemeinsame Koordinate).
Zusaetzlich: effektive Vielfachheit M_eff(t') = Sum_{t ~ t'} (H_t - K_{t,t'}) / (2 Lambda_{t'})
(Vermutung P1 verlangt M = o(q); Lemma V gibt M_eff <= n-2).
Aufruf: bilanz.py datei   (Rohausgabe von quot.py; T wie in hebe.py)
"""
import sys, itertools
sys.path.insert(0, __file__.rsplit("/", 3)[0] + "/fernziel/packung")
from hebe import lies
from koerper import Koerper


def baue_T(q, P, C):
    K = Koerper(q)
    n = q + 1
    c = len(P[0])
    Cs = set(map(tuple, C))
    T = []
    for kopf in itertools.product(range(q), repeat=n - 1):
        summe = 0
        for v in kopf:
            summe = K.add[summe][v]
        y = kopf + (K.neg[summe],)
        bild = [0] * c
        for yi, vi in zip(y, P):
            for k in range(c):
                bild[k] = K.add[bild[k]][K.mul[yi][vi[k]]]
        if tuple(bild) in Cs:
            T.append(y)
    return T


def main():
    q, P, C = lies(sys.argv[1])
    n = q + 1
    T = baue_T(q, P, C)
    b = q ** (n - 2)
    s = len(T) - b
    typen = list(itertools.combinations(range(n), 2))
    bel = {}
    for t in typen:
        d = {}
        for y in T:
            key = tuple(y[k] for k in range(n) if k not in t)
            d[key] = d.get(key, 0) + 1
        bel[t] = d
    for h in range(1, q):
        H = {t: sum(u - 1 for u in bel[t].values() if u > h) for t in typen}
        # schwere Flaechen je Typ, und je Typ t' die Menge der Flach-Schluessel mit schwerer t'-Flaeche
        sumK_alle = sumK_nb = 0
        verletzt = 0
        lhs_nb = {t: 0 for t in typen}   # Sum_{t ~ t'} (H_t - K_{t,t'}) je t'
        for t in typen:
            for t2 in typen:
                if t2 == t:
                    continue
                U = sorted(set(t) | set(t2))
                aussen = [k for k in range(n) if k not in U]
                # Flach-Schluessel = Werte ausserhalb U
                schwer2 = set()
                for key, u in bel[t2].items():
                    if u > h:
                        frei = [k for k in range(n) if k not in t2]
                        werte = dict(zip(frei, key))
                        schwer2.add(tuple(werte[k] for k in aussen))
                Kt = 0
                for key, u in bel[t].items():
                    if u > h:
                        frei = [k for k in range(n) if k not in t]
                        werte = dict(zip(frei, key))
                        if tuple(werte[k] for k in aussen) in schwer2:
                            Kt += u - 1
                if H[t] + H[t2] > s + Kt:
                    verletzt += 1
                sumK_alle += Kt
                if len(U) == 3:
                    sumK_nb += Kt
                    lhs_nb[t2] += H[t] - Kt
        SH = sum(H.values())
        phi = SH / (len(typen) * s)
        if SH == 0:
            print(f'h={h}: keine schweren Flaechen')
            continue
        pbar = sumK_alle / ((len(typen) - 1) * SH)
        pbar_nb = sumK_nb / (2 * (n - 2) * SH)
        assert verletzt == 0, 'Lemma V verletzt'
        assert phi <= 1 / (2 - pbar) + 1e-12
        Meff = [lhs_nb[t2] / (2 * (s - H[t2])) for t2 in typen if s - H[t2] > 0 and lhs_nb[t2] > 0]
        mtxt = f'M_eff max={max(Meff):.2f} mittel={sum(Meff) / len(Meff):.2f} (n-2={n - 2})' if Meff else 'M_eff: -'
        print(f'h={h}: {mtxt}')
        print(f'h={h}: phi={phi:.4f}  pbar(alle)={pbar:.4f} -> 1/(2-pbar)={1 / (2 - pbar):.4f}  '
              f'pbar(Nachbarn)={pbar_nb:.4f}  Paare verletzt={verletzt}')


if __name__ == '__main__':
    main()
