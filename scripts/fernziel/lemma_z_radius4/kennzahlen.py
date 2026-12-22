"""Kennzahlen eines Zeugen (unabhaengig von der CNF): Streunerwuerfel von s, Stapelhoehe je
Flaeche durch s, Typen der Wuerfel durch s, Zahl der Aussenpunkte mit t_w = 0, 1, 2, >= 3 je
Abstand (nur Abstand <= R-1, dort liegen alle Achsen in der Kugel).
Aufruf: python3 kennzahlen.py q zeuge.txt [R]
"""
import sys
from collections import Counter
from itertools import combinations, product

q = int(sys.argv[1])
R = int(sys.argv[3]) if len(sys.argv) > 3 else 4
n = q + 2
S = {tuple(int(c) for c in l.strip()) for l in open(sys.argv[2]) if l.strip()}
streu, typ = [], Counter()
for D in combinations(range(n), 3):
    rows = [p for p in S if all(p[c] == 0 for c in range(n) if c not in D)]
    prof = []
    for c in D:
        cnt = [0] * q
        for p in rows:
            cnt[p[c]] += 1
        prof.append(cnt)
    if all(max(c) == 1 for c in prof):
        typ["lateinisch"] += 1
    else:
        g = max(prof[0])
        sw = all(c[0] == 1 for c in prof)
        typ[f"Grenzprofil g={g}" + (", s Streuner" if sw else ", s auf schwerer Ebene")] += 1
        if sw:
            streu.append(D)
hoehe = Counter(F for D in streu for F in combinations(D, 2))
tw = {}
for k in range(1, R):
    for supp in combinations(range(n), k):
        for vals in product(range(1, q), repeat=k):
            w = [0] * n
            for c, v in zip(supp, vals):
                w[c] = v
            w = tuple(w)
            if w in S:
                continue
            t = sum(1 for i in range(n) if any(w[:i] + (v,) + w[i + 1:] in S for v in range(q) if v != w[i]))
            tw.setdefault(k, [0, 0, 0, 0])[min(t, 3)] += 1
print(f"Wuerfel durch s: {dict(sorted(typ.items()))}")
print(f"Streunerwuerfel von s: {' '.join(''.join(map(str, D)) for D in streu) or '-'}")
print(f"max Stapelhoehe ueber einer Flaeche durch s: {max(hoehe.values()) if hoehe else 0}"
      f" (Flaechen mit Hoehe >= 2: {' '.join(''.join(map(str, F)) for F, h in sorted(hoehe.items()) if h >= 2) or '-'})")
print("t_w je Abstand [t=0, 1, 2, >=3]: " + "; ".join(f"{k}: {v}" for k, v in sorted(tw.items())))
