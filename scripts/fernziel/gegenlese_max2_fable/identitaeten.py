#!/usr/bin/env python3
"""Gegenprobe am klassischen Modell (Pseudo-Kegelschnitt ohne einen Punkt), p = 3, 5, 7.

Eigene Implementierung (K-Arithmetik ueber Tabellen, numpy), unabhaengig von Dots check.js.
Geprueft wird:
  (M)  die drei Momentgleichungen aus METHODENPILOT_CA_DOT §4 und t ungerade;
  (DU) Satz DU: f = q(t-2) ausserhalb Omega, f = 0 auf Omega\\0, f(0) = 2q(q-1)
       erfuellt  sum_{u in Omega\\0} f(x+u) = 0  fuer ALLE x in V;
  (W)  die Wuerfelzaehlung aus §6.4 (3 Ecken auf der Ebene, jede Aussenecke in 5 Wuerfeln);
  (F2) Punkt-Hyperebenen-Inzidenz von PG(5,p) ist ueber F_2 orthogonal (Zahlenform).
"""
import sys, itertools
import numpy as np

def feld(p):
    nu = next(a for a in range(2, p) if all((x * x - a) % p for x in range(p)))
    q = p * p
    add = np.zeros((q, q), dtype=np.int64); mul = np.zeros((q, q), dtype=np.int64)
    for e in range(q):
        for f in range(q):
            a, b, c, d = e % p, e // p, f % p, f // p
            add[e, f] = (a + c) % p + p * ((b + d) % p)
            mul[e, f] = (a * c + nu * b * d) % p + p * ((a * d + b * c) % p)
    neg = np.array([(-(e % p)) % p + p * ((-(e // p)) % p) for e in range(q)])
    return q, add, mul, neg

def lauf(p):
    q, add, mul, neg = feld(p)
    n = q ** 3
    idx = np.arange(n)
    A, B, C = idx % q, (idx // q) % q, idx // (q * q)
    two = add[1, 1]
    t = np.zeros(n, dtype=np.int64)
    for s in range(q):
        s2 = mul[s, s]
        # Kegelschnitt-Tangente in s:  s^2 A - 2 s B + C = 0 ;  Gerade durch N:  B = s A
        lhs = add[add[mul[s2, A], neg[mul[mul[two, s], B]]], C]
        t += (lhs == 0)
        t += (B == mul[s, A])
    omega = (A != 0) & (mul[A, C] == mul[B, B])
    null = idx == 0
    aussen = ~omega & ~null
    ta = t[aussen]
    N = int(aussen.sum())
    ok_M = (N == (q - 1) * (q * q + 1) and int(ta.sum()) == 2 * q * q * (q - 1)
            and int((ta * (ta - 1) // 2).sum()) == 2 * q * (q - 1) ** 2
            and int(((ta - 1) * (ta - 3)).sum()) == (q - 1) ** 2 * (q - 3)
            and bool((ta % 2 == 1).all()))
    vals, cnt = np.unique(ta, return_counts=True)
    f = np.where(aussen, q * (t - 2), 0); f[0] = 2 * q * (q - 1)
    acc = np.zeros(n, dtype=np.int64)
    for s in range(q):
        s2 = mul[s, s]
        for lam in range(1, q):
            sh = add[A, lam] + q * add[B, mul[lam, s]] + q * q * add[C, mul[lam, s2]]
            acc += f[sh]
    ok_DU = bool((acc == 0).all())
    # Wuerfelzaehlung §6.4 in F_p^3, Ebene x+y+z = 0
    ecken = list(itertools.product((0, 1), repeat=3))
    drei = True; treffer = {}
    for b in itertools.product(range(p), repeat=3):
        if sum(b) % p:
            continue
        for d in range(1, p):
            auf = 0
            for e in ecken:
                w = ((b[0] + e[0] * d) % p, (b[1] + e[1] * d) % p, (b[2] - e[2] * d) % p)
                if sum(w) % p == 0:
                    auf += 1
                else:
                    treffer[w] = treffer.get(w, 0) + 1
            drei &= (auf == 3)
    ok_W = drei and len(treffer) == p ** 3 - p ** 2 and set(treffer.values()) == {5}
    th3 = 1 + p + p * p + p ** 3
    ok_F2 = (p ** 4) % 2 == 1 and th3 % 2 == 0
    print(f"p={p} q={q}: N={N} t-Verteilung={dict(zip(vals.tolist(), cnt.tolist()))} "
          f"M={'ok' if ok_M else 'FEHLER'} DU={'ok' if ok_DU else 'FEHLER'} "
          f"W={'ok' if ok_W else 'FEHLER'} F2={'ok' if ok_F2 else 'FEHLER'} "
          f"MAX2-Schwellen: 6.3 {p*(p-2)**2}>{2*p*p-1}:{p*(p-2)**2>2*p*p-1} "
          f"6.4b {p*p*(p-1)}>{5*(p*p-1)}:{p*p*(p-1)>5*(p*p-1)}")
    return ok_M and ok_DU and ok_W and ok_F2

if __name__ == "__main__":
    ps = [int(a) for a in sys.argv[1:]] or [3, 5, 7]
    sys.exit(0 if all([lauf(p) for p in ps]) else 1)
