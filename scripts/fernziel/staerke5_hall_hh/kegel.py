r"""Probe zu Fall A2 (Bericht): Wie gross kann eine Teilmenge K eines nicht ausgearteten Kegelschnitts D sein,
wenn kein Punkt einer Baer-Teilgeraden b auf einer Sekante von K liegt?  Exakt fuer alle Lagen: je ein Vertreter
der drei Geradenbahnen (Sekante, Tangente, Passante) unter PGL(2,q)_D und alle Baer-Teilgeraden auf ihr.
Der Beweis (Fall A2) braucht nur |K| < q-p-1; er zeigt das durch Zaehlen der Sekanten durch einen Punkt
von b ausserhalb von D.  Hier wird das exakte Maximum ausgegeben.
Aufruf: kegel.py p"""
import sys
from ff import GF

p = int(sys.argv[1]); F = GF(p); q = F.q; A, M = F.add, F.mul
D = [(1, u, M[u][u]) for u in range(q)] + [(0, 0, 1)]


def cross(a, b):
    return (F.sub(M[a[1]][b[2]], M[a[2]][b[1]]), F.sub(M[a[2]][b[0]], M[a[0]][b[2]]),
            F.sub(M[a[0]][b[1]], M[a[1]][b[0]]))


def norm(P):
    for c in P:
        if c: iv = F.inv[c]; return tuple(M[x][iv] for x in P)


def dot(a, b): return A[A[M[a[0]][b[0]]][M[a[1]][b[1]]]][M[a[2]][b[2]]]


nsq = next(z for z in range(1, q) if all(M[x][x] != z for x in range(q)))
lines = {'Sekante': (0, 1, 0), 'Tangente': (0, 0, 1), 'Passante': (F.neg[nsq], 0, 1)}


def baer_sublines(l):
    pts = sorted({P for P in (norm((a, b, c)) for a in range(q) for b in range(q) for c in range(q)
                              if (a, b, c) != (0, 0, 0)) if dot(l, P) == 0})
    P1, P2 = pts[0], pts[1]
    proj = [(1, z) for z in range(q)] + [(0, 1)]          # PG(1,q), (x0,x1) <-> x1*P1 + x0*P2 ... s.u.
    def pt(u): return norm(tuple(A[M[u[1]][P1[c]]][M[u[0]][P2[c]]] for c in range(3)))
    def br(u, v): return F.sub(M[u[0]][v[1]], M[u[1]][v[0]])
    subs = set(); n = len(proj)
    for i in range(n):
        for j in range(i + 1, n):
            for h in range(j + 1, n):
                a, b, c = proj[i], proj[j], proj[h]; S = []
                for x in proj:  # Doppelverhaeltnis [a,c][b,x] / ([a,x][b,c]) in F_p u {inf}
                    den = M[br(a, x)][br(b, c)]
                    if den == 0 or F.inFp(F.div(M[br(a, c)][br(b, x)], den)): S.append(pt(x))
                assert len(S) == p + 1
                subs.add(frozenset(S))
    return subs


def mis(n, adj):
    best = [0]
    def rec(cand, size):
        if size + bin(cand).count('1') <= best[0]: return
        if cand == 0: best[0] = size; return
        v = (cand & -cand).bit_length() - 1
        rec(cand & ~adj[v] & ~(1 << v), size + 1)
        rec(cand & ~(1 << v), size)
    rec((1 << n) - 1, 0); return best[0]


tot = 0
for name, l in lines.items():
    subs = baer_sublines(l); mx = 0; dist = {}
    for b in subs:
        V = [P for P in D if norm(P) not in b]
        adj = [0] * len(V)
        for i in range(len(V)):
            for j in range(i + 1, len(V)):
                R = norm(cross(cross(V[i], V[j]), l))   # None: Sekante = l selbst, enthaelt ganz b
                if R is None or R in b: adj[i] |= 1 << j; adj[j] |= 1 << i
        m = mis(len(V), adj); dist[m] = dist.get(m, 0) + 1; mx = max(mx, m)
    tot = max(tot, mx)
    print('p=%d %s: %d Baer-Teilgeraden, max |K| je Lage %s' % (p, name, len(subs), dict(sorted(dist.items()))))
print('p=%d: max |K auf Kegelschnitt| = %d, (q+1)/2 = %d, hh braucht |K| = q-p-1 = %d' % (p, tot, (q + 1) // 2, q - p - 1))
