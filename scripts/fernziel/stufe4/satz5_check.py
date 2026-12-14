#!/usr/bin/env python3
"""Kontrolle von Kugelbild (Bericht §1) und Satz 5 (Bericht §2) ohne Loeser.

Fuer jede Zelle (q, r) und viele S der Form S = (S0 \\ R) ∪ Z mit einer
Transversale S0 (e = 0), R ⊆ S0, Z ⊆ L \\ S0:

 (K1) sum_a k(a) = r (q-1) |S|
 (K2) sum_a C(k(a), 2) = 2 sum_F C(u_F, 2)
 (K3) sigma <= sum_{k>=2} (r-k) N_k
 (K4) sigma stimmt mit dem Zaehler aus schubfach2/flach.py ueberein
 (K5) S0: k(a) <= 1 fuer alle a (Abstand 3), N_1 = r (q-1) q^(r-2)
 (S5a) N_{>=2} <= |Z| r (q+r-2) / 2
 (S5b) sigma <= |Z| r (r-2) (q+r-2) / 2,   |Z| = e + |R|

Modelle: Zufalls-Z (R leer), Zufalls-R mit gieriger Reparatur ausserhalb von R, Matching-Flach
(Satz 4), Einzelpunkt (Lemma P), volles Teilflach.

Aufruf: satz5_check.py [seed]
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "schubfach2"))
from kugel import Huelle  # noqa: E402

try:
    from flach import Flach, huelle_gruppe  # noqa: E402
except Exception:  # ortools fehlt
    Flach = None


def pruefe(H, S0, S, alt, name, stat):
    q, r = H.q, H.r
    S = set(S)
    R = set(S0) - S
    Z = S - set(S0)
    a = H.auswertung(S)
    e = a["e"]
    assert e == len(Z) - len(R)
    k = H.kvec(S)
    assert sum(k) == r * (q - 1) * len(S)                       # K1
    assert sum(v * (v - 1) // 2 for v in k) == 2 * a["paare"]    # K2
    assert a["sigma"] <= a["schranke"]                           # K3
    if alt is not None:
        fl, perm = alt
        b = fl.auswertung({perm[i] for i in S})
        assert b["bedient"] == a["sigma"] and b["e"] == e        # K4
    n2 = sum(n for kk, n in a["N"].items() if kk >= 2)
    z = len(Z)
    assert 2 * n2 <= z * r * (q + r - 2)                         # S5a
    grenze = z * r * (r - 2) * (q + r - 2)
    assert 2 * a["sigma"] <= grenze                              # S5b
    v = (2 * a["sigma"] / grenze) if grenze else 0.0
    s = stat.setdefault(name, [0, 0.0, None])
    s[0] += 1
    if v > s[1]:
        s[1], s[2] = v, (e, len(R), a["sigma"])


def repariere(H, S, verboten, rng):
    """Fuegt Punkte ausserhalb von `verboten` hinzu, bis jede 2-Flaeche
    getroffen ist (gierig)."""
    S = set(S)
    offen = [k for k, v in H.flaechen.items() if not any(i in S for i in v)]
    while offen:
        zahl = {}
        for k in offen:
            for i in H.flaechen[k]:
                if i not in verboten:
                    zahl[i] = zahl.get(i, 0) + 1
        m = max(zahl.values())
        x = rng.choice([i for i, c in zahl.items() if c == m])
        S.add(x)
        offen = [k for k in offen if x not in H.flaechen[k]]
    return S


def lauf(q, r, rng, n_zufall):
    H = Huelle(q, r)
    S0 = H.mds()
    alt = None
    if Flach is not None and (q in (4, 8) or q in (3, 5, 7, 11)):
        name = "E" if q in (4, 8) else "Z"
        fl = Flach(huelle_gruppe(name, q, r), q, r)
        alt = (fl, {i: fl.idx[x] for i, x in enumerate(H.L)})
    # K5
    k0 = H.kvec(S0)
    assert max(k0) <= 1 and sum(k0) == r * (q - 1) * q ** (r - 2)
    a0 = H.auswertung(S0)
    assert a0["e"] == 0 and a0["sigma"] == 0
    stat = {}
    rest = [i for i in range(len(H.L)) if i not in set(S0)]
    # Einzelpunkt (Lemma P)
    for z in rng.sample(rest, min(5, len(rest))):
        S = set(S0) | {z}
        a = H.auswertung(S)
        assert a["sigma"] == r * (r - 1) * (r - 2)
        pruefe(H, S0, S, alt, "Punkt", stat)
    # Zufalls-Z
    for _ in range(n_zufall):
        z = rng.randint(1, max(1, len(rest) // 3))
        pruefe(H, S0, set(S0) | set(rng.sample(rest, z)), alt, "Zufall-Z", stat)
    # Zufalls-R mit Reparatur
    for _ in range(n_zufall):
        t = rng.randint(1, max(1, len(S0) // 2))
        R = set(rng.sample(S0, t))
        S = repariere(H, set(S0) - R, R, rng)
        pruefe(H, S0, S, alt, "R+Reparatur", stat)
    # Matching-Flach <v12, v34, ...> durch 0 (Satz 4), t = 1 .. r/2
    L, add, neg = H.L, H.add, H.neg
    for t in range(1, r // 2 + 1):
        P = []
        for x in L:
            ok = all(add[x[2 * i]][x[2 * i + 1]] == 0 for i in range(t))
            ok = ok and all(x[j] == 0 for j in range(2 * t, r))
            if ok:
                P.append(H.idx[x])
        assert len(P) == q ** t
        pruefe(H, S0, set(S0) | set(P), alt, f"Matching t={t}", stat)
    # volles Teilflach auf den ersten w Koordinaten
    for w in range(3, r):
        P = [H.idx[x] for x in L if all(x[j] == 0 for j in range(w, r))]
        pruefe(H, S0, set(S0) | set(P), alt, f"Teilflach {w}", stat)
    print(f"q={q} r={r} |L|={len(L)}  Grenze r(r-2)(q+r-2)/2 = "
          f"{r*(r-2)*(q+r-2)/2:g} je Punkt von Z"
          f"  [Lemma P {r*(r-1)*(r-2)}, Satz 4 {(r//2)*(r-2)*(q-1)}]")
    for name, (n, v, w) in stat.items():
        print(f"   {name:14s} n={n:4d}  max sigma/Grenze = {v:.4f}"
              f"  bei (e, |R|, sigma) = {w}")
    sys.stdout.flush()


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    print(f"# satz5_check.py seed={seed}; Vergleichszaehler flach.py: "
          f"{'ja' if Flach is not None else 'nein'}")
    for q, r, n in [(3, 3, 60), (4, 3, 60), (4, 4, 60), (5, 3, 60),
                    (5, 4, 60), (5, 5, 25), (7, 4, 25), (7, 5, 6),
                    (8, 4, 12), (9, 4, 8), (7, 6, 2)]:
        lauf(q, r, rng, n)
    print("alle Zusicherungen bestanden")


if __name__ == "__main__":
    main()
