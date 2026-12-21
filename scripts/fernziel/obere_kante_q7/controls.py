#!/usr/bin/env python3
"""Positivkontrollen der Kodierung (Bericht, Abschnitt 4).

K1  q = 3, n = 5, t = 1: der Wiederholungscode (5, 3, 5)_3 ist das einzige existierende
    Objekt mit n = q+2, t = q-2 und ungeradem q.  Alle Bedingungen (A0, A2, A4) gelten
    fuer ihn.  Geprueft: (a) Formel mit dem echten Code als Annahme erfuellbar, (b) freier
    Loeser findet einen Zeugen, fuer R = 1, 2, 3.
K2  q = 7, n = 8, t = 4: Reed-Solomon-Code [8, 4, 5]_7 (Auswertung an 0..6 und Unendlich).
    Gleiche Schalenmaschinerie (Schalen 5, 6, 7, gleiche Zeilengroessen 6, 12, 132) bei q = 7,
    Lemma-T-Regel aus (sie gilt nur fuer Laenge q+2).  Geprueft: Formel mit dem echten Code
    als Annahme erfuellbar, inklusive aller nachgeladenen Abstandsklauseln, R = 1, 2, 3.
"""
import sys
import time
from itertools import product

import encode


def rep_code():
    return [tuple([a] * 5) for a in range(3)]


def rs_code(q=7, k=4):
    pts = list(range(q))
    words = []
    for coef in product(range(q), repeat=k):
        w = [sum(c * pow(x, i, q) for i, c in enumerate(coef)) % q for x in pts]
        w.append(coef[k - 1])  # Unendlich: hoechster Koeffizient
        words.append(tuple(w))
    # Symbole an den Stellen 1..4 skalieren, so dass die Schale-5-Woerter auf S0 = (0..4)
    # an jeder Stelle denselben Wert wie an Stelle 0 haben (Symmetriebrechung des Kodierers).
    u = next(w for w in words if [p for p in range(len(w)) if w[p]] == [0, 1, 2, 3, 4])
    inv = {a: pow(a, q - 2, q) for a in range(1, q)}
    scale = [1] * len(u)
    for p in range(1, 5):
        scale[p] = u[0] * inv[u[p]] % q
    return [tuple(w[p] * scale[p] % q for p in range(len(w))) for w in words]


def k3(code, seed=1):
    """Fuer Woerter x mit d(x, c0) = 2, 3, 4 und Punkte a: die tatsaechliche Zahl der
    Tripel durch a (aus dem echten Code) als Mindestzahl erzwingen -> erfuellbar
    (Vollstaendigkeit der Literale); eins mehr -> unerfuellbar (Korrektheit, L => Codewort).
    Dazu je Wort: Literale der Codewoerter im Abstand <= 2 decken die echten."""
    import random
    from itertools import combinations
    rnd = random.Random(seed)
    n, q = 8, 7
    E = encode.Enc(q, n, 4, 3, rule=False, log=lambda *a: None)
    A = E.assumptions_for(code)
    ball = [w for w in code if sum(1 for x in w if x) <= 7]
    tests = []
    for h, cnt in ((2, 150), (3, 150), (4, 150)):
        for _ in range(cnt):
            D0 = tuple(sorted(rnd.sample(range(n), h)))
            v = tuple(rnd.randrange(1, q) for _ in D0)
            x = [0] * n
            for p, s in zip(D0, v):
                x[p] = s
            dists = [(sum(1 for i in range(n) if w[i] != x[i]), w) for w in ball]
            trip = [frozenset(i for i in range(n) if w[i] != x[i]) for d, w in dists if d == 3]
            near = [frozenset(i for i in range(n) if w[i] != x[i]) for d, w in dists if d <= 2]
            cands = E.candidates(D0, v)
            # Literale fuer nahe Codewoerter muessen gleichzeitig wahr sein koennen
            for D in near:
                lits = [l for dd, DD, l in cands if DD == D and dd <= 2]
                E.add(lits)
            for a in range(n):
                deg = sum(1 for T in trip if a in T)
                tri = [l for dd, D, l in cands if dd == 3 and a in D]
                if deg:
                    E.atleast_or([], tri, deg)
                tests.append((tri, deg))
    r1 = E.sol.solve(assumptions=A)
    print(f"  {len(tests)} (Wort, Punkt)-Paare mit echter Tripelzahl erzwungen: {'SAT' if r1 else 'UNSAT'}")
    bad = 0
    sample = rnd.sample(tests, 40)
    for tri, deg in sample:
        y = E.new()
        E.atleast_or([-y], tri, deg + 1)
        if E.sol.solve(assumptions=A + [y]):
            bad += 1
    print(f"  40 Stichproben mit Tripelzahl + 1: {40-bad} UNSAT, {bad} SAT")
    return bool(r1) and bad == 0


def main():
    ok = True
    print("K1: Wiederholungscode (5, 3, 5)_3")
    for R in (1, 2, 3):
        r1 = encode.run(3, 5, 1, R, rule=True, fix_code=rep_code(), log=lambda *a: None)
        r2 = encode.run(3, 5, 1, R, rule=True, log=lambda *a: None)
        print(f"  R={R}: mit echtem Code {r1['result']}, frei {r2['result']} "
              f"({r2.get('codewords')} Woerter)")
        ok &= r1['result'] == 'SAT' and r2['result'] == 'SAT'
    print("K2: RS-Code [8, 4, 5]_7, Regel aus")
    code = rs_code()
    for R in (1, 2, 3):
        t0 = time.time()
        r = encode.run(7, 8, 4, R, rule=False, fix_code=code, log=lambda *a: None)
        print(f"  R={R}: mit echtem Code {r['result']}, {r['iters']} Iter., "
              f"{r.get('codewords')} Woerter im Ball")
        ok &= r['result'] == 'SAT' and r['iters'] == 1
    print("K3: Nachschlage-Literale der Gradregel am RS-Code [8, 4, 5]_7 (R = 3)")
    ok &= k3(code)
    print("KONTROLLEN", "ok" if ok else "FEHLER")
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
