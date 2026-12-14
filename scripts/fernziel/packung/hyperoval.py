#!/usr/bin/env python3
"""Hyperoval-Stern (Bericht §3, Satz H): q = q0^2, q0 gerade, r = q0 + 2.

  E = F_q0 (Teilkoerper), U = {x : x^(q0+1) = 1},
  C = {(a x, a) : a in E, x in U u {0}}          (|C| = q + q0 - 1),
  P = {(1,0)} u {(0, y) : y in U}                (Kegelstellung, r = q0 + 2).

Geprueft wird ohne die Rechnung aus dem Beweis:
  * jede Gerade mit Richtung u_i - u_j trifft C (Histogramm der Belegungen),
  * Konfliktgraph von C in der Ebene, vc exakt (CP-SAT), Soll q0^2 - 3,
  * #(z, delta) mit mindestens zwei Punkten von z - delta P in C (N_{>=2}/e),
  * auf Wunsch die volle Huelle (huelle.bericht, exaktes alpha).

Aufruf: hyperoval.py q0 [huelle]
"""
import sys
import time
from collections import Counter

from koerper import Koerper
import ebene
import huelle
import stern


def bau(q0):
    q = q0 * q0
    K = Koerper(q)
    E = [0] + [K.pot[(q0 + 1) * i] for i in range(q0 - 1)]
    U = [K.pot[(q0 - 1) * j] for j in range(q0 + 1)]
    assert all(K.pot[(K.log[x] * q0) % (q - 1)] == x for x in E[1:])
    assert all(K.pot[(K.log[x] * (q0 + 1)) % (q - 1)] == 1 for x in U)
    C = {(K.mul[a][x], a) for a in E for x in U + [0]}
    P = [(1, 0)] + [(0, y) for y in U]
    return K, E, U, C, P


def main():
    q0 = int(sys.argv[1])
    mit_huelle = len(sys.argv) > 2 and sys.argv[2] == "1"
    t0 = time.time()
    K, E, U, C, P = bau(q0)
    q, r = K.q, len(P)
    D = sorted(ebene.richtungen(K, P))
    print(f"q0={q0} q={q} r={r} |E|={len(E)} |U|={len(U)} |C|={len(C)} "
          f"(Soll q+q0-1={q + q0 - 1}) Richtungen={len(D)}")
    assert len(C) == q + q0 - 1 and len(D) == r
    hist = Counter()
    for d in D:
        bel = Counter(K.det(c, d) for c in C)
        assert len(bel) == q, "eine Gerade wird nicht getroffen"
        hist.update(bel.values())
    print(f"Geradenbelegungen ueber alle {r} Richtungen: {dict(sorted(hist.items()))} "
          f"-> jede Gerade getroffen")
    eps = len(C) - q
    vc, st, kanten = stern.vc_ebene(K, P, C, zeit=300.0)
    print(f"eps=|C|-q={eps}  Konfliktkanten in C={kanten} (Soll (q0+2) C(q0,2)="
          f"{(q0 + 2) * q0 * (q0 - 1) // 2})  vc(Gamma_C)={vc} ({st}), "
          f"Soll q0^2-3={q0 * q0 - 3}, vc/eps={vc / eps:.4f}, "
          f"r-1-2/(r-3)={r - 1 - 2 / (r - 3):.4f}")
    assert st == "OPTIMAL" and vc == q0 * q0 - 3
    if q <= 64:
        n2, voll = stern.n2_ebene(K, P, C)
        print(f"#(z,delta) mit k>=2: {n2}, N_>=2/e={n2 / eps:.4f}, "
              f"r(q+r-2)/2={r * (q + r - 2) / 2}, volle Homothetien: {voll}")
    if mit_huelle:
        S = ebene.hebe(K, P, C)
        b = huelle.bericht(K, r, S, zeit=600.0, mit_sigma=(q <= 16))
        print("Huelle: " + ", ".join(f"{k}={v}" for k, v in b.items()
                                     if k not in ("name", "u_hist", "N")))
        print(f"Huelle: u_hist={b['u_hist']} N={dict(b['N'])}")
        assert b["e"] == q ** (r - 3) * eps
        if b["status"] == "OPTIMAL":
            assert b["vc"] == q ** (r - 3) * vc
    print(f"Laufzeit {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
