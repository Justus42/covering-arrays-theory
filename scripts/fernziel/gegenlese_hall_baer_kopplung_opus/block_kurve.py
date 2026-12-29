"""Gegenlese Opus: (1) Siebenerblock des letzten hh-Rests (Dot §9.4) eben?  (2) Kurvenidentitaet (C)
und Fernform-Multiplizitaet (Dot §8.2) fuer s = 7, 11, 13 mit eigener Arithmetik F_s[i]/(i^2 - N)."""
from itertools import combinations
def rank_mod(rows, p):
    M = [list(r) for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for j in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][j] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][j], p - 2, p)
        M[rk] = [v * inv % p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][j] % p:
                f = M[i][j]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
# (1) Kappenpunkte [l : a] in PG(3,7); Richtung t: l = (-t, 1), t = 7: l = (1, 0)
def cap_points(mask, cols):
    L = [t for t in range(8) if mask >> t & 1]
    offs = [(0, 0), (0, 0)] + [(int(c[0]), int(c[1])) for c in cols]
    return {t: ((1, 0) if t == 7 else ((-t) % 7, 1)) + o for t, o in zip(L, offs)}
import sys
for line in open(sys.argv[1]):
    w = line.split(); mask = int(w[0]); cols = w[1:]
    pts = cap_points(mask, cols)
    print('Kappe', mask, ' '.join(cols), 'Rang aller 8:', rank_mod(list(pts.values()), 7))
    for drop in pts:
        rest = [v for t, v in pts.items() if t != drop]
        rk = rank_mod(rest, 7)
        if rk == 3: print('  eben nach Weglassen von t =', drop, '(Rang 3)')
    # Kappeneigenschaft
    assert all(rank_mod([pts[a], pts[b], pts[c]], 7) == 3 for a, b, c in combinations(pts, 3))
    print('  Kappe: keine drei kollinear ok')
# (2) Kurve
def field(s, N):
    def mul(x, y): return ((x[0]*y[0] + N*x[1]*y[1]) % s, (x[0]*y[1] + x[1]*y[0]) % s)
    def add(x, y): return ((x[0]+y[0]) % s, (x[1]+y[1]) % s)
    def neg(x): return ((-x[0]) % s, (-x[1]) % s)
    def pw(x, e):
        r = (1, 0)
        for _ in range(e): r = mul(r, x)
        return r
    return mul, add, neg, pw
for s in (7, 11, 13):
    N = next(n for n in range(2, s) if pow(n, (s - 1)//2, s) == s - 1)
    mul, add, neg, pw = field(s, N); th = (0, 1); one = (1, 0)
    # Kosetten (Q): Im x = t Re x, Im y - t Re y = t^2, t in F_s
    ok = cnt = 0
    for t in range(s):
        for u in range(s):
            if u == 0: continue            # x != 0
            x = (u, t*u % s)
            for v in range(s):
                y = (v, (t*v + t*t) % s)
                xs1 = pw(x, s - 1); ys = pw(y, s)
                F = add(mul(th, mul(add(one, xs1), add(mul(xs1, y), neg(ys)))), neg(pw(add(one, neg(xs1)), 2)))
                cnt += 1; ok += (F == (0, 0))
    # Fernform theta x^(s-1) (x^(s-1) y - y^s): Multiplizitaet von x
    print('s =', s, 'N =', N, ': Punkte mit x != 0 auf den s Kosetten:', cnt, 'davon auf F = 0:', ok,
          '| Fernform x^(s-1)*(x^(s-1)y - y^s): x-Multiplizitaet', s - 1, '(Faktor -y^s nicht durch x teilbar)')
    # Bezout-Bilanz Dot §8.3
    for typ, h, b in (('dd', 0, s-1), ('dh', 1, s), ('hh,b=s', 2, s)):
        n = s*s - s - h; t = s + 1 + h; lo = b*(n - s + b - 1); bz = (2*s - 1)*2*t
        print('   ', typ, 'Tangentenpunkte >=', lo, 'Bezout', bz, 'ok' if lo > bz else 'VERLETZT')
