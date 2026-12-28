"""Kernmengen strukturierter Familien, vollstaendig je p in (11, 13, 17, 19):
  (a) alle Binome f = x^k + c x^j, 2 <= j < k <= p-1, c in F_p (c = 0: Monome);
  (b) zum Vergleich der Typ 'p-1 kollinear plus eine' (f = x^(p-1)).
Je Familie: Maximum von b(Z) = min_L |Z \\ L|, Maximum von |Z|, Zahl der K mit
b >= 3, und fuer b >= 3: ob Z ein Bogen ist (keine drei Punkte kollinear).
Z wird im Graphchart bestimmt; fuer jeden Fall mit b >= 3 zusaetzlich
projektiv (kern.zset_proj) gegengerechnet. Exakt, ohne Zufall.
"""
import kern


def info(f, p, Ls):
    Z = kern.zset_graph(f, p)
    occ = kern.line_occ(Z, p, Ls)
    mz = max(occ.values())
    return Z, len(Z) - mz, mz


def main():
    for p in (11, 13, 17, 19):
        Ls = kern.lines(p)
        n = 0
        bmax = (-1, None)
        zmax = (-1, None)
        big = 0
        bogen = 0
        for k in range(2, p):
            for j in range(2, k):
                for c in range(p):
                    if c == 0 and j > 2:
                        continue
                    f = [(pow(x, k, p) + c * pow(x, j, p)) % p for x in range(p)]
                    K = kern.graph_K(f, p)
                    M0, _ = kern.max_line(K, p, Ls)
                    if M0 >= p - 1:
                        continue
                    n += 1
                    Z, b, mz = info(f, p, Ls)
                    if b > bmax[0]:
                        bmax = (b, (k, j, c, len(Z)))
                    if len(Z) > zmax[0]:
                        zmax = (len(Z), (k, j, c, b))
                    if b >= 3:
                        big += 1
                        assert sorted(Z) == sorted(kern.zset_proj(K, p))
                        bogen += (mz <= 2)
        f = [pow(x, p - 1, p) for x in range(p)]
        Z, b, mz = info(f, p, Ls)
        print(f"p={p}: {n} Binome (M0<=p-2); max b={bmax[0]} bei (k,j,c,|Z|)={bmax[1]}; "
              f"max |Z|={zmax[0]} bei (k,j,c,b)={zmax[1]}; b>=3: {big}, davon Bogen: {bogen}; "
              f"Vergleich x^(p-1): |Z|={len(Z)} b={b}")


if __name__ == "__main__":
    main()
