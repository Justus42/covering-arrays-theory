#!/usr/bin/env python3
import sys, itertools, time
from collections import Counter
sys.dont_write_bytecode = True
import lagen
name = sys.argv[1]
geraden, q, line = lagen.lade(name)
n = len(geraden)
sig = Counter(); t0 = time.time()
for V in range(n):
    d = [L for L, g in enumerate(geraden) if V in g]
    for A, B in itertools.combinations(d, 2):
        r = lagen.lage(geraden, q, line, V, A, B)
        kc = dict(r[1]); ab = tuple(sorted((kc.get('a', 0), kc.get('b', 0)), reverse=True))
        assert set(kc) <= {'a', 'b', 'v'}
        sig[(r[0], ab, kc.get('v', 0), tuple(r[2]), tuple(r[3]), r[4], r[5], r[6] > 0, tuple(k for k, _ in r[8]))] += 1
print(name, 'Lagen', sum(sig.values()), 'Zeit %.0f s' % (time.time() - t0))
for s, c in sorted(sig.items(), key=lambda x: -x[0][0]):
    print('  %5d |' % c, s)
