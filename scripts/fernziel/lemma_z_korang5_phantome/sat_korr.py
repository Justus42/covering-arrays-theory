"""W-Schichten mit vorgegebenem Korrekturmultiset P, rein (P cap W leer), SAT.

1_W - 1_P hat in jeder B_ij-Klasse die Summe 1, also
|W cap (z + B_ij)| = 1 + #(P cap (z + B_ij)) (mit Vielfachheit).
Ist P cap W nicht leer, schaelt Lemma P (ST4 §4, jeder Korang) einen Punkt ab;
fuer die Frage "nah oder nicht" genuegen daher reine Faelle.
Aufruf: python3 sat_korr.py p fall [naben]   (fall: Gewicht von u in P = {0, u}, 0 = Doppelpunkt)
Zeitgrenze von aussen (timeout).  Mit "naben" wird Satz 3 als Zusatzbedingung
benutzt (jedes reine Zentrum hat >= p - 1 Naben); nur erlaubt, wenn P getrennt
ist (u - 0 in keinem U_ijk), was das Skript prueft.
"""
import sys
import time
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver
import geo


def getrennt(g, P):
    import itertools
    ps = sorted(set(P))
    if len(ps) < len(P):
        return False
    for a, b in itertools.combinations(ps, 2):
        d = g.pts[g.sub(a, b)]
        for i, j, k in itertools.combinations(range(len(g.cols)), 3):
            if geo.rang([g.cols[i], g.cols[j], g.cols[k], d], g.p) == 3:
                return False
    return True


def baue(g, P, naben=False):
    p = g.p
    pool = IDPool(start_from=g.N + 1)
    X = lambda n: n + 1
    cnf = CNF()
    for n in set(P):
        cnf.append([-X(n)])
    q3 = p ** (g.r - 2)
    for ij in g.paare:
        k = g.key[ij]
        kl = [[] for _ in range(q3)]
        for n in range(g.N):
            kl[k[n]].append(X(n))
        soll = [1] * q3
        for n in P:
            soll[k[n]] += 1
        for c in range(q3):
            e = CardEnc.equals(lits=kl[c], bound=soll[c], vpool=pool, encoding=EncType.seqcounter)
            cnf.extend(e.clauses)
    for i in range(len(g.cols)):
        k = g.linie[i]
        kl = {}
        for n in range(g.N):
            kl.setdefault(k[n], []).append(X(n))
        for ns in kl.values():
            cnf.extend(CardEnc.atmost(lits=ns, bound=1, vpool=pool, encoding=EncType.pairwise).clauses)
    if naben:
        assert getrennt(g, P), 'Satz 3 verlangt getrennte Korrekturmenge'
        for c in set(P):
            hub = [X(g.add(c, g.vielfach(i, l))) for i in range(len(g.cols)) for l in range(1, p)]
            cnf.extend(CardEnc.atleast(lits=hub, bound=len(g.cols) - 1, vpool=pool, encoding=EncType.seqcounter).clauses)
    return cnf


def loese(g, P, zeit=None, naben=False):
    cnf = baue(g, P, naben)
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


def u_fall(g, w):
    """Basisvektor-Koordinaten (Spaltenbasis) mit Gewicht w: u = v_0 + ... + v_{w-1}."""
    if w == 0:
        return 0
    x = [0] * g.r
    for i in range(w):
        x = [(a + b) % g.p for a, b in zip(x, g.cols[i])]
    return geo.enc(tuple(x), g.p)


if __name__ == '__main__':
    p, w = int(sys.argv[1]), int(sys.argv[2])
    nb = len(sys.argv) > 3 and sys.argv[3] == 'naben'
    g = geo.Geo(p)
    u = u_fall(g, w)
    st, W, dt = loese(g, [0, u], None, nb)
    print('p=%d delta=2 P={0,u}, u Summe von %d Spalten, naben=%s, getrennt=%s: status=%s zeit=%.1fs'
          % (p, w, nb, getrennt(g, [0, u]), st, dt))
    if W:
        print('pruefe', g.pruefe(W))
        print('W', W)
