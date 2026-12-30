"""Reine Phantome delta = 1, Korang 5, als SAT (CaDiCaL ueber python-sat).

Wie phantom_d1.py, aber reine Klauselform.  Optional Nabenzahl a mit
Symmetriebrechung (Naben auf den Achsen 0..a-1; zulaessig bei p = 5, weil
dann die Spalten eine Basis bilden und S_5 alle Spalten permutiert).
Aufruf: python3 sat_d1.py p [a|-]   (Zeitgrenze von aussen, timeout)
"""
import sys
import time
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver
import geo


def baue(g, a=None):
    p = g.p
    pool = IDPool(start_from=g.N + 1)
    X = lambda n: n + 1
    cnf = CNF()
    cnf.append([-X(0)])
    q3 = p ** (g.r - 2)
    for ij in g.paare:
        k = g.key[ij]
        kl = [[] for _ in range(q3)]
        for n in range(g.N):
            kl[k[n]].append(X(n))
        for c in range(q3):
            b = 2 if c == k[0] else 1
            e = CardEnc.equals(lits=kl[c], bound=b, vpool=pool, encoding=EncType.seqcounter)
            cnf.extend(e.clauses)
    for i in range(len(g.cols)):
        k = g.linie[i]
        kl = {}
        for n in range(g.N):
            kl.setdefault(k[n], []).append(X(n))
        for ns in kl.values():
            e = CardEnc.atmost(lits=ns, bound=1, vpool=pool, encoding=EncType.pairwise)
            cnf.extend(e.clauses)
    if a is not None:
        for i in range(len(g.cols)):
            ach = [X(g.vielfach(i, l)) for l in range(1, p)]
            if i < a:
                cnf.append(ach)
            else:
                for v in ach:
                    cnf.append([-v])
    return cnf


def naben(g, W):
    S = set(W)
    return [i for i in range(len(g.cols)) if any(g.vielfach(i, l) in S for l in range(1, g.p))]


def alle(g, a=None, grenze=10000, zeit=600.0):
    """Alle reinen Phantome (bis grenze) per Sperrklauseln; Liste der W."""
    cnf = baue(g, a)
    s = Solver(name='cadical195', bootstrap_with=cnf.clauses)
    t0 = time.time()
    out = []
    while len(out) < grenze and time.time() - t0 < zeit:
        if not s.solve():
            s.delete()
            return out, True
        mdl = s.get_model()
        W = [n for n in range(g.N) if mdl[n] > 0]
        out.append(W)
        s.add_clause([-(n + 1) for n in W])
    s.delete()
    return out, False


def loese(p, a=None, zeit=600.0, g=None):
    g = g or geo.Geo(p)
    cnf = baue(g, a)
    s = Solver(name='cadical195', bootstrap_with=cnf.clauses)
    # Zeitgrenze von aussen (timeout): ein Timer-Thread kann CaDiCaL hier nicht
    # zuverlaessig unterbrechen.  Bricht timeout ab, gilt der Lauf als UNKNOWN.
    t0 = time.time()
    r = s.solve()
    dt = time.time() - t0
    W = None
    if r:
        mdl = s.get_model()
        W = [n for n in range(g.N) if mdl[n] > 0]
    s.delete()
    return {True: 'SAT', False: 'UNSAT', None: 'UNKNOWN'}[r], W, dt


if __name__ == '__main__':
    p = int(sys.argv[1])
    a = None if len(sys.argv) <= 2 or sys.argv[2] == '-' else int(sys.argv[2])
    zeit = float(sys.argv[3]) if len(sys.argv) > 3 else 600
    st, W, dt = loese(p, a, zeit)
    print('p=%d a=%s status=%s zeit=%.1fs' % (p, a, st, dt))
    if W:
        print('W', W)
