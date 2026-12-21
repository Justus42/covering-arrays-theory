#!/usr/bin/env python3
"""patterns.py q k -- Vertreter der Normierungsmuster (r_2..r_{k-1}) in [q]^{k-2}
unter Umbenennung der Nicht-Null-Werte (S_{q-1}) und Permutation der Positionen."""
import sys, itertools
q, k = int(sys.argv[1]), int(sys.argv[2])
seen = set()
def canon(r):
    z = sum(1 for v in r if v == 0)
    cnt = {}
    for v in r:
        if v: cnt[v] = cnt.get(v, 0) + 1
    mult = sorted(cnt.values(), reverse=True)
    out = [0]*z
    for lab, m in enumerate(mult, 1): out += [lab]*m
    return tuple(out)
for r in itertools.product(range(q), repeat=k-2):
    seen.add(canon(r))
for c in sorted(seen): print(','.join(map(str, c)))
