"""Exakte Suche nach reinen 1-Phantomen im ebenen Modell (CP-SAT, OR-Tools).

W in F_q^2 ohne 0, |W| = q + 1; fuer jede Richtung d in D: die Gerade durch 0 traegt genau 2 Punkte,
jede andere Gerade der Richtung d genau 1.  (Dann ist Summe(W) = 0 und 0 der Korrekturpunkt, Satz 1.)

Aufruf:
  python3 phantom.py alle9                 alle Loesungen q = 9, Baer-Richtungen; Vergleich mit "Kegelschnitt + Pol"
  python3 phantom.py bmax q b1,b2,.. [tl]  alle Richtungsmengen D mit {0,1,inf} in D, |D| = b: loesbar?
  python3 phantom.py linear q typ [tl]     D = D_K fuer K = Graph von x^s (typ = Zahl s) oder der Spur (typ = spur)
  python3 phantom.py zaehle16 [tl]         Anzahl aller Loesungen q = 16, Baer-Richtungen
"""
import itertools
import sys
import time

from ortools.sat.python import cp_model

from ff import GF, directions, line_id


def modell(F, D):
    q = F.q
    m = cp_model.CpModel()
    pts = [(a, b) for a in range(q) for b in range(q) if (a, b) != (0, 0)]
    x = {p: m.NewBoolVar("") for p in pts}
    for d in D:
        lines = {}
        for p in pts:
            lines.setdefault(line_id(F, d, p), []).append(x[p])
        for l, vs in lines.items():
            m.Add(sum(vs) == (2 if l == 0 else 1))
    return m, pts, x


def loese(F, D, tl=600.0, alle=False, workers=4):
    m, pts, x = modell(F, D)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = workers
    s.parameters.random_seed = 1
    if alle:
        s.parameters.enumerate_all_solutions = True
        s.parameters.num_workers = 1
        sols = []

        class CB(cp_model.CpSolverSolutionCallback):
            def on_solution_callback(self):
                sols.append([p for p in pts if self.Value(x[p])])

        st = s.Solve(m, CB())
        return s.StatusName(st), sols
    st = s.Solve(m)
    W = [p for p in pts if s.Value(x[p])] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return s.StatusName(st), W


def pruefe(F, D, W):
    q = F.q
    if len(set(W)) != q + 1 or (0, 0) in W:
        return False
    for d in D:
        cnt = [0] * q
        for p in W:
            cnt[line_id(F, d, p)] += 1
        if cnt[0] != 2 or any(c != 1 for c in cnt[1:]):
            return False
    return True


def baer_D(F):
    q = F.q
    r = int(round(q ** 0.5))
    sub = [x for x in range(q) if F.pw(x, r) == x]
    return sub, directions(F, [(a, b) for a in sub for b in sub])


def alle9():
    """q = 9: alle reinen Phantome zur Baer-Teilgeraden; jedes ist +-(Kegelschnitt z^perp n Q) u +-z in PG(3,3)."""
    F = GF(9)
    sub, D = baer_D(F)
    st, sols = loese(F, D, alle=True)
    assert st == "OPTIMAL" and all(pruefe(F, D, W) for W in sols)
    neg = lambda p: (F.neg[p[0]], F.neg[p[1]])
    aufQ = lambda p: p[0] == 0 or F.mul[p[1]][F.inv[p[0]]] in sub
    # Bilinearform zur Quadrik Q = {x1 x2^3 - x1^3 x2 = 0} (Vereinigung der D-Geraden durch 0), ueber F_3:
    # b(u, v) = u1 v2^3 + v1 u2^3 - u1^3 v2 - v1^3 u2 ist F_3-bilinear, symmetrisch, b(u,u) = 2 (u1 u2^3 - u1^3 u2).
    def b(u, v):
        t = F.add[F.mul[u[0]][F.pw(v[1], 3)]][F.mul[v[0]][F.pw(u[1], 3)]]
        t2 = F.add[F.mul[F.pw(u[0], 3)][v[1]]][F.mul[F.pw(v[0], 3)][u[1]]]
        return F.sub[t][t2]
    ok = 0
    for W in sols:
        S = set(W)
        sym = all(neg(p) in S for p in W)
        ausser = [p for p in W if not aufQ(p)]
        innen = [p for p in W if aufQ(p)]
        pol = len(ausser) == 2 and len(innen) == 8 and all(b(ausser[0], p) == 0 for p in innen)
        ok += sym and pol
    print("q=9 Baer: %d reine Phantome (Status %s); symmetrisch und von der Form +-(z^perp n Q) u +-z: %d" % (len(sols), st, ok))
    assert ok == len(sols) == 24


def bmax(q, bs, tl):
    F = GF(q)
    rest = list(range(2, q))
    for b in bs:
        erg = {}
        bsp = None
        t = time.time()
        n = 0
        for c in itertools.combinations(rest, b - 3):
            D = [0, 1, q] + list(c)
            st, W = loese(F, D, tl=tl, workers=1)
            erg[st] = erg.get(st, 0) + 1
            n += 1
            if W:
                assert pruefe(F, D, W)
                bsp = bsp or D
        print("q=%d b=%d: %d Richtungsmengen mit {0,1,inf}: loesbar %d, unloesbar %d, offen %d%s"
              % (q, b, n, erg.get("OPTIMAL", 0) + erg.get("FEASIBLE", 0), erg.get("INFEASIBLE", 0), erg.get("UNKNOWN", 0),
                 "  (Bsp. D = %s)" % bsp if bsp else ""), flush=True)


def linear(q, typ, tl):
    F = GF(q)
    if typ == "spur":
        K = [(x, F.trace(x)) for x in range(q)]
    else:
        K = [(x, F.pw(x, int(typ))) for x in range(q)]
    D = directions(F, K)
    st, W = loese(F, D, tl=tl)
    if W:
        assert pruefe(F, D, W)
    print("q=%d K = Graph von %s: |D_K| = %d, reines 1-Phantom: %s"
          % (q, "Spur" if typ == "spur" else "x^" + typ, len(D), {"INFEASIBLE": "keines (UNSAT)", "OPTIMAL": "gefunden", "FEASIBLE": "gefunden"}.get(st, "offen (Zeitlimit)")), flush=True)


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "alle9":
        alle9()
    elif a[1] == "bmax":
        bmax(int(a[2]), [int(v) for v in a[3].split(",")], float(a[4]) if len(a) > 4 else 60.0)
    elif a[1] == "linear":
        linear(int(a[2]), a[3], float(a[4]) if len(a) > 4 else 600.0)
    elif a[1] == "zaehle16":
        F = GF(16)
        sub, D = baer_D(F)
        st, sols = loese(F, D, alle=True, tl=float(a[2]) if len(a) > 2 else 3600.0)
        print("q=16 Baer: %d reine Phantome (Status %s)" % (len(sols), st))
