"""Phantom-Test q = 5, delta = 1 (CaDiCaL): reine Phantome je Nabenzahl a, ohne Zeiten.

Erwartet: UNSAT fuer a = 0..5 (a <= 3 schon nach Satz 2 ausgeschlossen),
Kontrolle: das Modell ohne Reinheit (0 in W erlaubt) ist loesbar.
"""
import geo
import sat_d1
from pysat.solvers import Solver


def main():
    g = geo.Geo(5)
    for a in range(5, -1, -1):
        st, W, dt = sat_d1.loese(5, a, 3600.0, g)
        print('q=5 delta=1 rein a=%d: %s' % (a, st))
    cnf = sat_d1.baue(g, None)
    cl = [c for c in cnf.clauses if c != [-1]]
    s = Solver(name='cadical195', bootstrap_with=cl)
    ok = s.solve()
    W = [n for n in range(g.N) if s.get_model()[n] > 0] if ok else []
    s.delete()
    bl, ein, d, sig = g.pruefe(W)
    print('Kontrolle ohne Reinheit: loesbar=%s, 0 in W=%s, blockiert=%s einfach=%s delta=%d' % (ok, 0 in W, bl, ein, d))


if __name__ == '__main__':
    main()
