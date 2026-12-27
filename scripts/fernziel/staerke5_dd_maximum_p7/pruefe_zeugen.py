#!/usr/bin/env python3
"""Unabhaengige Zeugenpruefung (eigene Python-Umsetzung, nur Standardbibliothek).
Liest Zeilen '<typ> klasse r marke (f,s): Untergrenze m, Zeuge: D/A D/A ...' (untergrenze) und
'ERGEBNIS <typ> Marke (f,s): ...' + 'ZEUGE (D=..,A=..,B=..) ...' (exakt2) und prueft je Zeuge:
D in der Klasse (Spur 0, det 2), paarweise verschieden; A Graphmatrix der markierten Spreizung,
paarweise verschieden; B = A D paarweise mit invertierbarer Differenz; jeder Dreier: 6x6-Rang 6
(Gauss ueber F_7, unabhaengig vom C-Code). Spreizungen werden hier neu aufgebaut."""
import re, sys, itertools
p = 7
def dec(e):
    return ((e // 343) % 7, (e // 49) % 7, (e // 7) % 7, e % 7)
def mul(x, y):
    a, b, c, d = x; e, f, g, h = y
    return ((a*e + b*g) % p, (a*f + b*h) % p, (c*e + d*g) % p, (c*f + d*h) % p)
def det(x): return (x[0]*x[3] - x[1]*x[2]) % p
def sub(x, y): return tuple((u - v) % p for u, v in zip(x, y))
def inv(x):
    k = pow(det(x), p - 2, p); a, b, c, d = x
    return ((k*d) % p, (-k*b) % p, (-k*c) % p, (k*a) % p)
def rank(rows):
    rows = [list(r) for r in rows]; rk = 0; ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = pow(rows[rk][c], p - 2, p); rows[rk] = [v * iv % p for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [(v - f * w) % p for v, w in zip(rows[i], rows[rk])]
        rk += 1
    return rk
def field(a0, a1): return (a0, a1, (3*a1) % p, a0)
TAU = (1, 0, 0, 6)
def andre(mask):
    comps = [((0,0,1,0),(0,0,0,1)), ((1,0,0,0),(0,1,0,0))]
    for a0 in range(p):
        for a1 in range(p):
            if a0 == 0 and a1 == 0: continue
            n = (a0*a0 - 3*a1*a1) % p; m = field(a0, a1)
            if (mask >> (n - 1)) & 1: m = mul(TAU, m)
            comps.append(((1, 0, m[0], m[1]), (0, 1, m[2], m[3])))
    return comps
def nearfield():
    i = (0, 1, 6, 0); j = (3, 2, 2, 4); k = mul(i, j)
    I = (1, 0, 0, 1); inv2 = pow(2, p - 2, p); inv3 = pow(3, p - 2, p)
    h = tuple(((I[t] + i[t] + j[t] + k[t]) * inv2) % p for t in range(4))
    s = tuple(((i[t] + j[t]) * inv3) % p for t in range(4))
    G = [I]; q = 0
    while q < len(G):
        for g in (i, j, h, s):
            x = mul(G[q], g)
            if x not in G: G.append(x)
        q += 1
    comps = [((0,0,1,0),(0,0,0,1)), ((1,0,0,0),(0,1,0,0))]
    comps += [((1, 0, m[0], m[1]), (0, 1, m[2], m[3])) for m in G]
    return comps
def datei(fn):
    nums = list(map(int, open(fn).read().split()))
    return [(tuple(nums[8*c:8*c+4]), tuple(nums[8*c+4:8*c+8])) for c in range(len(nums) // 8)]
def inv4(M):
    A = [list(M[i]) + [1 if j == i else 0 for j in range(4)] for i in range(4)]
    for c in range(4):
        piv = next(i for i in range(c, 4) if A[i][c]); A[c], A[piv] = A[piv], A[c]
        iv = pow(A[c][c], p - 2, p); A[c] = [v * iv % p for v in A[c]]
        for i in range(4):
            if i != c and A[i][c]:
                f = A[i][c]; A[i] = [(v - f * w) % p for v, w in zip(A[i], A[c])]
    return [r[4:] for r in A]
def marked(comps, f, s):
    Q = [comps[s][0], comps[s][1], comps[f][0], comps[f][1]]; Qi = inv4(Q); out = set()
    for c, (r0, r1) in enumerate(comps):
        if c in (f, s): continue
        w = [[sum(r[u] * Qi[u][t] for u in range(4)) % p for t in range(4)] for r in (r0, r1)]
        Aa = (w[0][0], w[0][1], w[1][0], w[1][1]); Ab = (w[0][2], w[0][3], w[1][2], w[1][3])
        out.add(mul(inv(Aa), Ab))
    return out
def spread(t):
    if t.startswith('andre:'): return andre(int(t[6:]))
    if t == 'nearfield': return nearfield()
    if t.startswith('datei:'): return datei(t[6:])
    raise ValueError(t)
def dd6(D, B):
    I = (1, 0, 0, 1); rows = []
    for blk in range(3):
        for r in range(2):
            row = []
            for i in range(3):
                X = (D[i], I, tuple((-v) % p for v in B[i]))[blk]
                row += [X[2*r], X[2*r + 1]]
            rows.append(row)
    return rank(rows) == 6
def check(t, f, s, edges):
    A = marked(spread(t), f, s)
    Ds = [e[0] for e in edges]; As = [e[1] for e in edges]; Bs = [mul(a, d) for d, a in edges]
    if len(set(Ds)) != len(Ds) or len(set(As)) != len(As): return False
    for d in Ds:
        if (d[0] + d[3]) % p or det(d) != 2: return False
    if any(a not in A for a in As): return False
    for x, y in itertools.combinations(range(len(edges)), 2):
        if det(sub(Bs[x], Bs[y])) == 0 or det(sub(As[x], As[y])) == 0: return False
    for x, y, z in itertools.combinations(range(len(edges)), 3):
        if not dd6([Ds[x], Ds[y], Ds[z]], [Bs[x], Bs[y], Bs[z]]): return False
    return True
ok = bad = 0; sizes = {}
lines = open(sys.argv[1]).read().splitlines()
for n, line in enumerate(lines):
    m = re.match(r'(\S+) klasse \d+ marke \((\d+),(\d+)\): Untergrenze (\d+), Zeuge:(.*)', line)
    if m:
        t, f, s, size = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))
        edges = [(dec(int(u)), dec(int(v))) for u, v in (w.split('/') for w in m.group(5).split())]
    else:
        m = re.match(r'ERGEBNIS (\S+) Marke \((\d+),(\d+)\): DD-Maximum \S+ (\d+)', line)
        if not m: continue
        t, f, s, size = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))
        z = lines[n + 1]
        edges = [(dec(int(a)), dec(int(b))) for a, b, _ in re.findall(r'\(D=(\d+),A=(\d+),B=(\d+)\)', z)]
    if len(edges) != size: bad += 1; continue
    if check(t, f, s, edges): ok += 1; sizes[t] = max(sizes.get(t, 0), size)
    else: bad += 1; print("FEHLER", line[:80])
print(f"Zeugen geprueft: {ok} bestanden, {bad} fehlerhaft; groesste Zeugen je Typ: {dict(sorted(sizes.items()))}")
