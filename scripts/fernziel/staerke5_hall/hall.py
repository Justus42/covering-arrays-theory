r"""Hall-Spreizung von PG(3,p) aus F_{p^2}, Bahnen verborgener Paare, normierte Spreizmengen.
Nur Standardbibliothek.  F_{p^2} = F_p[i]/(i^2 - n), n Nichtquadrat; Element (a,b) = a + b i.
Punkte von Z = F_{p^2}^2 als Vektoren (x1,x2,y1,y2) ueber F_p.
Komponenten: geerbt m in F_{p^2}\F_p: {(x, x m)}; abgeleitet (R') alpha: {(alpha s, alpha t): s,t in F_p}."""
import itertools, sys

def nonsq(p):
    return next(n for n in range(2, p) if pow(n, (p - 1) // 2, p) == p - 1)

class F2:
    def __init__(s, p):
        s.p = p; s.n = nonsq(p)
        s.els = [(a, b) for a in range(p) for b in range(p)]
    def mul(s, u, v):
        p = s.p
        return ((u[0]*v[0] + s.n*u[1]*v[1]) % p, (u[0]*v[1] + u[1]*v[0]) % p)
    def add(s, u, v): return ((u[0]+v[0]) % s.p, (u[1]+v[1]) % s.p)
    def sub(s, u, v): return ((u[0]-v[0]) % s.p, (u[1]-v[1]) % s.p)
    def frob(s, u): return (u[0], (-u[1]) % s.p)
    def inv(s, u):
        p = s.p; N = (u[0]*u[0] - s.n*u[1]*u[1]) % p; Ni = pow(N, p-2, p)
        return ((u[0]*Ni) % p, (-u[1]*Ni) % p)
    def mat(s, m):
        """Matrix der Multiplikation x -> x m auf Zeilenvektoren (x1,x2)."""
        a, b = m; return [[a, b], [(b*s.n) % s.p, a]]

def rank(rows, p):
    m = [list(r) for r in rows]; rk = 0
    for c in range(len(m[0]) if m else 0):
        piv = next((i for i in range(rk, len(m)) if m[i][c] % p), None)
        if piv is None: continue
        m[rk], m[piv] = m[piv], m[rk]; iv = pow(m[rk][c], p-2, p)
        m[rk] = [(x*iv) % p for x in m[rk]]
        for i in range(len(m)):
            if i != rk and m[i][c] % p:
                f = m[i][c]; m[i] = [(a - f*b) % p for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk

def minv(A, p):
    n = len(A); M = [list(A[i]) + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i][c] % p)
        M[c], M[piv] = M[piv], M[c]; iv = pow(M[c][c], p-2, p)
        M[c] = [(x*iv) % p for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[c])]
    return [r[n:] for r in M]

def hall_spread(p):
    """Liste (label, basis 2x4).  label = ('h', m) geerbt oder ('d', alpha) abgeleitet."""
    K = F2(p); comps = []
    for m in K.els:
        if m[1] == 0: continue          # m in F_p: Regulus R, entfernt
        M = K.mat(m)
        comps.append((('h', m), [[1, 0] + M[0], [0, 1] + M[1]]))
    alphas = [(1, 0)] + [(c, 1) for c in range(p)]   # F_{p^2}^*/F_p^*
    for al in alphas:
        comps.append((('d', al), [[al[0], al[1], 0, 0], [0, 0, al[0], al[1]]]))
    return comps

def regular_spread(p):
    K = F2(p); comps = []
    for m in K.els:
        M = K.mat(m); comps.append((('r', m), [[1, 0] + M[0], [0, 1] + M[1]]))
    comps.append((('r', 'inf'), [[0, 0, 1, 0], [0, 0, 0, 1]]))
    return comps

def is_spread(comps, p):
    if len(comps) != p*p + 1: return False
    return all(rank(A + B, p) == 4 for (_, A), (_, B) in itertools.combinations(comps, 2))

def canon(S, p):
    """kanonische Form eines 2-dim. Teilraums (RREF als Tupel)."""
    m = [list(r) for r in S]; rk = 0
    for c in range(4):
        piv = next((i for i in range(rk, 2) if m[i][c] % p), None)
        if piv is None: continue
        m[rk], m[piv] = m[piv], m[rk]; iv = pow(m[rk][c], p-2, p)
        m[rk] = [(x*iv) % p for x in m[rk]]
        for i in range(2):
            if i != rk and m[i][c] % p:
                f = m[i][c]; m[i] = [(a - f*b) % p for a, b in zip(m[i], m[rk])]
        rk += 1
    return tuple(tuple(r) for r in m)

def apply(g, S, p):
    return [[sum(r[k]*g[k][l] for k in range(4)) % p for l in range(4)] for r in S]

def group_gens(p):
    """Erzeuger (4x4 auf Zeilenvektoren) der geerbten Gruppe: Skalare aus F_{p^2}^*, GL(2,p) auf (x,y), Frobenius."""
    K = F2(p); gens = []
    # Skalar lambda: (x,y) -> (x lam, y lam)
    for lam in [(0, 1), (1, 1)]:
        M = K.mat(lam); g = [[0]*4 for _ in range(4)]
        for i in range(2):
            for j in range(2): g[i][j] = M[i][j]; g[2+i][2+j] = M[i][j]
        gens.append(g)
    # GL(2,p): (x,y) -> (a x + c y, b x + d y)  [Zeilenvektor (x,y) mal [[a,b],[c,d]]]
    for (a, b, c, d) in [(1, 1, 0, 1), (0, 1, 1, 0), (nonsq(p), 0, 0, 1)]:
        g = [[0]*4 for _ in range(4)]
        for i in range(2):
            g[i][i] = a; g[i][2+i] = b; g[2+i][i] = c; g[2+i][2+i] = d
        gens.append(g)
    # Frobenius: (x1,x2) -> (x1,-x2)
    g = [[0]*4 for _ in range(4)]
    g[0][0] = 1; g[1][1] = p-1; g[2][2] = 1; g[3][3] = p-1
    gens.append(g)
    return gens

def perm_gens(comps, p):
    idx = {canon(S, p): i for i, (_, S) in enumerate(comps)}
    out = []
    for g in group_gens(p):
        out.append([idx[canon(apply(g, S, p), p)] for _, S in comps])
    return out

def pair_orbits(comps, p):
    n = len(comps); gens = perm_gens(comps, p)
    seen = {}; orbs = []
    for a in range(n):
        for b in range(a+1, n):
            if (a, b) in seen: continue
            orb = [(a, b)]; seen[(a, b)] = len(orbs); k = 0
            while k < len(orb):
                x, y = orb[k]; k += 1
                for g in gens:
                    u, v = sorted((g[x], g[y]))
                    if (u, v) not in seen: seen[(u, v)] = len(orbs); orb.append((u, v))
            orbs.append(orb)
    return orbs

def normalize_pair(comps, a, b, p):
    """a -> {x=0}, b -> {y=0}; Rueckgabe [(index, label, M)] mit S_j = {y = x M} fuer j != a,b."""
    A, B = comps[a][1], comps[b][1]
    Ti = minv([list(r) for r in B] + [list(r) for r in A], p)
    out = []
    for j, (lab, S) in enumerate(comps):
        if j in (a, b): continue
        co = [[sum(S[k][i]*Ti[i][l] for i in range(4)) % p for l in range(4)] for k in range(2)]
        X = [r[:2] for r in co]; Y = [r[2:] for r in co]; Xi = minv(X, p)
        M = [[sum(Xi[i][k]*Y[k][l] for k in range(2)) % p for l in range(2)] for i in range(2)]
        out.append((j, lab, M))
    return out

def ptype(comps, a, b):
    return ''.join(sorted(comps[a][0][0] + comps[b][0][0]))

if __name__ == '__main__':
    # Aufruf: hall.py p orbits            -> Bahnen der Paare (Typ, Groesse, Vertreter)
    #         hall.py p pair a b [regular] -> normierte Spreizmenge fuer die Suche (Zeile 'p m', dann 'j d/h m11 m12 m21 m22')
    p = int(sys.argv[1]); mode = sys.argv[2]
    reg = 'regular' in sys.argv
    comps = regular_spread(p) if reg else hall_spread(p)
    assert is_spread(comps, p)
    if mode == 'orbits':
        for k, orb in enumerate(pair_orbits(comps, p)):
            a, b = orb[0]
            print(k, ptype(comps, a, b), len(orb), a, b, comps[a][0], comps[b][0])
    elif mode == 'pair':
        a, b = int(sys.argv[3]), int(sys.argv[4])
        rows = normalize_pair(comps, a, b, p)
        print(p, len(rows))
        for j, lab, M in rows:
            print(j, lab[0], M[0][0], M[0][1], M[1][0], M[1][1])
