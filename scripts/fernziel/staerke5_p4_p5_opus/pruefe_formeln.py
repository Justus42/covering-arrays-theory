"""Unabhaengige Probe der Verbotsformeln in spreads.c (nur Standardbibliothek, fester Startwert).

In spreads.c wird jede Bedingung "drei Komponenten von K sind direkt" als
    B_t  nicht in  M + {singulaere 2x2-Matrizen}
mit einer berechneten Matrix M geschrieben.  Hier wird das gegen den direkten Rangtest
(6x6-Matrix aus drei 2-Raeumen in F_p^6) geprueft, und zwar fuer
  * drei Graphen G_r, G_s, G_t = {(x, A x, B x)},
  * E1 = {(x,0,0)} (als Graph mit A = B = 0) und Delta = {(x,x,x)} (A = B = I),
  * E2 = {(0,x,0)}: {E2, G_s, G_t} direkt  <=>  B_t - B_s invertierbar,
  * E3 = {(0,0,x)}: {E3, G_s, G_t} direkt  <=>  A_t - A_s invertierbar (Teilspreizung P).
"""
import random

def rank_mod(M, p):
    M = [row[:] for row in M]; r = 0
    rows, cols = len(M), len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        iv = pow(M[r][c], p - 2, p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
        if r == rows: break
    return r

def mm(X, Y, p): return [[(X[i][0]*Y[0][j] + X[i][1]*Y[1][j]) % p for j in range(2)] for i in range(2)]
def ms(X, Y, p): return [[(X[i][j] - Y[i][j]) % p for j in range(2)] for i in range(2)]
def ma(X, Y, p): return [[(X[i][j] + Y[i][j]) % p for j in range(2)] for i in range(2)]
def det(X, p): return (X[0][0]*X[1][1] - X[0][1]*X[1][0]) % p
def inv(X, p):
    d = pow(det(X, p), p - 2, p)
    return [[X[1][1]*d % p, -X[0][1]*d % p], [-X[1][0]*d % p, X[0][0]*d % p]]
def rnd(p, rng): return [[rng.randrange(p) for _ in range(2)] for _ in range(2)]

def graph_cols(A, B):   # 6x2: Spalten e1,e2 von (x, A x, B x)
    return [[1, 0], [0, 1], A[0], A[1], B[0], B[1]]
def direct(*comps, p):
    M = [sum((c[i] for c in comps), []) for i in range(6)]
    return rank_mod(M, p) == 6

def main():
    rng = random.Random(20270101)
    Z = [[0, 0], [0, 0]]; I = [[1, 0], [0, 1]]
    E2 = [[0, 0], [0, 0], [1, 0], [0, 1], [0, 0], [0, 0]]
    E3 = [[0, 0], [0, 0], [0, 0], [0, 0], [1, 0], [0, 1]]
    for p in (3, 5):
        tests = fails = 0
        for _ in range(20000):
            kind = rng.randrange(3)       # 0: drei Graphen, 1: r = E1, 2: r = Delta
            Ar, Br = (rnd(p, rng), rnd(p, rng)) if kind == 0 else ((Z, Z) if kind == 1 else (I, I))
            As, Bs, At, Bt = rnd(p, rng), rnd(p, rng), rnd(p, rng), rnd(p, rng)
            if det(ms(As, Ar, p), p) == 0 or det(ms(At, Ar, p), p) == 0 or det(ms(At, As, p), p) == 0:
                continue                   # A-Teil ist Teilspreizung (Voraussetzung)
            Mx = ma(Br, mm(mm(ms(Bs, Br, p), inv(ms(As, Ar, p), p), p), ms(At, Ar, p), p), p)
            formel = det(ms(Bt, Mx, p), p) != 0
            rang = direct(graph_cols(Ar, Br), graph_cols(As, Bs), graph_cols(At, Bt), p=p)
            tests += 1; fails += formel != rang
        t2 = f2 = 0
        for _ in range(5000):
            As, Bs, At, Bt = rnd(p, rng), rnd(p, rng), rnd(p, rng), rnd(p, rng)
            t2 += 2
            f2 += (det(ms(Bt, Bs, p), p) != 0) != direct(E2, graph_cols(As, Bs), graph_cols(At, Bt), p=p)
            f2 += (det(ms(At, As, p), p) != 0) != direct(E3, graph_cols(As, Bs), graph_cols(At, Bt), p=p)
        print(f"p = {p}: Tripelformel {tests} Proben, Abweichungen {fails}; E2/E3-Formeln {t2} Proben, Abweichungen {f2}")

if __name__ == "__main__":
    main()
