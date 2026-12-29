"""S2 (CP-SAT): W-Schichten der Normkurve im Korang 4 ohne volle sichere 2-Flaeche (Huerde 1).

Aufruf: python3 s2_4d_sat.py p delta zeitlimit worker [modus]
W in F_p^4, |W| = p^2 + delta, (B) jede Nebenklasse jedes U_L (L Sekante) getroffen, (G) jede Gerade mit
Spaltenrichtung hoechstens einmal; verboten: eine Nebenklasse c + V (P(V) sichere Gerade) liegt ganz in W.
Nach Satz B + Korollar R4* ist "W enthaelt eine sichere 2-Flaeche" gleichwertig zu tau_W = delta
(delta im Bereich von Satz B). modus 'hyp': zusaetzlich jede affine Hyperebene verfehlt >= p - 1 - delta
Punkte (keine Konzentration im Sinn von E4).
"""
import sys
import itertools
from ortools.sat.python import cp_model
import nklib as k


def main():
    p, delta = int(sys.argv[1]), int(sys.argv[2])
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 300.0
    nw = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    modus = sys.argv[5] if len(sys.argv) > 5 else "flaeche"
    S = k.secant_set(p)
    K = [k.kpoint(t, p) for t in range(p)]
    V4 = list(itertools.product(range(p), repeat=4))
    idx = {v: i for i, v in enumerate(V4)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in V4]
    m.Add(sum(x) == p * p + delta)
    m.Add(x[idx[(0, 0, 0, 0)]] == 1)
    for a, b in itertools.combinations(range(p), 2):
        U = k.annihilator([K[a], K[b]], p)
        cls = {}
        for v in V4:
            cls.setdefault((k.dot(U[0], v, p), k.dot(U[1], v, p)), []).append(x[idx[v]])
        for lits in cls.values():
            m.AddBoolOr(lits)
    for kk in K:
        seen = set()
        for v in V4:
            if v in seen:
                continue
            L = [tuple((v[i] + s * kk[i]) % p for i in range(4)) for s in range(p)]
            seen.update(L)
            m.AddAtMostOne([x[idx[w]] for w in L])
    nsafe = 0
    for a, b in k.all_lines_rref(p):
        if k.line_points(a, b, p) & S:
            continue
        nsafe += 1
        U = k.annihilator([a, b], p)
        cls = {}
        for v in V4:
            cls.setdefault((k.dot(U[0], v, p), k.dot(U[1], v, p)), []).append(x[idx[v]])
        for lits in cls.values():
            m.Add(sum(lits) <= p * p - 1)
    if modus == "hyp":
        for u in k.pg_points(p):
            if len(k.roots(u, p)) > 1:
                continue
            cls = {}
            for v in V4:
                cls.setdefault(k.dot(u, v, p), []).append(x[idx[v]])
            for lits in cls.values():
                m.Add(sum(lits) <= p * p + delta - (p - 1 - delta))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_search_workers = nw
    sv.parameters.random_seed = 7
    st = sv.Solve(m)
    print("p=%d delta=%d modus=%s (sichere Geraden %d): %s" % (p, delta, modus, nsafe, sv.StatusName(st)), flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = sorted(v for v in V4 if sv.Value(x[idx[v]]))
        out = "zeuge_4d_p%d_d%d_%s.txt" % (p, delta, modus)
        with open(out, "w") as f:
            for w in W:
                f.write(" ".join(map(str, w)) + "\n")
        print("  Zeuge:", out)


if __name__ == "__main__":
    main()
