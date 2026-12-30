"""Reine Phantome mit Ueberschuss 1 im Korang 5 (CP-SAT).

Nach dem Summenpunkt-Satz (jeder Korang) ist bei delta = 1 die doppelt
getroffene B_ij-Klasse stets p0 + B_ij mit p0 = Summe(W).  Nach Translation
p0 = 0.  Rein heisst p0 notin W.  Gesucht: W subset V \\ {0} mit
  |W cap B_ij| = 2, |W cap (z + B_ij)| = 1 fuer z notin B_ij,
  hoechstens ein Punkt je Spaltengerade.
Optional: Symmetriegruppe (Erzeuger als 5x5-Matrizen), Nabenzahl a.
Aufruf: python3 phantom_d1.py p [sym] [a] [zeit] [threads]
"""
import sys
import time
from ortools.sat.python import cp_model
import geo


def matmul_pt(M, x, p):
    return tuple(sum(M[r][c] * x[c] for c in range(5)) % p for r in range(5))


def sym_erzeuger(p, name):
    """Lineare Abbildungen, die die Normkurve (affin) permutieren."""
    if name == 'keine':
        return []
    gens = []
    # t -> t + 1 und t -> g t wirken linear auf Polynome vom Grad <= 4:
    # Koordinaten x_k = Koeffizient bzgl. Dual; wir bauen M mit M v_t = v_{f(t)}.
    cols = geo.spalten(p)

    def abb(f):
        # loese M * V = V_f, V = Matrix der ersten 5 Spalten (Vandermonde, invertierbar)
        ts = list(range(5))
        Vm = [[cols[t][k] for t in ts] for k in range(5)]
        Vf = [[cols[f(t) % p][k] for t in ts] for k in range(5)]
        # M = Vf * Vm^{-1}
        inv = mat_inv(Vm, p)
        return [[sum(Vf[r][s] * inv[s][c] for s in range(5)) % p for c in range(5)] for r in range(5)]
    for part in name.split('+'):
        if part == 'trans':
            gens.append(abb(lambda t: t + 1))
        elif part.startswith('mul'):
            g = int(part[3:])
            gens.append(abb(lambda t, g=g: g * t))
        elif part.startswith('skal'):
            l = int(part[4:])
            gens.append([[l if r == c else 0 for c in range(5)] for r in range(5)])
    # Pruefung: jede Abbildung permutiert die Spaltengeraden
    for M in gens:
        for v in cols:
            w = matmul_pt(M, v, p)
            assert any(geo.rang([w, u], p) == 1 for u in cols), 'keine Spaltenpermutation'
    return gens


def mat_inv(A, p):
    n = len(A)
    m = [list(A[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        s = next(i for i in range(c, n) if m[i][c] % p)
        m[c], m[s] = m[s], m[c]
        iv = pow(m[c][c], p - 2, p)
        m[c] = [a * iv % p for a in m[c]]
        for i in range(n):
            if i != c and m[i][c]:
                f = m[i][c]
                m[i] = [(a - f * b) % p for a, b in zip(m[i], m[c])]
    return [row[n:] for row in m]


def bahnen(g, gens):
    p = g.p
    if not gens:
        return list(range(g.N)), [[n] for n in range(g.N)]
    rep = [-1] * g.N
    orbs = []
    for n in range(g.N):
        if rep[n] >= 0:
            continue
        o = [n]
        rep[n] = len(orbs)
        k = 0
        while k < len(o):
            x = g.pts[o[k]]
            for M in gens:
                y = geo.enc(matmul_pt(M, x, p), p)
                if rep[y] < 0:
                    rep[y] = len(orbs)
                    o.append(y)
            k += 1
        orbs.append(o)
    return rep, orbs


def suche(p, sym="keine", a=None, zeit=600.0, threads=4, g=None, alle=False, rein=True):
    g = g or geo.Geo(p)
    gens = sym_erzeuger(p, sym)
    rep, orbs = bahnen(g, gens)
    m = cp_model.CpModel()
    y = [m.NewBoolVar('o%d' % k) for k in range(len(orbs))]
    X = [y[rep[n]] for n in range(g.N)]
    if rein:
        m.Add(X[0] == 0)
    q3 = p ** 3
    for ij in g.paare:
        k = g.key[ij]
        kl = [[] for _ in range(q3)]
        for n in range(g.N):
            kl[k[n]].append(n)
        for c in range(q3):
            m.Add(sum(X[n] for n in kl[c]) == (2 if c == k[0] else 1))
    for i in range(p):
        k = g.linie[i]
        kl = {}
        for n in range(g.N):
            kl.setdefault(k[n], []).append(n)
        for ns in kl.values():
            m.AddAtMostOne([X[n] for n in ns])
    naben = []
    for i in range(p):
        v = g.cols[i]
        naben.append([geo.enc(tuple(l * c % p for c in v), p) for l in range(1, p)])
    hub = [sum(X[n] for n in naben[i]) for i in range(p)]
    if a is not None:
        m.Add(sum(hub) == a)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = zeit
    s.parameters.num_workers = threads
    s.parameters.random_seed = 1
    t0 = time.time()
    st = s.Solve(m)
    dt = time.time() - t0
    W = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = [n for n in range(g.N) if s.Value(X[n])]
    return s.StatusName(st), W, dt, len(orbs)


if __name__ == '__main__':
    p = int(sys.argv[1])
    sym = sys.argv[2] if len(sys.argv) > 2 else 'keine'
    a = None if len(sys.argv) <= 3 or sys.argv[3] == '-' else int(sys.argv[3])
    zeit = float(sys.argv[4]) if len(sys.argv) > 4 else 600
    thr = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    st, W, dt, no = suche(p, sym, a, zeit, thr)
    print('p=%d sym=%s a=%s bahnen=%d status=%s zeit=%.1fs' % (p, sym, a, no, st, dt))
    if W:
        g = geo.Geo(p)
        print('pruefe', g.pruefe(W), 'summe', g.pts[0], len(W))
        print('W', W)
