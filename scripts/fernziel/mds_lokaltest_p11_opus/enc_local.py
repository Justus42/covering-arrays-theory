#!/usr/bin/env python3
"""SAT-Kodierung des lokalen Modells um ein Spaltenpaar (a,b) bei p = 11 (Umgebungsvariable P fuer andere ungerade p).

Objekt: alle 1650 Gewicht-5-Woerter eines hypothetischen (13, 11^9, 5)_11-Codes
mit 0 im Code, deren Traeger {a,b} enthaelt.  Traeger {a,b} u T, T ein Tripel
aus P = {0..10}.  Pro T zehn Woerter, indiziert durch das a-Symbol s in 0..9;
pi_T(s) = b-Symbol, c_i(T,s) = i-Symbol (i in T).

Optionen (Komma-Liste in argv[1]):
  dot   : Dots Modell §3: Zellen paar-disjunkt, Grad 4/5, je i die drei
          Cliquenarten (gleiches T, festes s, festes t).
  k3    : Traeger mit Schnitt {a,b,i}: nicht in allen drei Symbolen gleich.
  ij    : Traeger mit Schnitt {a,b,i,j}: nicht in i und j zugleich gleich.
  freq  : Gradbedingung fuer die Paare (a,i) und (b,i) an der Ecke b bzw. a
          (Astra §7 Bed. 1).
  symm  : erzwungene Symmetrie aus SYMSPEC (Dokument §6).
  nocol : ohne Faerbungen, nur Matrix (Kontrolle).
  sym   : Symmetriebrechung (nur Umbenennungen, siehe Dokument).
Ausgabe: DIMACS auf stdout, Variablenkarte in argv[2] (JSON).
"""
import itertools, json, os, sys

opts = set(sys.argv[1].split(',')) if len(sys.argv) > 1 else {'dot'}
mapfile = sys.argv[2] if len(sys.argv) > 2 else None
p = int(os.environ.get('P', '11'))
Q = p - 1
PTS = range(int(os.environ.get('NPTS', p)))  # NPTS nur fuer Kontrollen
LO = int(os.environ.get('LOFORCE', (p - 3) // 2))  # LOFORCE nur fuer Kontrollen
COL = 'nocol' not in opts  # nocol: nur Matrix (Positivkontrolle der Symmetrie)
TR = list(itertools.combinations(PTS, 3))
TI = {T: n for n, T in enumerate(TR)}

nv = 0
clauses = []


def new():
    global nv
    nv += 1
    return nv


def exactly_one(lits):
    clauses.append(list(lits))
    for x, y in itertools.combinations(lits, 2):
        clauses.append([-x, -y])


def perm_matrix(M):
    for r in range(Q):
        exactly_one([M[r][c] for c in range(Q)])
    for c in range(Q):
        exactly_one([M[r][c] for r in range(Q)])


def amo(lits):
    # Sinz sequential AMO
    n = len(lits)
    if n <= 1:
        return
    s = [new() for _ in range(n - 1)]
    clauses.append([-lits[0], s[0]])
    for k in range(1, n - 1):
        clauses.append([-lits[k], s[k]])
        clauses.append([-s[k - 1], s[k]])
        clauses.append([-lits[k], -s[k - 1]])
    clauses.append([-lits[n - 1], -s[n - 2]])


def atleast(lits, k):
    # sequential counter, s[i][j]: unter den ersten i Literalen mindestens j wahr
    if k <= 0:
        return
    n = len(lits)
    prev = [None] * (k + 1)  # prev[j] fuer i-1; None = falsch (j>=1)
    for i in range(1, n + 1):
        cur = [None] * (k + 1)
        x = lits[i - 1]
        for j in range(1, min(i, k) + 1):
            v = new()
            cur[j] = v
            # v -> prev[j] or x ; v -> prev[j] or prev[j-1]
            a = prev[j]
            b = prev[j - 1] if j - 1 >= 1 else 'T'
            if a is None:
                clauses.append([-v, x])
                if b != 'T':
                    clauses.append([-v, b])
            else:
                clauses.append([-v, a, x])
                if b != 'T':
                    clauses.append([-v, a, b])
        prev = cur
    clauses.append([prev[k]])


P = [[[new() for t in range(Q)] for s in range(Q)] for T in TR]
C = [{i: [[new() for c in range(Q)] for s in range(Q)] for i in T} for T in TR]
for n, T in enumerate(TR):
    perm_matrix(P[n])
    if COL:
        for i in T:
            perm_matrix(C[n][i])

# Z[T][i][t][c]: Wort mit b=t, i=c
Z = [{} for T in TR]
Y = [{} for T in TR]
for n, T in enumerate(TR):
    if not COL:
        continue
    for i in T:
        M = [[new() for c in range(Q)] for t in range(Q)]
        perm_matrix(M)
        for s in range(Q):
            for t in range(Q):
                for c in range(Q):
                    clauses.append([-P[n][s][t], -C[n][i][s][c], M[t][c]])
        Z[n][i] = M
    if 'ij' in opts:
        for i, j in itertools.combinations(T, 2):
            M = [[new() for d in range(Q)] for c in range(Q)]
            perm_matrix(M)
            for s in range(Q):
                for c in range(Q):
                    for d in range(Q):
                        clauses.append([-C[n][i][s][c], -C[n][j][s][d], M[c][d]])
            Y[n][(i, j)] = M


def disjoint(A, B):
    for r in range(Q):
        for c in range(Q):
            clauses.append([-A[r][c], -B[r][c]])


# Paare von Tripeln mit Schnitt {i,j}
for n1, T1 in enumerate(TR):
    for n2 in range(n1 + 1, len(TR)):
        T2 = TR[n2]
        I = sorted(set(T1) & set(T2))
        if len(I) != 2:
            continue
        disjoint(P[n1], P[n2])                   # (a,b)
        for i in (I if COL else []):
            disjoint(C[n1][i], C[n2][i])         # (a,i)  festes s
            disjoint(Z[n1][i], Z[n2][i])         # (b,i)  festes t
        if 'ij' in opts:
            disjoint(Y[n1][tuple(I)], Y[n2][tuple(I)])

# Grad 4/5 in jeder Zelle (Obergrenze folgt aus Paar-Disjunktheit)
through = {i: [n for n, T in enumerate(TR) if i in T] for i in PTS}
for s in range(Q):
    for t in range(Q):
        for i in PTS:
            atleast([P[n][s][t] for n in through[i]], LO)

if 'k3' in opts:
    for i in PTS:
        W = {}
        for n in through[i]:
            for s in range(Q):
                for t in range(Q):
                    for c in range(Q):
                        w = new()
                        clauses.append([-P[n][s][t], -C[n][i][s][c], w])
                        W[(n, s, t, c)] = w
        for s in range(Q):
            for t in range(Q):
                for c in range(Q):
                    amo([W[(n, s, t, c)] for n in through[i]])

if 'freq' in opts:
    for i in PTS:
        for s in range(Q):
            for c in range(Q):
                atleast([C[n][i][s][c] for n in through[i]], LO)
                atleast([Z[n][i][s][c] for n in through[i]], LO)

if 'hole' in opts:
    # Lochbedingung H (Dokument §4) fuer jede Vierermenge Q = {a,b,i,j}: die
    # 90 Woerter mit Traeger Q u {k} lassen in keinem Dreieck von Q ein
    # Lochdreieck frei.  cov_xy(u,v): ein Q-Wort hat (x,y) = (u,v).
    assert 'ij' in opts
    for i, j in itertools.combinations(PTS, 2):
        ns = [n for n, T in enumerate(TR) if i in T and j in T]
        cov = {}

        def mk(key, lits_of):
            for u in range(Q):
                for v in range(Q):
                    o = new()
                    clauses.append([-o] + lits_of(u, v))
                    cov[(key, u, v)] = o
        mk('ab', lambda u, v: [P[n][u][v] for n in ns])
        mk('ai', lambda u, v: [C[n][i][u][v] for n in ns])
        mk('aj', lambda u, v: [C[n][j][u][v] for n in ns])
        mk('bi', lambda u, v: [Z[n][i][u][v] for n in ns])
        mk('bj', lambda u, v: [Z[n][j][u][v] for n in ns])
        mk('ij', lambda u, v: [Y[n][(i, j)][u][v] for n in ns])
        for x in range(Q):
            for y in range(Q):
                for z in range(Q):
                    clauses.append([cov[('ab', x, y)], cov[('ai', x, z)], cov[('bi', y, z)]])
                    clauses.append([cov[('ab', x, y)], cov[('aj', x, z)], cov[('bj', y, z)]])
                    clauses.append([cov[('ai', x, y)], cov[('aj', x, z)], cov[('ij', y, z)]])
                    clauses.append([cov[('bi', x, y)], cov[('bj', x, z)], cov[('ij', y, z)]])

if 'symm' in opts:
    # Erzwungene Symmetrie phi aus der Umgebungsvariablen SYMSPEC (JSON):
    # pi (Punkte), alpha (a-Symbole), beta (b-Symbole), kappa[i] (Symbole von i
    # nach Symbole von pi(i)).  Wortmenge invariant: Wort (T,s,t,c) geht auf
    # (pi T, alpha s, beta t, kappa_i(c_i) an pi(i)).  Implikation in einer
    # Richtung genuegt, da phi endliche Ordnung hat.
    spec = json.loads(os.environ['SYMSPEC'])
    pi, al, be = spec['pi'], spec['alpha'], spec['beta']
    ka = {int(k): v for k, v in spec['kappa'].items()}
    for n, T in enumerate(TR):
        m = TI[tuple(sorted(pi[x] for x in T))]
        for s in range(Q):
            for t in range(Q):
                clauses.append([-P[n][s][t], P[m][al[s]][be[t]]])
            for i in (T if COL else ()):
                for c in range(Q):
                    clauses.append([-C[n][i][s][c], C[m][pi[i]][al[s]][ka[i][c]]])

if 'sym' in opts:
    T0 = TI[(0, 1, 2)]
    for s in range(Q):
        clauses.append([P[T0][s][s]])
        for i in (0, 1, 2):
            clauses.append([C[T0][i][s][s]])
    for i in range(3, len(PTS)):
        n = TI[(0, 1, i)]
        for s in range(Q):
            clauses.append([C[n][i][s][s]])

out = sys.stdout
out.write(f"p cnf {nv} {len(clauses)}\n")
out.write(''.join(' '.join(map(str, c)) + ' 0\n' for c in clauses))
if mapfile:
    with open(mapfile, 'w') as f:
        json.dump({'P': P, 'C': [{str(k): v for k, v in d.items()} for d in C], 'TR': TR}, f)
