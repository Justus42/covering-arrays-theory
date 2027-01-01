"""Momente der Koerperblockverteilung einer K-linearen Fastebene (p = 3, 5), exakt.
Fuer jeden Fuenferrahmen F (4 Anker normiert, 5. Komponente Graph (A,B)) ist
t(F) = Zahl der eingebetteten quadratischen Koerper k[J0] mit A, B in k[J0].
Dann ist Sum_J C(b_J,5) = Sum_F t(F) und Sum_J C(b_J,4) = p(p-1)/2 * C(q,4) fuer JEDEN Pseudo-Bogen.
Nur Standardbibliothek; deterministisch."""
import itertools, sys
from math import comb

def run(p):
    q = p*p
    # F_q = F_p[w]/(w^2 - nr), nr Nichtquadrat
    nr = next(a for a in range(2, p) if pow(a, (p-1)//2, p) == p-1)
    def mul(x, y):
        return ((x[0]*y[0] + nr*x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0]) % p)
    F = [(a, b) for a in range(p) for b in range(p)]
    # Komponente zu Kegelschnittpunkt (1, t, t^2): K-Gerade -> F_p-Basis (v, w v) in F_p^6
    def comp(t):
        v = [(1, 0), t, mul(t, t)]
        wv = [mul((0, 1), c) for c in v]
        col = lambda vec: [x for c in vec for x in c]
        return [col(v), col(wv)]          # zwei Vektoren der Laenge 6
    comps = [comp(t) for t in F]
    def solve(Mcols, rhs):
        # loese sum_k x_k Mcols[k] = rhs ueber F_p (Mcols: 6 Vektoren Laenge 6)
        n = 6
        A = [[Mcols[k][r] for k in range(n)] + [rhs[r]] for r in range(n)]
        for c in range(n):
            piv = next(r for r in range(c, n) if A[r][c] % p)
            A[c], A[piv] = A[piv], A[c]
            inv = pow(A[c][c], p-2, p)
            A[c] = [(v*inv) % p for v in A[c]]
            for r in range(n):
                if r != c and A[r][c] % p:
                    f = A[r][c]; A[r] = [(A[r][k] - f*A[c][k]) % p for k in range(n+1)]
        return [A[r][n] for r in range(n)]
    def graph(E, U):
        # U = {(x, Ax, Bx)} bzgl. Basis E (Liste von 6 Vektoren, je 2 pro Achse)
        cs = [solve(E, u) for u in U]       # Koordinaten der beiden Basisvektoren von U
        X0 = [[cs[0][0], cs[1][0]], [cs[0][1], cs[1][1]]]
        X1 = [[cs[0][2], cs[1][2]], [cs[0][3], cs[1][3]]]
        X2 = [[cs[0][4], cs[1][4]], [cs[0][5], cs[1][5]]]
        return X0, X1, X2
    def mm(A, B):
        return [[(A[i][0]*B[0][j] + A[i][1]*B[1][j]) % p for j in range(2)] for i in range(2)]
    def inv(A):
        d = (A[0][0]*A[1][1] - A[0][1]*A[1][0]) % p
        di = pow(d, p-2, p)
        return [[(A[1][1]*di) % p, (-A[0][1]*di) % p], [(-A[1][0]*di) % p, (A[0][0]*di) % p]]
    def scalar(A):
        return A[0][1] % p == 0 and A[1][0] % p == 0 and (A[0][0]-A[1][1]) % p == 0
    def irreducible(A):
        tr = (A[0][0]+A[1][1]) % p; de = (A[0][0]*A[1][1]-A[0][1]*A[1][0]) % p
        return all((x*x - tr*x + de) % p for x in range(p))
    nfields = p*(p-1)//2
    tdist = {}
    S5 = 0
    for fr in itertools.combinations(range(q), 5):
        E = comps[fr[0]] + comps[fr[1]] + comps[fr[2]]
        a0, a1, a2 = graph(E, comps[fr[3]])
        b0, b1, b2 = graph(E, comps[fr[4]])
        # Normierung: 4. Komponente -> Diagonale; Graph der 5. relativ
        A = mm(inv(a1), mm(b1, mm(inv(b0), a0)))
        B = mm(inv(a2), mm(b2, mm(inv(b0), a0)))
        if scalar(A) and scalar(B):
            t = nfields
        else:
            M = B if scalar(A) else A
            N = A if scalar(A) else B
            t = 1 if (irreducible(M) and mm(M, N) == mm(N, M)) else 0
        tdist[t] = tdist.get(t, 0) + 1
        S5 += t
    S4 = nfields*comb(q, 4)
    thr = {5: 16, 7: 26}[p]           # Korollar-26-Schwelle (Nr. 461: q=25 -> 16, q=49 -> 26)
    cap = (thr - 1 - 4)*S4/5          # wenn alle b_J <= thr-1
    print("p=%d q=%d: Koerper je Viererrahmen %d; Sum_J C(b_J,4) = %d (fuer jeden Pseudo-Bogen)" % (p, q, nfields, S4))
    print("  K-lineare Fastebene: t-Verteilung ueber %d Fuenferrahmen %s; Sum_J C(b_J,5) = %d"
          % (comb(q, 5), dict(sorted(tdist.items())), S5))
    print("  Obergrenze von Sum_J C(b_J,5), falls alle Bloecke <= %d: %.1f  (Verhaeltnis %.2f)" % (thr-1, cap, cap/S5))

for p in [int(a) for a in sys.argv[1:]] or [5]:
    run(p)
