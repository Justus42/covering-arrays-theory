#!/usr/bin/env python3
"""Independent witness checker for F3 kernels (no solver constraints reused).
Input: q and a list of lines given as (b, fixed-word) pairs.
Checks: nonempty, Q1 (each point of [q]^(q+1) on 0 or 2 lines), Q2 (parallel distance >= 2),
reports |L_b| for every b and the degree histogram."""
import sys
from itertools import product
from collections import Counter

def check(q, lines):
    n = q + 1
    lines = set(lines)
    assert lines, 'empty family'
    deg = Counter()
    for b, f in lines:
        assert 0 <= b < n and len(f) == q and all(0 <= a < q for a in f)
        for a in range(q):
            deg[f[:b] + (a,) + f[b:]] += 1
    hist = Counter(deg[p] for p in product(range(q), repeat=n))
    q1 = set(hist) <= {0, 2}
    q2 = True
    for b in range(n):
        fs = sorted(f for c, f in lines if c == b)
        for i in range(len(fs)):
            for j in range(i + 1, len(fs)):
                if sum(x != y for x, y in zip(fs[i], fs[j])) < 2:
                    q2 = False
    per = [sum(1 for c, f in lines if c == b) for b in range(n)]
    return q1, q2, per, dict(sorted(hist.items()))

def from_model(cnfmap, model_file):
    true = set()
    for ln in open(model_file):
        if ln.startswith('v '):
            true.update(int(t) for t in ln.split()[1:] if int(t) > 0)
    lines = []
    for ln in open(cnfmap):
        v, b, f = ln.split()
        if int(v) in true:
            lines.append((int(b), tuple(map(int, f))))
    return lines

def from_wordlists(text):
    lines = []
    for row in text.strip().splitlines():
        parts = row.split()
        b = int(parts[0])
        lines += [(b, tuple(map(int, w))) for w in parts[1:]]
    return lines

if __name__ == '__main__':
    q = int(sys.argv[1])
    if sys.argv[2] == '--words':
        lines = from_wordlists(open(sys.argv[3]).read())
    else:
        lines = from_model(sys.argv[2], sys.argv[3])
    q1, q2, per, hist = check(q, lines)
    print('q', q, 'lines', len(set(lines)), 'H_per_direction', per, 'Q1', q1, 'Q2', q2, 'degree_hist', hist)
    for b in range(q + 1):
        print(' ', b, ' '.join(''.join(map(str, f)) for c, f in sorted(set(lines)) if c == b))
    sys.exit(0 if (q1 and q2 and len(set(per)) == 1) else 1)
