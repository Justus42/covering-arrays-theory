#!/usr/bin/env python3
"""construct_e3.py -- Phantom mit Exzess 3: CA(q^3 + 3; 3, q+1, q) ohne eingebettetes OA.

L = (O \\ {r}) + {y_1, ..., y_4}, O = erweiterter RS-Code [q+1, 3] ueber F_q
(Polynome vom Grad <= 2 auf F_q u {inf}), r = Nullwort, y_j = r mit Symbol 1 an Position j-1.
Prueft rechnerisch:
  (1) L ist ein CA der Staerke 3 (eigene Zaehlung; ausserdem Dateien fuer die Verifier);
  (2) jede Zeile von O \\ {r} hat ein privates 3-Tupel (kommt in L nur in ihr vor),
      muss also in jedem eingebetteten OA liegen;
  (3) (O \\ {r}) + y_j ist fuer kein j ein OA (hat ein doppeltes 3-Tupel).
Aus (2), (3) und |OA| = q^3 folgt: L enthaelt kein OA(q^3; 3, q+1, q).
Aufruf: construct_e3.py q AUSGABEDATEI
"""
import sys, itertools
from collections import Counter

def field(q):
    if q in (3, 5, 7):
        return (lambda a, b: (a + b) % q), (lambda a, b: (a * b) % q)
    assert q == 9  # F_9 = F_3[i]/(i^2+1), a = a0 + 3 a1
    def add(a, b): return (a % 3 + b % 3) % 3 + 3 * ((a // 3 + b // 3) % 3)
    def mul(a, b):
        a0, a1, b0, b1 = a % 3, a // 3, b % 3, b // 3
        return (a0 * b0 - a1 * b1) % 3 + 3 * ((a0 * b1 + a1 * b0) % 3)
    return add, mul

def main():
    q = int(sys.argv[1]); out = sys.argv[2]
    add, mul = field(q)
    O = []
    for a, b, c in itertools.product(range(q), repeat=3):
        O.append(tuple([add(add(a, mul(b, x)), mul(c, mul(x, x))) for x in range(q)] + [c]))
    r = tuple([0] * (q + 1))
    assert r in O and len(set(O)) == q ** 3
    Y = [tuple(1 if p == j else 0 for p in range(q + 1)) for j in range(4)]
    L = [w for w in O if w != r] + Y
    k = q + 1
    trip = list(itertools.combinations(range(k), 3))
    cnt = {T: Counter(tuple(w[i] for i in T) for w in L) for T in trip}
    ok1 = all(len(cnt[T]) == q ** 3 for T in trip)
    exc = sum(sum(cnt[T].values()) - len(cnt[T]) for T in trip) // len(trip)
    priv = all(any(cnt[T][tuple(w[i] for i in T)] == 1 for T in trip) for w in O if w != r)
    def is_oa(M): return all(len(set(tuple(w[i] for i in T) for w in M)) == q ** 3 for T in trip)
    no_oa = not any(is_oa([w for w in O if w != r] + [y]) for y in Y)
    print(f"q={q}: N={len(L)}, CA Staerke 3: {ok1}, Exzess je Tripel: {exc}, "
          f"private Tupel aller O\\r-Zeilen: {priv}, (O\\r)+y nie OA: {no_oa} "
          f"=> kein eingebettetes OA: {ok1 and priv and no_oa}")
    with open(out, 'w') as f:
        for w in L: f.write(' '.join(map(str, w)) + '\n')

if __name__ == '__main__':
    main()
