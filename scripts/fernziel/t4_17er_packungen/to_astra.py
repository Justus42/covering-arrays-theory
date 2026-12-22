"""Schritt 3 (Stichprobe): Einzelfaerbungen (220 Objektfarben je Zeile) in das
Eingabeformat von Astras partner.cpp (Tripelfarben in Maskenreihenfolge, der
Anker Q ist der letzte Punkt 10). Fuer jede Faerbung und jede Lage x des
Ankers wird x mit 10 vertauscht (alle 11 Lagen, keine Symmetrieannahme)."""
import sys
from itertools import combinations
n = 11
pairs = list(combinations(range(n), 2))
triples = list(combinations(range(n), 3))
tidx = {t: i for i, t in enumerate(triples)}
masks = [m for m in range(1 << n) if bin(m).count("1") == 3]
for line in sys.stdin:
    f = line.split()
    if f and f[0] == "FAERBUNG":
        f = f[2:]
    col = list(map(int, f))
    assert len(col) == 220
    for x in range(n):
        perm = list(range(n))
        perm[x], perm[n - 1] = perm[n - 1], perm[x]
        out = []
        for m in masks:
            t = tuple(i for i in range(n) if m >> i & 1)
            pre = tuple(sorted(perm[i] for i in t))  # Urbild unter der Vertauschung
            out.append(str(col[55 + tidx[pre]]))
        print("".join(out))
