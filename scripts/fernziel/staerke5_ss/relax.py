"""relax.py -- Relaxation von (SS): Lagen von PG(2,q) mit j Zusatzgeraden durch V = (oo).

Zusatzgeraden: l_oo, [x=0] (j = 2), dazu [x=1] (j = 3), dazu [x=lam] (j = 4, lam = 2 oder ein weiteres Element).
Die Elationen (x,y) -> (x, y + n x + s) mit Zentrum V bilden eine Gruppe der Ordnung q^2, die regulaer auf den
Punktpaaren zweier sichtbarer Geraden wirkt; die Bahn jedes Bogens der Form ist eine Schicht (Satz E, Nr. 368,
woertlich auch fuer j Zusatzgeraden).  Die Zahl der Boegen durch ein Punktpaar ist also die Zahl der
paarweise bogenfremden Elationsschichten der Lage.

Aufruf: python3 relax.py RELAX q j [lam]      (RELAX: uebersetztes relax.c)
        python3 relax.py RELAX graph q j      (zusaetzlich: Vertraeglichkeitsgraph der Elationsschichten)
"""
import subprocess
import sys
from koerper import Koerper


def lage(F, j, lam=None):
    q, A, M = F.q, F.add, F.mul
    zus = [0, 1] + ([lam if lam is not None else 2] if j >= 4 else [])
    zus = zus[:j - 1]
    xs = [x for x in range(q) if x not in zus]
    k = len(xs)
    assert k + j == q + 1
    zeilen = ['%d %d %d' % (q, k, j)]
    for m in range(q):
        for t in range(q):
            zeilen.append(' '.join(str(A[M[m][x]][t]) for x in xs + zus) + ' %d' % m)   # letzte Spalte: l_oo
    return xs, zus, '\n'.join(zeilen) + '\n'


def zaehle(prog, q, j, lam=None, liste=False):
    F = Koerper(q)
    xs, zus, ein = lage(F, j, lam)
    out = subprocess.run([prog] + (['liste'] if liste else []), input=ein, capture_output=True, text=True, check=True).stdout
    letzte = out.splitlines()[-1].split()
    assert letzte[0] == 'BOEGEN', out[-200:]
    n, knoten = int(letzte[1]), int(letzte[3])
    hist = [int(v) for v in letzte[5:]]
    boegen = [tuple(int(v) for v in z.split()[1:]) for z in out.splitlines() if z.startswith('B ')]
    return F, xs, n, knoten, hist, boegen


def graph(prog, q, j):
    """Vertraeglichkeit der Elationsschichten: S_i, S_k vertraeglich, wenn K_i und e K_k fuer alle Elationen e
    hoechstens zwei sichtbare Punkte teilen."""
    F, xs, n, knoten, hist, boegen = zaehle(prog, q, j, liste=True)
    A, M = F.add, F.mul
    k = len(xs)
    # Schichtpruefung der ersten nicht ergaenzbaren Bahn und Bogenfremdheit: Bahnen als Mengen
    bahnen = []
    for w in boegen:
        b = {tuple(A[A[w[i]][M[nn][xs[i]]]][s] for i in range(k)) for nn in range(q) for s in range(q)}
        assert len(b) == q * q
        paare = {(i, v[i], l, v[l]) for v in b for i in range(k) for l in range(i + 1, k)}
        assert len(paare) == q * q * k * (k - 1) // 2           # jede Bahn ist eine Schicht
        bahnen.append(b)
    assert all(not (bahnen[a] & bahnen[b]) for a in range(n) for b in range(a))      # paarweise bogenfremd
    # groesste Uebereinstimmung je Paar von Bahnen
    mx = [[0] * n for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            best = 0
            u = boegen[a]
            for v in bahnen[b]:
                c = sum(1 for i in range(k) if u[i] == v[i])
                if c > best:
                    best = c
            mx[a][b] = mx[b][a] = best
    adj = [{b for b in range(n) if b != a and mx[a][b] <= 2} for a in range(n)]
    # Zusammenhangskomponenten und groesste Clique (Bron-Kerbosch)
    komp, gesehen = [], set()
    for a in range(n):
        if a not in gesehen:
            st, c = [a], {a}
            while st:
                x = st.pop()
                for y in adj[x]:
                    if y not in c:
                        c.add(y)
                        st.append(y)
            gesehen |= c
            komp.append(c)
    best = [0]

    def bk(r, p, x):
        if not p and not x:
            best[0] = max(best[0], len(r))
            return
        if len(r) + len(p) <= best[0]:
            return
        piv = max(p | x, key=lambda v: len(adj[v] & p))
        for v in list(p - adj[piv]):
            bk(r | {v}, p & adj[v], x & adj[v])
            p.remove(v)
            x.add(v)
    bk(set(), set(range(n)), set())
    cliquen = sum(1 for c in komp if all(adj[x] >= c - {x} for x in c))
    return n, hist, sorted(len(c) for c in komp), cliquen, best[0], max(max(r) for r in mx)


if __name__ == '__main__':
    prog = sys.argv[1]
    if sys.argv[2] == 'graph':
        q, j = int(sys.argv[3]), int(sys.argv[4])
        n, hist, komp, cliquen, gr, mx = graph(prog, q, j)
        print('  q = %2d, j = %d: %d Elationsschichten, paarweise bogenfremd, jede direkt als Schicht geprueft; '
              'Vertraeglichkeitsgraph: Komponenten %s, davon Cliquen %d, groesste Clique %d (Schranke q-1 = %d), '
              'groesste Uebereinstimmung zweier Boegen %d' % (q, j, n, komp, cliquen, gr, q - 1, mx))
    else:
        q, j = int(sys.argv[2]), int(sys.argv[3])
        lam = int(sys.argv[4]) if len(sys.argv) > 4 else None
        F, xs, n, knoten, hist, _ = zaehle(prog, q, j, lam)
        print('  q = %2d, j = %d%s: Boegen durch ein Punktpaar %5d (j(q-1) = %3d) | in einem Oval %5d, nicht in einem Oval %5d '
              '(nach Zahl der Zusatzpunkte: %s) | Knoten %d | (SS_j) %s'
              % (q, j, '' if lam is None else ' (lam = %d)' % lam, n, j * (q - 1), hist[j - 1], n - hist[j - 1],
                 ' '.join(map(str, hist)), knoten, 'gilt' if n <= j * (q - 1) else 'VERLETZT'))
