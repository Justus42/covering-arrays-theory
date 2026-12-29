"""P5: Sondierung fuer Teil 2 (Redei-Stabilitaet). Zwei dicke Traeger (Paar paralleler
Halbgeraden, wie Dots Zwei-Streifen-Probe) A in Richtung u=(1,0), B in Richtung v=(0,1):
A = {(s,0): s in S1} u {(s,sigma): s in S2}, B = {(0,t): t in T1} u {(rho,t): t in T2},
S1,T1 Intervalle. Gesucht: kleinstes d = p^2 - |A+B| bei beiden Traegern dick
(max kollinear <= (p+3)/2, also keine Mehrheitsgerade mit eta >= 2/p). Zum Vergleich: Linie + Zwei-Streifen hat d = p."""
def maxcol(A, p):
    best = 0
    for (u, v) in [(1, m) for m in range(p)] + [(0, 1)]:
        cnt = {}
        for (x, y) in A:
            k = (v * x - u * y) % p
            cnt[k] = cnt.get(k, 0) + 1
        best = max(best, max(cnt.values()))
    return best

for p in [11, 13, 17, 19]:
    best = None
    for h in range(2, p - 1):
        S1 = range(h); S2 = range(h, p)
        for k in range(2, p - 1):
            T1 = range(k); T2 = range(k, p)
            for sigma in range(1, p):
                A = [(s, 0) for s in S1] + [(s, sigma) for s in S2]
                if 2 * maxcol(A, p) > p + 3:
                    continue
                for rho in range(1, p):
                    B = [(0, t) for t in T1] + [(rho, t) for t in T2]
                    if 2 * maxcol(B, p) > p + 3:
                        continue
                    SS = set(((a[0] + b[0]) % p, (a[1] + b[1]) % p) for a in A for b in B)
                    d = p * p - len(SS)
                    if best is None or d < best[0]:
                        best = (d, h, k, sigma, rho, maxcol(A, p), maxcol(B, p))
    d, h, k, sigma, rho, ga, gb = best
    print("P5 p=%d: min d = %d = %.2f p (h=%d,k=%d,sigma=%d,rho=%d; max kollinear A=%d, B=%d)" % (p, d, d / p, h, k, sigma, rho, ga, gb))
