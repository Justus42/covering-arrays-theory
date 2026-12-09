"""Abnahme STERN-BAU (ChatGPT, 09.12.2026): eigene Nachprüfung (Prüfer: Claude).

A) Zeugen: q = 7 (71 Punkte, Korang 4; 70 Punkte, Periode 7) und q = 5 (FD02, FD04, je 37 Punkte)
   mit eigener Nebenklassenprüfung (Routinen aus abnahme_k4l_bau_check.py).
B) Voraussetzung von Satz Z1: Gibt es q + 2 Punkte in PG(3, q), von denen je vier unabhängig sind?
   Erschöpfend für q = 4, 5, 7, 8: jeder solche Bogen enthält einen Rahmen, PGL(4, q) ist auf
   geordneten Rahmen transitiv, also Rahmen e1..e4, (1,1,1,1) fest und q - 3 weitere Punkte suchen.
C) Ganzzahlige Folgerung aus Z1 + Z2 (Zentralstern) für q = 4, 5, 7, 8, 9, 11 neu gerechnet.
Aufruf: python3 -I abnahme_stern_bau_check.py
"""
import importlib.util
import itertools
import os
from math import comb

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("k", os.path.join(here, "abnahme_k4l_bau_check.py"))
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)

dec = lambda s: [tuple(int(c) for c in t) for t in s.split()]
ZEUGEN = [
    ("q7 FC, 71 Punkte", 7, "0001 0100 1000 1111 1241 1326 1421 1546 1616",
     "0000 0010 0115 0152 0223 0234 0304 0446 0461 0502 0601 1035 1046 1116 1203 1251 1314 1413 1512 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656"),
    ("q7 FC, 70 Punkte (periodisch?)", 7, "0001 0100 1000 1111 1241 1326 1421 1546 1616",
     "0000 0115 0152 0223 0234 0304 0446 0461 0502 0601 1035 1046 1116 1203 1251 1314 1413 1512 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656"),
    ("q5 FD02, 37 Punkte", 5, "1000 1002 1020 1140 1222 1310 1434",
     "0000 1024 1033 1131 1300 1312 1324 1331 1334 1412 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424"),
    ("q5 FD04, 37 Punkte", 5, "0010 0011 0101 1112 1214 1423 1431",
     "0000 0100 0103 0200 0201 0300 0304 0400 0402 1030 1104 1130 1201 1300 1304 1404 2010 2100 2103 2203 2210 2303 2402 3040 3103 3202 3302 3340 3400 3402 4020 4101 4200 4201 4304 4401 4420"),
]


def rank(q, vecs):
    add, mul = k.field(q)
    inv = {a: next(b for b in range(1, q) if mul(a, b) == 1) for a in range(1, q)}
    neg = {a: next(b for b in range(q) if add(a, b) == 0) for a in range(q)}
    M = [list(v) for v in vecs]
    r = 0
    for c in range(4):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        f = inv[M[r][c]]
        M[r] = [mul(f, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                g = neg[M[i][c]]
                M[i] = [add(x, mul(g, y)) for x, y in zip(M[i], M[r])]
        r += 1
    return r


def arcs(q):
    add, mul = k.field(q)
    pts = []
    for v in itertools.product(range(q), repeat=4):
        if any(v) and next(x for x in v if x) == 1:
            pts.append(v)
    frame = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 1, 1)]
    ok = lambda S: all(rank(q, c) == 4 for c in itertools.combinations(S, 4))
    cand = [p for p in pts if p not in frame and all(rank(q, list(t) + [p]) == 4 for t in itertools.combinations(frame, 3))]
    need = q - 3
    found = []

    def bt(chosen, start):
        if found:
            return
        if len(chosen) == need:
            found.append(list(chosen))
            return
        for i in range(start, len(cand)):
            p = cand[i]
            S = frame + chosen
            if all(rank(q, list(t) + [p]) == 4 for t in itertools.combinations(S, 3) if any(x in chosen for x in t)):
                bt(chosen + [p], i + 1)

    bt([], 0)
    return len(cand), found


def main():
    print("== A) Zeugen")
    for name, q, lam, W in ZEUGEN:
        L, dep, miss, stab = k.check(q, dec(lam), dec(W))
        print(f"{name}: L {L}, abh. Paare {dep}, fehlende Nebenklassen {miss}, Stabilisator {stab}, delta4 {len(set(dec(W))) - q*q}")
    print("== B) (q+2)-Bögen in PG(3,q) (je vier unabhängig)")
    for q in (4, 5, 7, 8):
        nc, f = arcs(q)
        print(f"q = {q}: Kandidaten nach Rahmen {nc}, Erweiterung um {q-3} Punkte zu q+2: {'gefunden ' + str(f[0]) if f else 'keine (Bogen höchstens q+1)'}")
    print("== C) Zentralstern Z1+Z2: zulässige (k, s, delta4)")
    for q in (4, 5, 7, 8, 9, 11):
        J = comb(q + 2, 2)
        T = (q - 1) // 2
        sol = [(t - s, s, 2 * (t - s) + s) for t in range(T + 1) for s in range(t + 1)
               if J * t * t + (J - q - 1) * s >= q * q * (q - 1) + (q * q - 2) * t]
        print(f"q = {q}: {sol if sol else 'keine'}")


if __name__ == "__main__":
    main()
