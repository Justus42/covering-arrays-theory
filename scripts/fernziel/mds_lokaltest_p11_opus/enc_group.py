#!/usr/bin/env python3
"""SAT-Kodierung des zyklischen Gruppenansatzes fuer das lokale Modell, p = 11.

Ansatz (Einschraenkung, kein Satz): Symbole in Z/10, das Wort von T mit a-Symbol s
ist s + (0, g(T), e_i(T), e_j(T), e_k(T)) auf (a, b, i, j, k).  Dann sind alle
Bedingungen W1-W3, G1-G3 aus check_local.py Bedingungen an die Labels:
  Schnitt {a,b,i,j}: alle sechs Differenzen der Labelvektoren (0,g,e_i,e_j)
                     verschieden von denen des anderen Tripels;
  Schnitt {a,b,i}  : (g, e_i) verschieden;
  G1: jede Faser von g hat an jeder Ecke Grad >= 4;
  G2/G3: an jeder Ecke i jede Faser von e_i bzw. g - e_i mindestens 4 Tripel.
Aufruf: enc_group.py > cnf ; Labels werden mit dec_group.py zu Woertern.
"""
import itertools, sys, json

Q = 10
TR = list(itertools.combinations(range(11), 3))
nv = 0
cl = []


def new():
    global nv
    nv += 1
    return nv


def amo(lits):
    n = len(lits)
    if n <= 6:
        for x, y in itertools.combinations(lits, 2):
            cl.append([-x, -y])
        return
    s = [new() for _ in range(n - 1)]
    cl.append([-lits[0], s[0]])
    for k in range(1, n - 1):
        cl.append([-lits[k], s[k]])
        cl.append([-s[k - 1], s[k]])
        cl.append([-lits[k], -s[k - 1]])
    cl.append([-lits[n - 1], -s[n - 2]])


def onehot():
    v = [new() for _ in range(Q)]
    cl.append(v[:])
    amo(v)
    return v


def atleast(lits, k):
    n = len(lits)
    prev = [None] * (k + 1)
    for i in range(1, n + 1):
        cur = [None] * (k + 1)
        x = lits[i - 1]
        for j in range(1, min(i, k) + 1):
            v = new()
            cur[j] = v
            a = prev[j]
            b = prev[j - 1] if j >= 2 else None
            if a is None:
                cl.append([-v, x])
                if j >= 2:
                    cl.append([-v, b])
            else:
                cl.append([-v, a, x])
                if j >= 2:
                    cl.append([-v, a, b])
        prev = cur
    cl.append([prev[k]])


def diff(X, Y):
    D = onehot()
    for x in range(Q):
        for y in range(Q):
            cl.append([-X[x], -Y[y], D[(x - y) % Q]])
    return D


g = {T: onehot() for T in TR}
e = {(T, i): onehot() for T in TR for i in T}
lab = {}  # lab[T][x] fuer x in 'a','b',i : one-hot des Labels
for T in TR:
    lab[T] = {'b': g[T]}
    for i in T:
        lab[T][i] = e[(T, i)]
dif = {}


def D(T, x, y):
    key = (T, x, y)
    if key not in dif:
        if x == 'a':
            dif[key] = [None]  # Platzhalter, Differenz 0 - lab[y]
            neg = onehot()
            for v in range(Q):
                cl.append([-lab[T][y][v], neg[(-v) % Q]])
            dif[key] = neg
        else:
            dif[key] = diff(lab[T][x], lab[T][y])
    return dif[key]


def neq(A, B):
    for v in range(Q):
        cl.append([-A[v], -B[v]])


for T1, T2 in itertools.combinations(TR, 2):
    I = sorted(set(T1) & set(T2))
    if len(I) != 2:
        continue
    keys = ['a', 'b'] + I
    for x, y in itertools.combinations(keys, 2):
        if x == 'a':
            neq(lab[T1][y], lab[T2][y])  # Differenz zu a ist das Label selbst
        else:
            neq(D(T1, x, y), D(T2, x, y))
through = {i: [T for T in TR if i in T] for i in range(11)}
for i in range(11):
    GE = {}
    for T in through[i]:
        for x in range(Q):
            for y in range(Q):
                w = new()
                cl.append([-g[T][x], -e[(T, i)][y], w])
                GE[(T, x, y)] = w
    for x in range(Q):
        for y in range(Q):
            amo([GE[(T, x, y)] for T in through[i]])
    for v in range(Q):
        atleast([g[T][v] for T in through[i]], 4)
        atleast([e[(T, i)][v] for T in through[i]], 4)
        atleast([D(T, 'b', i)[v] for T in through[i]], 4)
# Symmetrie: Translation von b und jeder Koordinate i
cl.append([g[(0, 1, 2)][0]])
for i in range(11):
    cl.append([e[(through[i][0], i)][0]])
print(f"p cnf {nv} {len(cl)}")
print('\n'.join(' '.join(map(str, c)) + ' 0' for c in cl))
with open(sys.argv[1] if len(sys.argv) > 1 else '/dev/null', 'w') as f:
    json.dump({'g': {','.join(map(str, T)): v for T, v in g.items()},
               'e': {','.join(map(str, T)) + ':' + str(i): v for (T, i), v in e.items()}}, f)
