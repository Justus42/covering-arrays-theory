"""Korang 4, Normkurve, delta = 1: gibt es ein reines 1-Phantom?  (Abschnitt 7, CP-SAT)

Spalten v_t = (1, t, t^2, t^3), t in F_q; U_st = <v_s, v_t>.  Gesucht W in F_q^4 ohne 0, |W| = q^2 + 1:
  jede Nebenklasse von U_st traegt genau 1 Punkt, U_st selbst genau 2 (Zentrum 0 = Summe(W), Satz 1),
  (G) keine zwei Punkte von W unterscheiden sich um ein Vielfaches eines v_t.
Nach Lemma 8 haette ein solches W ein Konfliktmatching M_W >= floor(q/2).

Aufruf: python3 korang4.py <q> [zeitlimit]
"""
import itertools
import sys

from ortools.sat.python import cp_model

from ff import GF


def main(q, tl):
    F = GF(q)
    add, mul, neg = F.add, F.mul, F.neg
    pts = [w for w in itertools.product(range(q), repeat=4) if any(w)]
    m = cp_model.CpModel()
    x = {w: m.NewBoolVar("") for w in pts}
    dot = lambda n, w: add[add[mul[n[0]][w[0]]][mul[n[1]][w[1]]]][add[mul[n[2]][w[2]]][mul[n[3]][w[3]]]]
    for s in range(q):
        for t in range(s):
            e1, e2 = neg[add[s][t]], mul[s][t]
            n1, n2 = (e2, e1, 1, 0), (0, e2, e1, 1)          # (X-s)(X-t) und X(X-s)(X-t)
            cls = {}
            for w in pts:
                cls.setdefault((dot(n1, w), dot(n2, w)), []).append(x[w])
            assert len(cls) == q * q
            for key, vs in cls.items():
                m.Add(sum(vs) == (2 if key == (0, 0) else 1))
    for t in range(q):                                        # (G): Geraden der Richtung v_t
        v = (1, t, mul[t][t], mul[t][mul[t][t]])
        cls = {}
        for w in pts:                                         # Schluessel: w - w_0 v
            key = tuple(F.sub[w[i]][mul[w[0]][v[i]]] for i in range(1, 4))
            cls.setdefault(key, []).append(x[w])
        for vs in cls.values():
            m.Add(sum(vs) <= 1)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = 4
    st = sv.Solve(m)
    print("Korang 4, Normkurve, q=%d, delta=1, reines Phantom (Zentrum 0 nicht in W): %s"
          % (q, {"INFEASIBLE": "keines (UNSAT)", "OPTIMAL": "GEFUNDEN", "FEASIBLE": "GEFUNDEN"}.get(sv.StatusName(st), "offen (Zeitlimit)")), flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(sorted(w for w in pts if sv.Value(x[w])))


if __name__ == "__main__":
    main(int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 600.0)
