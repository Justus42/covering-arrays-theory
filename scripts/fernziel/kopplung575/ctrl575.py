"""Positive control and reference counts for the coupling bound at q = 5 (t = 5, k = 7, v = 5).

Usage:
  python3 ctrl575.py array CA_FILE      full control on an explicit CA(N; 5, 7, 5)
  python3 ctrl575.py identity SEED CNT  identity (I_q) and local values on random hole-free S in [5]^3
  python3 ctrl575.py sets               named sets (S_2(5), enumeration witnesses)

All counts from definitions (points, axis lines, planes), integer arithmetic, standard library only.
Local functional (scaled by 21): L(C) = 21 Z_C + 45 T_C - 35 r_C - 105 k_C  (>= 0 is (K5)).
"""
import sys, hashlib, random
from itertools import combinations, product
from collections import defaultdict
from math import comb

q = 5


def cube_counts(S):
    """S: set of (x,y,z) in [q]^3. Returns dict with m,k,Z,T,r,V0..V3, or None if a plane is empty."""
    m = len(S)
    Z = 0
    for d in range(3):
        o = [e for e in range(3) if e != d]
        for v in range(q):
            F = [p for p in S if p[d] == v]
            if not F:
                return None
            a = len({p[o[0]] for p in F}); b = len({p[o[1]] for p in F})
            Z += q * (len(F) - 1) - (a * b - len(F))
    lines = [defaultdict(int) for _ in range(3)]          # lines[d][point with coord d removed]
    for p in S:
        for d in range(3):
            lines[d][p[:d] + p[d + 1:]] += 1
    r = sum(c - 1 for d in range(3) for c in lines[d].values())
    V = [0, 0, 0, 0]
    for w in product(range(q), repeat=3):
        if w in S:
            continue
        D = sum(1 for d in range(3) if (w[:d] + w[d + 1:]) in lines[d])
        V[D] += 1
    return dict(m=m, k=m - q, Z=Z, T=V[3], r=r, V=V)


def L21(c):
    return 21 * c['Z'] + 45 * c['T'] - 35 * c['r'] - 105 * c['k']


def identity_holds(c):
    # 2 Z = 3(q+1)k - 3q(q-1) + q r + V1 - 3 V3
    lhs = 2 * c['Z']
    rhs = 3 * (q + 1) * c['k'] - 3 * q * (q - 1) + q * c['r'] + c['V'][1] - 3 * c['V'][3]
    # and the two counting identities used in its proof
    occ_lines = 3 * c['m'] - c['r']
    ok1 = c['V'][1] + 2 * c['V'][2] + 3 * c['V'][3] == q * occ_lines - 3 * c['m']
    ok2 = c['V'][2] + 3 * c['V'][3] == 3 * q * c['k'] - c['Z']
    return lhs == rhs and ok1 and ok2


def mode_identity(seed, cnt):
    rnd = random.Random(seed)
    done = bad = 0
    minL = None
    while done < cnt:
        m = rnd.randint(q, 40)
        S = set()
        # hole-free: start from a random transversal, add random points
        px, py, pz = list(range(q)), list(range(q)), list(range(q))
        rnd.shuffle(py); rnd.shuffle(pz)
        for i in range(q):
            S.add((px[i], py[i], pz[i]))
        while len(S) < m:
            S.add(tuple(rnd.randrange(q) for _ in range(3)))
        c = cube_counts(S)
        if c is None:
            continue
        done += 1
        if not identity_holds(c):
            bad += 1
        v = L21(c)
        minL = v if minL is None else min(minL, v)
    print(f"identity: seed {seed}, {done} random hole-free sets (|S| = 5..40), identity failures {bad}, min L21 {minL}")
    return bad == 0


def S2(qq=q):
    return {(0, b, b) for b in range(1, qq)} | {(a, 0, (a + 1) % qq) for a in range(1, qq)}


def mode_sets():
    named = {
        'S_2(5)': S2(),
        'enum k=3 witness': {(0, 0, 3), (0, 1, 2), (0, 2, 1), (0, 3, 0), (1, 0, 4), (2, 1, 4), (3, 2, 4), (4, 4, 4)},
        'enum k=4 witness': {(0, 0, 4), (0, 1, 3), (0, 2, 2), (0, 3, 1), (0, 4, 0), (1, 0, 0), (2, 0, 1), (3, 0, 2), (4, 0, 3)},
        'enum k=7 witness': {(0, 0, 1), (0, 0, 2), (0, 0, 3), (0, 0, 4), (0, 1, 0), (0, 2, 0), (0, 3, 0), (0, 4, 0),
                              (1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0)},
        'k=0 transversal': {(i, i, i) for i in range(q)},
    }
    for name, S in named.items():
        c = cube_counts(S)
        print(f"{name}: k={c['k']} Z={c['Z']} T={c['T']} r={c['r']} V={c['V']} L21={L21(c)} identity={identity_holds(c)}")


def mode_array(path):
    data = open(path, 'rb').read()
    rows = [tuple(map(int, l.split())) for l in data.decode().splitlines() if l.strip()]
    A = set(rows)
    n = 7
    N = len(A); d = N - q ** q
    assert len(rows) == N, "duplicate rows"
    assert all(len(x) == n and all(0 <= v < q for v in x) for x in A)
    cols = tuple(range(n))
    proj = lambda x, J: tuple(x[i] for i in J)
    rest = lambda J: tuple(i for i in cols if i not in J)
    cov = [len({proj(x, J) for x in A}) for J in combinations(cols, 5)]
    assert cov == [q ** 5] * comb(n, 5), "not a CA of strength 5"
    cubes = {}
    for J in combinations(cols, 3):
        g = defaultdict(set)
        for x in A:
            g[proj(x, rest(J))].add(proj(x, J))
        assert len(g) == q ** 4
        for key, S in g.items():
            c = cube_counts(S)
            assert c is not None
            cubes[(J, key)] = c
    assert len(cubes) == comb(n, 3) * q ** 4
    sk = sum(c['k'] for c in cubes.values()); sZ = sum(c['Z'] for c in cubes.values())
    sT = sum(c['T'] for c in cubes.values()); sr = sum(c['r'] for c in cubes.values())
    slacks = [L21(c) for c in cubes.values()]
    act = [L21(c) for c in cubes.values() if c['k'] > 0]
    # identity on every cube
    idok = all(identity_holds(c) for c in cubes.values())
    # pairs of cubes over a common 2-face
    Zg = 0                                                    # Z from all 2-faces directly
    pair_min = None; pair_cnt = 0; pair_rf = 0; pair_min_rf = None
    for J in combinations(cols, 2):
        g = defaultdict(set)
        for x in A:
            g[proj(x, rest(J))].add(x)
        for key, F in g.items():
            x0 = next(iter(F))
            a = len({x[J[0]] for x in F}); b = len({x[J[1]] for x in F})
            Zg += q * (len(F) - 1) - (a * b - len(F))
            # r_F: repetitions on the lines inside F (2 directions)
            rF = sum(len(F) - len({proj(x, rest((i,))) for x in F}) for i in J)
            ext = [tuple(sorted(J + (h,))) for h in rest(J)]
            for U, V in combinations(ext, 2):
                cu = cubes[(U, proj(x0, rest(U)))]; cv = cubes[(V, proj(x0, rest(V)))]
                r_union = cu['r'] + cv['r'] - rF
                s = (21 * (cu['Z'] + cv['Z']) + 45 * (cu['T'] + cv['T'])
                     - 35 * (r_union + rF) - 105 * (cu['k'] + cv['k']))
                pair_cnt += 1; pair_rf += rF
                pair_min = s if pair_min is None else min(pair_min, s)
                if rF:
                    pair_min_rf = s if pair_min_rf is None else min(pair_min_rf, s)
    # global quantities
    P = [{proj(x, rest((i,))) for x in A} for i in cols]
    R = sum(N - len(P[i]) for i in cols)
    G = H0 = X = sC3 = 0
    for w in product(range(q), repeat=n):
        if w in A:
            continue
        t = sum(1 for i in cols if proj(w, rest((i,))) in P[i])
        H0 += t == 0; X += comb(t, 2); G += comb(t - 1, 2) if t else 0; sC3 += comb(t, 3)
    Z = Zg
    checks = {
        'sum k_C = 35 d': sk == comb(n, 3) * d,
        'sum Z_C = 5 Z': sZ == q * Z,
        'sum r_C = 15 R': sr == comb(q + 1, 2) * R,
        'sum T_C = sum C(t,3)': sT == sC3,
        'sum T_C <= (7/3) G': 3 * sT <= 7 * G,
        'X = 105 d - Z': X == q * comb(n, 2) * d - Z,
        '76 d = 12500 + Z + G - 5R + H0': 76 * d == 12500 + Z + G - 5 * R + H0,
        'Z + G - 5R >= 35 d': Z + G - 5 * R >= 35 * d,
        'identity (I_5) on all cubes': idok,
        'local (K5) on all cubes': min(slacks) >= 0,
        'pair inequality on all pairs': pair_min >= 0,
    }
    print('file', path, 'SHA256', hashlib.sha256(data).hexdigest())
    print('N', N, 'd', d, 'coverage 21 x', cov[0])
    print('cubes', len(cubes), 'sums k,Z,T,r', (sk, sZ, sT, sr), 'min L21 (all / k>0)', min(slacks), '/', min(act))
    print('pairs', pair_cnt, 'sum r_F', pair_rf, 'min pair slack (all / r_F>0)', pair_min, '/', pair_min_rf)
    print('R G H0 X Z', R, G, H0, X, Z, '| Z+G-5R', Z + G - 5 * R, 'required 35d', 35 * d, '| 76d', 76 * d)
    for k_, v in checks.items():
        print(('OK   ' if v else 'FAIL ') + k_)
    return all(checks.values())


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'array':
        ok = mode_array(sys.argv[2])
    elif mode == 'identity':
        ok = mode_identity(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == 'sets':
        mode_sets(); ok = True
    else:
        raise SystemExit('unknown mode')
    sys.exit(0 if ok else 1)
