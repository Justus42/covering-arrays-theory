"""lagen.py -- schreibt eine Lage mit ihren bekannten Schichten als Wortliste fuer typ.c.

Aufruf: python3 lagen.py NAME [UEBERDECKUNG]
  pgQ        PG(2,Q), Lage ((oo),{l_oo,[x=0]}); Schichten: c x^2 + m x + t und c/x + m x + t, c != 0
  pg8netze   PG(2,8), alle Netze der Lage (exakte Ueberdeckung mit dem angegebenen Programm)
  pg8rein    PG(2,8), nur die 70 reinen Netze a0 + b0 x + c g(x) (festes g und c) aus Lemma P
  tw27       Ebene des Praehalbkoerpers x*m = x m + x^3 m^9 ueber GF(27); Schichten k x^4 + x*m + b, k = 1, -1
  cm81       Coulter-Matthews-Ebene zu f = x^14 ueber GF(81); Schicht -f(x-a) + b
  dickson81  Ebene des Dickson-Halbkoerpers der Ordnung 81; Schichten (x o mu) o x + m o x + t, mu im Mittelkern

Format: "q n", dann q^2 Zeilen "A B w_1..w_n" (Gerade ausserhalb V: Punkt auf a, Punkt auf b, Punkte auf den
n sichtbaren Geraden), dann die Zahl der Schichten und je Schicht "S name" und q^2 Zeilen "w_1..w_n".
Zusatzgerade a = [x=0], b = l_oo; die sichtbaren Geraden sind x = c, c != 0, in aufsteigender Reihenfolge.
"""
import subprocess
import sys
import itertools
from koerper import Koerper


def schreibe(q, xs, geraden, schichten):
    """geraden: Liste (A, B, f) mit f: x -> y; schichten: Liste (name, [f, ...])"""
    out = ['%d %d' % (q, len(xs))]
    for A, B, f in geraden:
        out.append('%d %d ' % (A, B) + ' '.join(str(f(x)) for x in xs))
    out.append(str(len(schichten)))
    for name, fs in schichten:
        out.append('S ' + name)
        for f in fs:
            out.append(' '.join(str(f(x)) for x in xs))
    sys.stdout.write('\n'.join(out) + '\n')


def pg(q):
    F = Koerper(q)
    A, M, I = F.add, F.mul, F.inv
    xs = list(range(1, q))
    ger = [(t, m, (lambda x, m=m, t=t: A[M[m][x]][t])) for m in range(q) for t in range(q)]
    return F, xs, ger


def pg_schichten(F):
    q, A, M, I = F.q, F.add, F.mul, F.inv
    s = []
    for c in range(1, q):
        s.append(('P%d' % c, [(lambda x, c=c, m=m, t=t: A[A[M[c][M[x][x]]][M[m][x]]][t])
                              for m in range(q) for t in range(q)]))
    for c in range(1, q):
        s.append(('H%d' % c, [(lambda x, c=c, m=m, t=t: A[A[M[c][I[x]]][M[m][x]]][t])
                              for m in range(q) for t in range(q)]))
    return s


def pg8netze(prog):
    q = 8
    F, xs, ger = pg(q)
    A, M, I = F.add, F.mul, F.inv
    # alle 4480 Boegen der Form nach Lemma P (STAERKE5_BZ_FABLE.md): a0 + b0 x + c g(x)
    gs = [('x^2', lambda x: M[x][x]), ('x^4', lambda x: F.pw(x, 4))]
    for x0 in range(q):
        gs.append(('1/(x+%d)' % x0, (lambda x, x0=x0: I[A[x][x0]] if x != x0 else 0)))
    woerter, herkunft = {}, []
    for gi, (gn, g) in enumerate(gs):
        for c in range(1, q):
            for b0 in range(q):
                for a0 in range(q):
                    w = tuple(A[A[a0][M[b0][x]]][M[c][g(x)]] for x in xs)
                    assert w not in woerter
                    woerter[w] = len(herkunft)
                    herkunft.append((gi, c))
    liste = list(woerter)
    assert len(liste) == 4480
    # Bogenpruefung gegen alle Geraden
    gw = [tuple(f(x) for x in xs) for _, _, f in ger]
    for w in liste:
        assert all(sum(1 for u, v in zip(w, z) if u == v) <= 2 for z in gw)
    k = len(xs)
    if prog is None:
        sch = []
        for gi, (gn, g) in enumerate(gs):
            for c in range(1, q):
                sch.append(('%s:c%d' % (gn, c), [(lambda x, w=w: w[x - 1]) for w in liste if herkunft[woerter[w]] == (gi, c)]))
        schreibe(q, xs, ger, sch)
        return
    spalte = {}
    for i, j in itertools.combinations(range(k), 2):
        for s in range(q):
            for t in range(q):
                spalte[(i, s, j, t)] = len(spalte)
    ein = ['%d %d %d' % (len(spalte), len(liste), k * (k - 1) // 2)]
    for w in liste:
        ein.append(' '.join(str(spalte[(i, w[i], j, w[j])]) for i, j in itertools.combinations(range(k), 2)))
    out = subprocess.run([prog], input='\n'.join(ein) + '\n', capture_output=True, text=True, check=True).stdout
    netze = [tuple(int(v) for v in z.split()[1:]) for z in out.splitlines() if z.startswith('L')]
    sch = []
    for nr, netz in enumerate(netze):
        typen = {herkunft[i] for i in netz}
        name = ('rein:%s:c%d' % (gs[next(iter(typen))[0]][0], next(iter(typen))[1])) if len(typen) == 1 else 'gemischt'
        sch.append((name, [(lambda x, w=liste[i]: w[x - 1]) for i in netz]))
    schreibe(q, xs, ger, sch)


def tw27():
    F = Koerper(27)
    A, M = F.add, F.mul
    q = 27
    stern = [[A[M[x][m]][M[F.pw(x, 3)][F.pw(m, 9)]] for m in range(q)] for x in range(q)]
    xs = list(range(1, q))
    ger = [(b, m, (lambda x, m=m, b=b: A[stern[x][m]][b])) for m in range(q) for b in range(q)]
    sch = []
    for name, k in (('+x^4', 1), ('-x^4', F.neg[1])):
        sch.append((name, [(lambda x, k=k, m=m, b=b: A[A[M[k][F.pw(x, 4)]][stern[x][m]]][b])
                           for m in range(q) for b in range(q)]))
    schreibe(q, xs, ger, sch)


def cm81():
    F = Koerper(81)
    A, M = F.add, F.mul
    q = 81
    f = [F.pw(x, 14) for x in range(q)]
    xs = list(range(1, q))
    ger = [(A[f[F.neg[a]]][b], a, (lambda x, a=a, b=b: A[f[F.sub(x, a)]][b])) for a in range(q) for b in range(q)]
    sch = [('-f(x-a)+b', [(lambda x, a=a, b=b: A[F.neg[f[F.sub(x, a)]]][b]) for a in range(q) for b in range(q)])]
    schreibe(q, xs, ger, sch)


def dickson81():
    F = Koerper(9)
    A, M = F.add, F.mul
    nu = next(v for v in range(2, 9) if all(M[x][x] != v for x in range(9)))     # Nichtquadrat
    q = 81

    def kr(u, v):
        a, b, c, d = u % 9, u // 9, v % 9, v // 9
        return A[M[a][c]][M[nu][M[F.pw(b, 3)][F.pw(d, 3)]]] + 9 * A[M[a][d]][M[b][c]]

    def pl(u, v):
        return A[u % 9][v % 9] + 9 * A[u // 9][v // 9]

    K = [[kr(u, v) for v in range(q)] for u in range(q)]
    assert all(K[u][v] == K[v][u] for u in range(q) for v in range(u))
    assert all(sorted(K[u]) == list(range(q)) for u in range(1, q))
    assert all(K[u][1] == u for u in range(q))
    mitte = [mu for mu in range(1, q)
             if all(K[K[x][mu]][y] == K[x][K[mu][y]] for x in range(q) for y in range(q))]
    assert len(mitte) == 8
    nichtass = any(K[K[x][y]][z] != K[x][K[y][z]] for x in range(1, q, 7) for y in range(1, q, 5) for z in range(1, q, 3))
    assert nichtass
    xs = list(range(1, q))
    ger = [(t, m, (lambda x, m=m, t=t: pl(K[m][x], t))) for m in range(q) for t in range(q)]
    sch = []
    for mu in mitte:
        g = [K[K[x][mu]][x] for x in range(q)]
        sch.append(('mu=%d' % mu, [(lambda x, g=g, m=m, t=t: pl(pl(g[x], K[m][x]), t))
                                   for m in range(q) for t in range(q)]))
    schreibe(q, xs, ger, sch)


if __name__ == '__main__':
    name = sys.argv[1]
    if name == 'pg8netze':
        pg8netze(sys.argv[2])
    elif name == 'pg8rein':
        pg8netze(None)
    elif name.startswith('pg'):
        F, xs, ger = pg(int(name[2:]))
        schreibe(F.q, xs, ger, pg_schichten(F))
    else:
        {'tw27': tw27, 'cm81': cm81, 'dickson81': dickson81}[name]()
