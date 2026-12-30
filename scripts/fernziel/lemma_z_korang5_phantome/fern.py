"""Ferne W-Schichten im Korang 5 mit vorgegebener Symmetrie (CP-SAT, CEGAR).

Gesucht: W subset F_p^5, |W| = p^3 + delta, jede B_ij-Klasse getroffen,
hoechstens ein Punkt je Spaltengerade, W invariant unter einer Gruppe G
(lineare Erzeuger aus phantom_d1.sym_erzeuger), und tau_W >= tau0, d. h.
alpha_W <= |W| - tau0.  CEGAR: Loesung finden, alpha_W exakt bestimmen
(CP-SAT, maximale unabhaengige Menge im Konfliktgraphen); ist alpha zu gross,
die gefundene unabhaengige Menge I sperren (sum_{w in I} x_w <= |I| - 1;
wegen G-Invarianz sperrt das zugleich alle Bilder gI) und weiter.
Aufruf: python3 fern.py p sym delta tau0 zeit
"""
import sys
import time
from ortools.sat.python import cp_model
import geo
import phantom_d1 as P


def mis(g, W, zeit=60.0):
    E = g.konflikte(W)
    m = cp_model.CpModel()
    x = [m.NewBoolVar('') for _ in W]
    for a, b in E:
        m.AddBoolOr([x[a].Not(), x[b].Not()])
    m.Maximize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = zeit
    s.parameters.num_workers = 3
    s.parameters.random_seed = 1
    st = s.Solve(m)
    I = [W[k] for k in range(len(W)) if s.Value(x[k])]
    return len(I), int(s.BestObjectiveBound()), st == cp_model.OPTIMAL, I, len(E)


def suche(p, sym, delta, tau0, zeit=600.0, g=None, log=print):
    g = g or geo.Geo(p)
    gens = P.sym_erzeuger(p, sym)
    rep, orbs = P.bahnen(g, gens)
    m = cp_model.CpModel()
    y = [m.NewBoolVar('o%d' % k) for k in range(len(orbs))]
    X = [y[rep[n]] for n in range(g.N)]
    q3 = p ** 3
    for ij in g.paare:
        k = g.key[ij]
        kl = [[] for _ in range(q3)]
        for n in range(g.N):
            kl[k[n]].append(n)
        for c in range(q3):
            m.AddBoolOr([X[n] for n in kl[c]])
    for i in range(p):
        k = g.linie[i]
        kl = {}
        for n in range(g.N):
            kl.setdefault(k[n], []).append(n)
        for ns in kl.values():
            m.AddAtMostOne([X[n] for n in ns])
    m.Add(sum(len(o) * y[k] for k, o in enumerate(orbs)) == q3 + delta)
    t0 = time.time()
    runden = 0
    besttau = None
    while True:
        rest = zeit - (time.time() - t0)
        if rest <= 1:
            return 'ZEIT', runden, besttau, None
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = rest
        s.parameters.num_workers = 3
        s.parameters.random_seed = 1
        st = s.Solve(m)
        if st == cp_model.INFEASIBLE:
            return 'UNSAT', runden, besttau, None
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return 'ZEIT', runden, besttau, None
        W = [n for n in range(g.N) if s.Value(X[n])]
        al, ub, opt, I, ne = mis(g, W)
        tau = len(W) - ub
        besttau = tau if besttau is None else max(besttau, tau)
        runden += 1
        if len(W) - al >= tau0 and opt:
            return 'GEFUNDEN', runden, len(W) - al, W
        m.Add(sum(X[n] for n in I) <= len(I) - 1)


if __name__ == '__main__':
    p, sym, delta, tau0 = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    zeit = float(sys.argv[5]) if len(sys.argv) > 5 else 600
    t = time.time()
    st, r, bt, W = suche(p, sym, delta, tau0, zeit)
    print('p=%d sym=%s delta=%d tau0=%d status=%s runden=%d max_tau_gesehen=%s zeit=%.0fs'
          % (p, sym, delta, tau0, st, r, bt, time.time() - t))
    if W:
        print('W', W)
