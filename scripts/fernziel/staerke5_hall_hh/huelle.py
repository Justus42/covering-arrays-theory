r"""Probe zur Abspaltung (Bericht, Lemma A) an echten Boegen: K = Kegelschnitt ohne eine Menge S von s Punkten.
Dann ist jeder Punkt von S sekantenfrei fuer K (wie b im hh-Fall), t = s+1, und Ball-Lavrauw (Satz 39) liefert,
falls |K| >= 2t+2, eine Form phi vom Grad 2t in Geradenkoordinaten mit phi(X x y) = c_y f_y(X)^2 fuer alle y in K.
Geprueft wird: (1) der Loesungsraum der linearen Bedingungen "phi|y* proportional zu f_y^2" hat Dimension 1;
(2) phi ist proportional zu Q(Z) * prod_{m in S} (m.Z)^2 mit dem dualen Kegelschnitt Q = Z1^2 - 4 Z0 Z2, d.h. die
Buendel der sekantenfreien Punkte spalten sich doppelt ab und der Rest ist vom Typ "A2, Kegelschnitt".
Aufruf: huelle.py p s [seed]   (s so gross, dass |K| < 2t+2: Gegenprobe ohne Voraussetzung)"""
import sys, random
from ff import GF

p, s = int(sys.argv[1]), int(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
F = GF(p); q = F.q; A, M = F.add, F.mul
rng = random.Random(seed)
two = A[1][1]
D = [(1, u, M[u][u]) for u in range(q)] + [(0, 0, 1)]
idx = rng.sample(range(q + 1), s); S = [D[i] for i in idx]; K = [P for i, P in enumerate(D) if i not in idx]
t = s + 1; deg = 2 * t; k = len(K)
if k < 2 * t + 2: print('Hinweis: Voraussetzung |K| >= 2t+2 verletzt (Gegenprobe)')


def cross(a, b):
    return (F.sub(M[a[1]][b[2]], M[a[2]][b[1]]), F.sub(M[a[2]][b[0]], M[a[0]][b[2]]),
            F.sub(M[a[0]][b[1]], M[a[1]][b[0]]))


def dot(a, b): return A[A[M[a[0]][b[0]]][M[a[1]][b[1]]]][M[a[2]][b[2]]]


def tangent(P):  # Kegelschnitttangente in P (Geradenkoordinaten)
    if P == (0, 0, 1): return (1, 0, 0)
    u = P[1]; return (M[u][u], F.neg[M[two][u]], 1)


mons = [(i, j, deg - i - j) for i in range(deg + 1) for j in range(deg + 1 - i)]


def evmon(Z):
    pw = [[1] * (deg + 1) for _ in range(3)]
    for c in range(3):
        for e in range(1, deg + 1): pw[c][e] = M[pw[c][e - 1]][Z[c]]
    return [M[M[pw[0][a]][pw[1][b]]][pw[2][c]] for a, b, c in mons]


rows = []
for y in K:
    tans = [tangent(y)] + [cross(y, m) for m in S]
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    U, V = None, None
    for b1 in basis:
        for b2 in basis:
            if b1 < b2 and any(cross(y, b1)) and dot(cross(y, b1), b2) != 0: U, V = b1, b2
    pts = [V] + [tuple(A[U[c]][M[sg][V[c]]] for c in range(3)) for sg in range(q)]
    g = []
    for X in pts:
        val = 1
        for T in tans: val = M[val][dot(T, X)]
        g.append(M[val][val])
    i0 = next(i for i in range(len(pts)) if g[i]); L0 = evmon(cross(y, pts[i0]))
    used = 0
    for i in range(len(pts)):
        if i == i0: continue
        Li = evmon(cross(y, pts[i]))
        rows.append([F.sub(M[Li[c]][g[i0]], M[L0[c]][g[i]]) for c in range(len(mons))])
        used += 1
        if used == deg: break


def nullspace(R, n):
    R = [r[:] for r in R]; piv = []; r0 = 0
    for c in range(n):
        pr = next((i for i in range(r0, len(R)) if R[i][c]), None)
        if pr is None: continue
        R[r0], R[pr] = R[pr], R[r0]; iv = F.inv[R[r0][c]]; R[r0] = [M[x][iv] for x in R[r0]]
        for i in range(len(R)):
            if i != r0 and R[i][c]:
                fct = R[i][c]; R[i] = [F.sub(x, M[fct][y]) for x, y in zip(R[i], R[r0])]
        piv.append(c); r0 += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for fc in free:
        v = [0] * n; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = F.neg[R[i][fc]]
        basis.append(v)
    return basis


NS = nullspace(rows, len(mons))
print('p=%d q=%d s=%d t=%d |K|=%d grad=%d Unbekannte=%d Gleichungen=%d: dim Loesungsraum=%d'
      % (p, q, s, t, k, deg, len(mons), len(rows), len(NS)))
if len(NS) == 1:
    phi = NS[0]
    def ph(Z): return sum_(M[a][b] for a, b in zip(phi, evmon(Z)))
    def sum_(it):
        r = 0
        for x in it: r = A[r][x]
        return r
    def ex(Z):
        v = F.sub(M[Z[1]][Z[1]], M[M[A[two][two]][Z[0]]][Z[2]])
        for m in S: d = dot(m, Z); v = M[v][M[d][d]]
        return v
    ratio = set(); bad = 0
    for _ in range(300):
        Z = tuple(rng.randrange(q) for _ in range(3))
        a, b = ph(Z), ex(Z)
        if (a == 0) != (b == 0): bad += 1
        elif b: ratio.add(F.div(a, b))
    print('  phi = const * Q * prod (m.Z)^2 an 300 Zufallspunkten: %s' %
          ('ja' if bad == 0 and len(ratio) == 1 else 'NEIN (bad=%d, Quotienten=%d)' % (bad, len(ratio))))
