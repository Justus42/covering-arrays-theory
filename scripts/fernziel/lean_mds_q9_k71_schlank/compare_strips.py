#!/usr/bin/env python3
"""Vergleicht zwei Streifenlisten (Dots stripe.cpp --all gegen strip_tmpl.c) als Mengen farbpartitionierter Streifen.
Aufruf: compare_strips.py <repo> <X-id> <i> <dot-dir> <tmpl-dir>"""
import sys, gzip, pathlib
repo, xid, I, ddir, tdir = pathlib.Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]), pathlib.Path(sys.argv[4]), pathlib.Path(sys.argv[5])
X = [tuple(map(int, l.split())) for l in gzip.open(repo / f'data/mds_q9/codes/{xid}.txt.gz', 'rt').read().splitlines()]
Jc = [c for c in range(6) if c != I]
def decode(h):
    v = [0] * 5
    for k in range(4, -1, -1): h, v[k] = divmod(h, 9)
    return tuple(v)
def canon(groups): return (groups[0], frozenset(groups[1:]))
def read(path, fmt):
    S = set()
    for line in path.read_text().splitlines():
        z = list(map(int, line.split()))
        if fmt == 'dot':
            ws = [decode(h) for h in z]; S.add(canon([frozenset(ws[9 * g:9 * g + 9]) for g in range(9)]))
        else:
            g = [set() for _ in range(9)]
            for r in range(81): g[z[6 * r + 5]].add(tuple(z[6 * r:6 * r + 5]))
            S.add(canon([frozenset(x) for x in g]))
    return S
ok = True
for a in range(9):
    d, t = read(ddir / f'{a}.txt', 'dot'), read(tdir / f'{a}.txt', 'tmpl')
    print(f'a={a}: Dot {len(d)}, eigene Vorlagensuche {len(t)}, gleich {d == t}')
    ok &= d == t
print('GLEICH' if ok else 'VERSCHIEDEN')
