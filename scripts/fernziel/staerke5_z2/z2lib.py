"""Gemeinsame Bausteine fuer (Z_2): Spreizungen von PG(3,p) als Liste von 2-dim. Teilraeumen von F_p^4,
Koordinaten der Nebenklassen, SAT-Kodierung der Boegen der Form.  Nur Standardbibliothek + python-sat."""
import itertools

def rref_rank(rows, p):
    """Rang einer Liste von Vektoren ueber F_p."""
    m = [list(r) for r in rows]
    rank = 0; ncol = len(m[0]) if m else 0
    for c in range(ncol):
        piv = None
        for i in range(rank, len(m)):
            if m[i][c] % p:
                piv = i; break
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        inv = pow(m[rank][c], p - 2, p)
        m[rank] = [(x * inv) % p for x in m[rank]]
        for i in range(len(m)):
            if i != rank and m[i][c] % p:
                f = m[i][c]
                m[i] = [(a - f * b) % p for a, b in zip(m[i], m[rank])]
        rank += 1
    return rank

def mat_inv(A, p):
    n = len(A)
    M = [list(A[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i][c] % p)
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], p - 2, p)
        M[c] = [(x * inv) % p for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] % p:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[c])]
    return [row[n:] for row in M]

def is_spread(comps, p):
    """comps: Liste von 2x4-Basen. Spreizung von PG(3,p) <=> p^2+1 Komponenten, paarweise komplementaer."""
    if len(comps) != p * p + 1:
        return False
    for A, B in itertools.combinations(comps, 2):
        if rref_rank(A + B, p) != 4:
            return False
    return True

def coset_maps(comps, p):
    """Fuer jede Komponente S eine Abbildung Punkt-Index -> Nebenklassen-Index (0..p^2-1), 0 = S selbst.
    Punkte von F_p^4 sind Indizes 0..p^4-1 (Ziffern zur Basis p, erste Koordinate hoechstwertig)."""
    n = p ** 4
    pts = [[(i // p ** (3 - k)) % p for k in range(4)] for i in range(n)]
    maps = []
    for S in comps:
        # Ergaenzung zu einer Basis
        basis = [list(r) for r in S]
        for e in ([1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]):
            if rref_rank(basis + [e], p) > len(basis):
                basis.append(e)
            if len(basis) == 4:
                break
        # P = sum alpha_i basis_i  =>  alpha = P * B^{-1}
        Binv = mat_inv(basis, p)
        lab = []
        for P in pts:
            a2 = sum(P[k] * Binv[k][2] for k in range(4)) % p
            a3 = sum(P[k] * Binv[k][3] for k in range(4)) % p
            lab.append(a2 * p + a3)
        maps.append(lab)
    return maps

def spread_from_set(g, p):
    """Fable-Format: Matrix mit erster Zeile v, zweiter Zeile g[v]; Komponenten y = x*M (v = 0..q-1), dazu x = 0."""
    q = p * p
    comps = []
    for v in range(q):
        r1 = [v // p, v % p]; r2 = [g[v] // p, g[v] % p]
        comps.append([[1, 0] + r1, [0, 1] + r2])
    comps.append([[0, 0, 1, 0], [0, 0, 0, 1]])
    return comps

def read_fable(path):
    out = []
    for line in open(path):
        if ':' not in line:
            continue
        head, tail = line.split(':')
        out.append((head.split()[0], [int(t) for t in tail.split()]))
    return out

def normalize_pair(comps, a, b, p):
    """Basiswechsel: Komponente a -> {x=0}, b -> {y=0}. Rueckgabe: Liste (j, M_j) fuer alle j != a,b
    mit S_j = {y = x M_j} in den neuen Koordinaten (P = x*B + y*A)."""
    A, B = comps[a], comps[b]
    Tm = [list(r) for r in B] + [list(r) for r in A]   # Zeilen: neue Basis
    Ti = mat_inv(Tm, p)
    out = []
    for j, S in enumerate(comps):
        if j in (a, b):
            continue
        co = [[sum(S[k][i] * Ti[i][l] for i in range(4)) % p for l in range(4)] for k in range(2)]
        X = [r[:2] for r in co]; Y = [r[2:] for r in co]
        Xi = mat_inv(X, p)
        M = [[sum(Xi[i][k] * Y[k][l] for k in range(2)) % p for l in range(2)] for i in range(2)]
        out.append((j, M))
    return out
