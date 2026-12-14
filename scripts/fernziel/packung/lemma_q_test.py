#!/usr/bin/env python3
"""Test des Quotientenlemmas (Bericht §1, Lemma Q) an Zufallsmengen.

Fuer zufaellige P (r Punkte in F_q^2, affin erzeugend) und zufaellige
C ⊆ F_q^2 wird S(C) = {y in L : sum y_i u_i in C} gebildet und verglichen:

  (a) S(C) trifft jede 2-Flaeche  <=>  C trifft jede Gerade mit Richtung
      u_i - u_j;
  (b) e(S) = q^(r-3) (|C| - q);
  (c) #{a : B(a) ⊆ S} = q^(r-3) * #{(z, delta) : z - delta P ⊆ C};
  (d) Konfliktkanten von S = q^(r-3) * #{({c, c'}, {i, j}) :
      c - c' in F_q^* (u_i - u_j)};
  (e) vc(S) <= q^(r-3) vc(Gamma_C) und vc(S) >= q^(r-3) * (Zahl disjunkter
      Homothetien) * (r-1)   (nur wenn (a) gilt; alpha exakt mit CP-SAT).

Aufruf: lemma_q_test.py q r anzahl seed
"""
import random
import sys
from itertools import combinations, product

from koerper import Koerper
import ebene
import huelle


def gamma_kanten(K, P, C):
    """Konfliktmultigraph auf C: je Typ {i,j} eine Kante fuer c - c' in
    F_q^*(u_i - u_j)."""
    C = sorted(C)
    pos = {c: n for n, c in enumerate(C)}
    kanten = []
    for i, j in combinations(range(len(P)), 2):
        w = K.vsub(P[i], P[j])
        for n, c in enumerate(C):
            for t in range(1, K.q):
                m = pos.get(K.vadd(c, K.skal(t, w)))
                if m is not None and m > n:
                    kanten.append((n, m))
    return C, kanten


def vc_graph(nv, kanten, zeit=30.0):
    from ortools.sat.python import cp_model
    M = cp_model.CpModel()
    x = [M.NewBoolVar("") for _ in range(nv)]
    for a, b in set(kanten):
        M.AddBoolOr([x[a], x[b]])
    M.Minimize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = zeit
    s.parameters.num_search_workers = 4
    st = s.StatusName(s.Solve(M))
    return round(s.ObjectiveValue()), st


def main():
    q, r, anzahl, seed = (int(a) for a in sys.argv[1:5])
    K = Koerper(q)
    rnd = random.Random(seed)
    pts = list(product(range(q), repeat=2))
    print(f"# lemma_q_test q={q} r={r} anzahl={anzahl} seed={seed}")
    n_ueb = 0
    for lauf in range(anzahl):
        while True:
            P = rnd.sample(pts, r)
            # affin erzeugend: drei nicht kollineare Punkte
            if any(K.det(K.vsub(P[1], P[0]), K.vsub(P[k], P[0])) for k in range(2, r)):
                break
        # die Haelfte der Laeufe: blockierende Mengen (Gerade + Zufallspunkte)
        if lauf % 2 == 0:
            m = rnd.randrange(q, 3 * q)
            C = set(rnd.sample(pts, m))
        else:
            D = ebene.richtungen(K, P)
            frei = [d for d in [(1, t) for t in range(q)] + [(0, 1)] if d not in D]
            if frei:
                d = rnd.choice(frei)
                z = rnd.choice(pts)
                C = {K.vadd(z, K.skal(t, d)) for t in range(q)}
            else:
                C = set(rnd.sample(pts, 2 * q))
            # einige Punkte austauschen/hinzufuegen
            for _ in range(rnd.randrange(0, q)):
                C.add(rnd.choice(pts))
            for _ in range(rnd.randrange(0, 3)):
                C.discard(rnd.choice(sorted(C)))
        S = ebene.hebe(K, P, C)
        f = q ** (r - 3)
        ok_ebene = ebene.blockiert(K, P, C)[0]
        ok_huelle = huelle.ueberdeckung(K, r, S)[0]
        assert ok_ebene == ok_huelle, (P, C)                       # (a)
        assert len(S) == f * len(C)                                 # (b)
        N, n2, sig, k = huelle.kugel(K, r, S)
        hom = sum(1 for z in pts for d in range(1, q)
                  if all(K.vsub(z, K.skal(d, u)) in C for u in P))
        assert N.get(r, 0) == f * hom, (N, hom)                    # (c)
        Sl, kanten = huelle.konflikte(K, r, S)
        Cl, gk = gamma_kanten(K, P, C)
        # in S fallen Kanten verschiedener Typen nie zusammen
        assert len(kanten) == f * len(gk), (len(kanten), len(gk))  # (d)
        zeile = (f"lauf={lauf} |C|={len(C)} ueberdeckung={ok_huelle} "
                 f"|S|={len(S)} Homothetien={hom} Kanten={len(kanten)}")
        if ok_huelle:
            n_ueb += 1
            al, ob, st = huelle.alpha_exakt(K, r, S, 30.0)
            vcg, stg = vc_graph(len(Cl), gk)
            vcS = len(S) - al
            cl, mt, lb = huelle.cliquen_schranke(K, r, S, k)
            e = len(S) - q ** (r - 2)
            if st == "OPTIMAL" and stg == "OPTIMAL":
                assert lb <= vcS <= f * vcg, (lb, vcS, vcg)        # (e)
                zeile += (f" e={e} vc(S)={vcS} q^(r-3)*vc(Gamma)={f * vcg} "
                          f"Cliquenschranke={lb}")
            else:
                zeile += f" e={e} (e) nicht geprueft: {st}/{stg}"
        print(zeile)
    print(f"# alle Zusicherungen bestanden; {n_ueb} von {anzahl} Mengen sind Ueberdeckungen")


if __name__ == "__main__":
    main()
