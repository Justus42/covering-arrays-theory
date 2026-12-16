#!/usr/bin/env python3
"""Control arrays for KOPPLUNG-686 (standard library only, deterministic).
CA_RS7: Reed-Solomon code over GF(7), length 8 (evaluation points 0..6 and infinity), dimension 6:
  rows (f(0),...,f(6), f_5) for all f = f_0 + ... + f_5 X^5 over GF(7)  -> OA(7^6; 6, 8, 7) (MDS).
  Symbol 6 mapped to 0 in every column -> CA(117649; 6, 8, 6) (every 6-tuple over {0..5} survives).
  Duplicate rows created by the collapse are removed (distinct rows written).
CA_RS7_plus3: three extra random rows (seed 686).
CA_RS7_minus1: first row with all entries in 1..5 removed (negative control).  Such a row is the
  only row covering its own 6-projections (collapsed symbols become 0), so strength 6 must fail.
CA_PAR: all x in Z_6^8 with sum = 0 mod 6 (6^7 rows), strength 6 (degenerate: every section k = 30).
Usage: python3 mkctrl686.py OUTDIR"""
import itertools, random, sys, os
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
def dump(name, R):
    with open(os.path.join(out, name), 'w') as f:
        for r in R: f.write(' '.join(map(str, r)) + '\n')
    return len(R)
rs = set()
for f in itertools.product(range(7), repeat=6):
    row = []
    for x in range(7):
        v = 0
        for c in reversed(f): v = (v * x + c) % 7
        row.append(v)
    row.append(f[5])
    rs.add(tuple(0 if v == 6 else v for v in row))
rs = sorted(rs)
n0 = dump('CA_RS7_6_8_6.txt', rs)
rng = random.Random(686); extra = []
S = set(rs)
while len(extra) < 3:
    r = tuple(rng.randrange(6) for _ in range(8))
    if r not in S: extra.append(r); S.add(r)
n1 = dump('CA_RS7_plus3_6_8_6.txt', rs + extra)
ess = next(i for i, r in enumerate(rs) if min(r) >= 1)
n2 = dump('CA_RS7_minus1_6_8_6.txt', rs[:ess] + rs[ess + 1:])
par = [x + ((-sum(x)) % 6,) for x in itertools.product(range(6), repeat=7)]
n3 = dump('CA_PAR_6_8_6.txt', par)
print('written RS7', n0, 'plus3', n1, 'minus1', n2, 'PAR', n3)
