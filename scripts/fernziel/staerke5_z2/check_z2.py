"""Teil D/E: Proben ohne Suche, nur Standardbibliothek (und z2lib, spreads49).
E1 Lemma T: drei paarweise windschiefe Geraden von PG(4,p), die PG(4,p) aufspannen, haben genau eine Transversale.
E2 Lemma RL: Hebungen w_s = (s^2, s^3), w_inf = 0 eines Regulus; keine drei in einer Hyperebene.
E3 Satz Ue: der Bogen c_s = s^2 in PG(2,p^2) (Paar {x=0, y=0}) als Code, als Geraden in PG(4,p) (dual), Zaehlungen.
E4 additive Fassung in PG(2,p^2): C_s = Multiplikation mit s^2 bzw. s^{-1} (Paar {x=0,y=0}) und mit Klasse 0 (ext).
E5 Ordnung 49: Spreizungsprobe der benutzten Ebenen."""
import itertools, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z2lib import rref_rank, is_spread

def field(p):
    ns = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
    E = [(a, b) for a in range(p) for b in range(p)]
    mul = lambda u, v: ((u[0] * v[0] + ns * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)
    def inv(u):
        return next(v for v in E if mul(u, v) == (1, 0))
    def mat(m):  # x -> x*m als Matrix (Zeilenvektoren)
        return [[m[0], m[1]], [(ns * m[1]) % p, m[0]]]
    return E, mul, inv, mat

def vecmat(x, M, p):
    return tuple(sum(x[k] * M[k][l] for k in range(len(x))) % p for l in range(len(M[0])))

def lemma_T(p, trials, rng):
    pts = [v for v in itertools.product(range(p), repeat=5) if any(v) and v[next(i for i in range(5) if v[i])] == 1]
    def span_pts(B):
        out = set()
        for co in itertools.product(range(p), repeat=len(B)):
            v = [sum(c * b[i] for c, b in zip(co, B)) % p for i in range(5)]
            if any(v):
                k = next(i for i in range(5) if v[i]); iv = pow(v[k], p - 2, p)
                out.add(tuple((x * iv) % p for x in v))
        return out
    ok = 0; done = 0
    while done < trials:
        L = [rng.sample(pts, 2) for _ in range(3)]
        if any(rref_rank(l, p) < 2 for l in L): continue
        if any(rref_rank(L[i] + L[j], p) < 4 for i, j in itertools.combinations(range(3), 2)): continue
        if rref_rank(L[0] + L[1] + L[2], p) < 5: continue
        done += 1
        S = [span_pts(l) for l in L]
        trans = set()
        for P in S[0]:
            for Q in S[1]:
                line = frozenset(span_pts([list(P), list(Q)]))
                if line & S[2]:
                    trans.add(line)
        ok += (len(trans) == 1)
    return ok, done

def lemma_RL(p):
    lifts = []
    for s in range(p):
        w = ((s * s) % p, (s ** 3) % p)
        lifts.append([[1, 0, s, 0, w[0]], [0, 1, 0, s, w[1]]])
    lifts.append([[0, 0, 1, 0, 0], [0, 0, 0, 1, 0]])
    bad = sum(1 for A, B, C in itertools.combinations(lifts, 3) if rref_rank(A + B + C, p) < 5)
    proj_ok = all(rref_rank([r[:4] for r in A] + [r[:4] for r in B], p) == 4 for A, B in itertools.combinations(lifts, 2))
    return bad, proj_ok

def arc_counts(p, cfun):
    E, mul, inv, mat = field(p)
    vis = [s for s in E if s != (0, 0)]
    c = {s: cfun(s, mul, inv) for s in vis}
    from collections import Counter
    cnt = Counter()
    for x in E:
        for s in vis:
            y = tuple((a + b) % p for a, b in zip(mul(x, s), c[s]))
            cnt[(x, y)] += 1
    h = Counter(cnt.values())
    return max(cnt.values()), h[1], h[2]

def dual_lines(p, cfun):
    """Code C' = {(y - x s - t c_s)_s} (Dim. 5); Kern K_s, Geraden A_s = K_s^perp in PG(4,p); O = Z^perp."""
    E, mul, inv, mat = field(p)
    vis = [s for s in E if s != (0, 0)]
    c = {s: cfun(s, mul, inv) for s in vis}
    basis = [tuple(1 if i == k else 0 for i in range(5)) for k in range(5)]  # (x1,x2,y1,y2,t)
    def coord(s, v):
        x = (v[0], v[1]); y = (v[2], v[3]); t = v[4]
        xs = mul(x, s)
        return tuple((y[i] - xs[i] - t * c[s][i]) % p for i in range(2))
    # A_s = Bild der dualen Abbildung: die zwei Koordinatenfunktionale als Vektoren in U = C'^*
    lines = {s: [[coord(s, b)[i] for b in basis] for i in range(2)] for s in vis}
    O = [0, 0, 0, 0, 1]  # verschwindet auf Z = {t = 0}
    bad3 = sum(1 for a, b, d in itertools.combinations(vis, 3) if rref_rank(lines[a] + lines[b] + lines[d], p) < 5)
    badO = sum(1 for s in vis if rref_rank(lines[s] + [O], p) < 3)
    bad2 = sum(1 for a, b in itertools.combinations(vis, 2) if rref_rank(lines[a] + lines[b] + [O], p) < 5)
    return bad3, badO, bad2

def additive_check(p, Cfun, ext=False):
    E, mul, inv, mat = field(p)
    vis = [s for s in E if s != (0, 0)] + ([(0, 0)] if ext else [])
    C = {s: Cfun(s, mul, inv, mat) for s in vis}
    worst = 0
    for x in E:
        for t in E:
            if x == (0, 0) and t == (0, 0): continue
            from collections import Counter
            h = Counter()
            for s in vis:
                y = tuple((a + b) % p for a, b in zip(mul(x, s), vecmat(t, C[s], p)))
                h[y] += 1
            worst = max(worst, max(h.values()))
    return worst

if __name__ == '__main__':
    rng = random.Random(1)
    print('E1 Lemma T, p=3: genau eine Transversale in %d von %d Zufallstripeln' % lemma_T(3, 40, rng))
    for p in (3, 5, 7):
        bad, pj = lemma_RL(p)
        print('E2 Lemma RL, p=%d: Tripel in einer Hyperebene: %d; Projektionen paarweise windschief: %s' % (p, bad, pj))
    sq = lambda s, mul, inv: mul(s, s)
    rc = lambda s, mul, inv: inv(s)
    for p in (3, 5, 7):
        q = p * p
        print('E3 p=%d, c_s=s^2: max/einfach/doppelt = %s, soll (2, %d, %d)' % (p, arc_counts(p, sq), 2 * (q - 1), (q - 1) * (q - 2) // 2))
        print('E3 p=%d, c_s=1/s: max/einfach/doppelt = %s' % (p, arc_counts(p, rc)))
    for p in (3, 5):
        print('E3 dual p=%d, c_s=s^2: Tripel in Hyperebene, O auf Gerade, Paare mit O in Hyperebene = %s' % (p, dual_lines(p, sq)))
    Csq = lambda s, mul, inv, mat: mat(mul(s, s))
    Cinv = lambda s, mul, inv, mat: mat(inv(s))
    for p in (3, 5, 7):
        print('E4 p=%d: C=s^2: max %d; C=s^-1: max %d; C=s^2 mit Klasse 0 (ext): max %d (alle soll 2)'
              % (p, additive_check(p, Csq), additive_check(p, Cinv), additive_check(p, Csq, ext=True)))
        Clin = lambda s, mul, inv, mat: mat(s)
        print('E4 Negativprobe p=%d: C=s (Translation, alle Geraden durch einen Punkt): max %d (soll q-1 = %d); C=s^-1 mit C_0 = 0 (ext): max %d (soll > 2)'
              % (p, additive_check(p, Clin), p * p - 1, additive_check(p, lambda s, mul, inv, mat: mat(inv(s)) if s != (0, 0) else [[0, 0], [0, 0]], ext=True)))
    import spreads49
    for n in ['des', 'andre_0', 'andre_0_1', 'andre_0_2', 'andre_0_3', 'andre_0_1_2', 'andre_0_1_3', 'andre_0_2_4', 'enf']:
        print('E5 %s: Spreizung %s' % (n, is_spread(spreads49.get(n), 7)))
