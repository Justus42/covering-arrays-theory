"""KORANG4-Q4-EXAKT: je Kandidat bei q = 4 entscheiden, ob ein zulaessiges W mit #W <= 20 existiert.

Modell wie korang4_suche.build_ilp (x_v in {0,1}, je verschiedenem U und Nebenklasse >= 1, x_0 = 1),
geloest mit OR-Tools CP-SAT. Auftrag: docs/fernziel/AUFTRAG_KORANG4_Q4_EXAKT.md.

Aufrufe:
  python3 korang4_q4_exakt.py gate0 <outdir> <workers>
  python3 korang4_q4_exakt.py lauf <outdir> <workers> <frist-unix> [id ...]
  python3 korang4_q4_exakt.py stab <outdir>
"""
import json
import os
import sys
import time
from itertools import permutations, product

import ortools
from ortools.sat.python import cp_model

from korang4_gf import GF, Vec4
from korang4_suche import (cand_FA, cand_FB1, candidate_list, coset_labels, criterion,
                           distinct_U, normalize)
import korang4_pruef as B

BAU4 = ["0001", "1001", "2011", "3011", "1331", "0331"]
BAU4_W = ("0000 0010 0020 0030 1100 1110 1200 1230 1300 1320 2100 2130 2200 2220 2300 2310 "
          "3100 3120 3200 3210 3300 3330").split()
K4L_LB = {3: 10, 4: 18}  # Satz K4' (#W >= q^2 + min delta)
FA_LB = {4: 20}          # Satz FA (delta >= q)


def parse(s):
    return tuple(int(c) for c in s)


def coset_rows(V, lambdas):
    rows = []
    for U, _ in distinct_U(V, lambdas):
        lab, ncos = coset_labels(V, U)
        groups = [[] for _ in range(ncos)]
        for w in range(V.n):
            groups[lab[w]].append(w)
        rows.extend(groups)
    return rows


def solve(q, lambdas, kmax=None, lb=None, minimize=False, tlim=60.0, workers=4, seed=0):
    """CP-SAT. kmax: Sum x <= kmax (Entscheidung); minimize: Sum x minimieren."""
    V = Vec4(GF(q))
    rows = coset_rows(V, lambdas)
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{v}") for v in range(V.n)]
    m.Add(x[0] == 1)
    for r in rows:
        m.AddBoolOr([x[v] for v in r])
    if kmax is not None:
        m.Add(sum(x) <= kmax)
    if lb is not None:
        m.Add(sum(x) >= lb)
    if minimize:
        m.Minimize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = float(tlim)
    s.parameters.num_workers = workers
    s.parameters.random_seed = seed
    t0 = time.time()
    st = s.Solve(m)
    wall = time.time() - t0
    out = {"status": s.StatusName(st), "wall_s": round(wall, 2), "zeilen": len(rows),
           "num_branches": s.NumBranches(), "num_conflicts": s.NumConflicts(),
           "workers": workers, "seed": seed, "zeitgrenze_s": tlim, "kmax": kmax, "lb_schnitt": lb}
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = [v for v in range(V.n) if s.Value(x[v])]
        out["W"] = W
        out["W_koord"] = ["".join(map(str, V.decode(w))) for w in W]
        out["best"] = len(W)
        out["kriterium_A"] = bool(criterion(V, lambdas, W)[0])
        out["kriterium_B"] = bool(B.criterion_dual(q, lambdas, [V.decode(w) for w in W]))
    if minimize:
        out["schranke"] = s.BestObjectiveBound()
    return out


# ---------------------------------------------------------------- Stabilisator
def stabilizer(q, lambdas):
    """Alle g in GL(4,q), die die Menge der projektiven Spaltenpunkte erhalten.
    g ist durch die Bilder einer Basis aus Spaltenpunkten bestimmt: g(p_i) = c_i * s_{pi(i)}."""
    F = GF(q)
    V = Vec4(F)
    pts = [normalize(F, tuple(l)) for l in lambdas]
    P = set(pts)
    basis = None
    for combo in permutations(range(len(pts)), 4):
        if V.rank([pts[i] for i in combo]) == 4:
            basis = [pts[i] for i in combo]
            break
    # Matrix-Inverse der Basis (Spalten) ueber F
    Binv = _inverse(F, [list(col) for col in zip(*basis)])
    G = []
    for img in permutations(range(len(pts)), 4):
        targets = [pts[i] for i in img]
        if V.rank(targets) < 4:
            continue
        for cs in product(range(1, q), repeat=4):
            cols = [tuple(F.mul[c][y] for y in t) for c, t in zip(cs, targets)]
            Tm = [list(r) for r in zip(*cols)]       # Spalten = Bilder
            g = _matmul(F, Tm, Binv)
            if all(normalize(F, _apply(F, g, p)) in P for p in pts):
                G.append(tuple(tuple(r) for r in g))
    return sorted(set(G))


def _apply(F, g, x):
    out = []
    for row in g:
        s = 0
        for a, b in zip(row, x):
            s = F.add[s][F.mul[a][b]]
        out.append(s)
    return tuple(out)


def _matmul(F, A, Bm):
    n = len(A)
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                s = F.add[s][F.mul[A[i][k]][Bm[k][j]]]
            out[i][j] = s
    return out


def _inverse(F, M):
    n = len(M)
    A = [list(r) + [1 if i == j else 0 for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c])
        A[c], A[p] = A[p], A[c]
        inv = F.inv[A[c][c]]
        A[c] = [F.mul[inv][v] for v in A[c]]
        for i in range(n):
            if i != c and A[i][c]:
                f = A[i][c]
                A[i] = [F.sub[a][F.mul[f][b]] for a, b in zip(A[i], A[c])]
    return [r[n:] for r in A]


# ---------------------------------------------------------------- Kandidaten
def q4_candidates():
    lst = {c["id"]: c for c in candidate_list() if c["q"] == 4}
    order = ["q4_FA", "q4_FB1", "q4_FB2_3_3", "q4_FC"]
    out = [lst[i] for i in order]
    V = Vec4(GF(4))
    lam = [parse(s) for s in BAU4]
    out.append({"id": "q4_BAU4", "q": 4, "familie": "BAU4",
                "beschreibung": "ChatGPT, Frobenius r = 2 (R3_TQ_KORANG4_BAU_CHATGPT.md Anhang B)",
                "lambdas": [list(l) for l in lam], "L": len(distinct_U(V, lam))})
    out += [lst[f"q4_FD{i:02d}"] for i in range(20)]
    return out


def known22(cid):
    """Bekannte 22er-Loesungen: korang4_ilp_2.csv (Durchgang 2) und BAU4 (ChatGPT)."""
    if cid == "q4_BAU4":
        return BAU4_W
    import csv
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..",
                     "docs", "fernziel", "messung", "korang4_ilp_2.csv")
    for r in csv.DictReader(open(p)):
        if r["id"] == cid and r["best"] == "22":
            return r["W_koord"].split()
    return None


# ---------------------------------------------------------------- Gate 0
def gate0(out, workers):
    os.makedirs(out, exist_ok=True)
    log, fails = [], 0
    t_start = time.time()

    def rep(name, ok, info):
        nonlocal fails
        fails += (not ok)
        line = f"{'OK  ' if ok else 'FAIL'} {name}: {info}"
        log.append(line)
        print(line, flush=True)

    res = {}
    for name, lam, want in (("q3_FB1", cand_FB1(GF(3)), 11), ("q3_FA", cand_FA(GF(3)), 12)):
        r = solve(3, lam, minimize=True, tlim=120, workers=workers)
        res[name] = r
        rep(f"G0.1 {name} optimal {want}", r["status"] == "OPTIMAL" and r["best"] == want
            and r["kriterium_A"] and r["kriterium_B"],
            f"Status {r['status']}, |W| = {r.get('best')}, {r['wall_s']} s")
    lamFA = cand_FA(GF(4))
    r = solve(4, lamFA, kmax=19, tlim=max(60.0, 15 * 60 - (time.time() - t_start) - 30),
              workers=workers)
    res["q4_FA_le19"] = r
    rep("G0.2 q4 FA, Sum x <= 19 unzulaessig (ohne FA-Schnitt)", r["status"] == "INFEASIBLE",
        f"Status {r['status']}, {r['wall_s']} s, Konflikte {r['num_conflicts']}, Zweige {r['num_branches']}")
    W22 = known22("q4_FA")
    okB = W22 is not None and len(W22) == 22 and B.criterion_dual(4, lamFA, [parse(s) for s in W22])
    rep("G0.3 q4 FA, bekanntes W (22) zulaessig (Programm B)", okB, f"|W| = {len(W22) if W22 else None}")
    log.append(f"GATE0 {'PASSED' if fails == 0 else 'FAILED'} ({len(log)} Pruefungen, {fails} Fehler), "
               f"{time.time() - t_start:.1f} s")
    print(log[-1])
    with open(os.path.join(out, "q4ex_gate0.txt"), "w") as fh:
        fh.write(f"ortools {ortools.__version__}, workers {workers}\n" + "\n".join(log) + "\n")
    with open(os.path.join(out, "q4ex_gate0.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    return fails == 0


# ---------------------------------------------------------------- Lauf
def lauf(out, workers, frist, ids=None):
    os.makedirs(os.path.join(out, "kand"), exist_ok=True)
    cands = q4_candidates()
    if ids:
        cands = [c for c in cands if c["id"] in ids]
    for c in cands:
        path = os.path.join(out, "kand", c["id"] + ".json")
        if os.path.exists(path):
            continue
        rec = dict(c)
        lam = [tuple(l) for l in c["lambdas"]]
        rest = frist - time.time()
        if rest < 120:
            rec["ergebnis"] = "nicht gerechnet"
            json.dump(rec, open(path, "w"), indent=1)
            print(c["id"], "nicht gerechnet", flush=True)
            continue
        lb = max(K4L_LB[4], FA_LB[4] if c["familie"] == "FA" else 0)
        s1 = solve(4, lam, kmax=20, lb=lb, tlim=min(45 * 60, rest), workers=workers)
        rec["stufe1"] = s1
        if s1["status"] in ("FEASIBLE", "OPTIMAL"):
            rec["ergebnis"] = "<= 20"
            json.dump(rec, open(path, "w"), indent=1)
            print(c["id"], "TREFFER", s1["best"], flush=True)
            return c["id"]
        if s1["status"] == "INFEASIBLE":
            rest = frist - time.time()
            s2 = solve(4, lam, kmax=21, lb=lb, tlim=max(10.0, min(15 * 60, rest)), workers=workers)
            rec["stufe2"] = s2
            if s2["status"] in ("FEASIBLE", "OPTIMAL"):
                rec["ergebnis"] = "= 21"
            elif s2["status"] == "INFEASIBLE":
                W22 = known22(c["id"])
                ok22 = W22 is not None and B.criterion_dual(4, lam, [parse(s) for s in W22])
                rec["ergebnis"] = "= 22" if ok22 else ">= 22"
            else:
                rec["ergebnis"] = ">= 21 (Stufe 2 offen)"
        else:
            rec["ergebnis"] = "offen"
        json.dump(rec, open(path, "w"), indent=1)
        print(c["id"], rec["ergebnis"], s1["wall_s"], rec.get("stufe2", {}).get("wall_s"), flush=True)
    return None


def main():
    cmd = sys.argv[1]
    if cmd == "gate0":
        sys.exit(0 if gate0(sys.argv[2], int(sys.argv[3])) else 1)
    elif cmd == "lauf":
        hit = lauf(sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), set(sys.argv[5:]) or None)
        print("TREFFER" if hit else "kein Treffer", hit)
    elif cmd == "stab":
        out = sys.argv[2]
        os.makedirs(out, exist_ok=True)
        res = {}
        for c in q4_candidates():
            G = stabilizer(4, c["lambdas"])
            res[c["id"]] = {"ordnung": len(G), "L": c["L"]}
            print(c["id"], c["L"], len(G), flush=True)
        json.dump(res, open(os.path.join(out, "q4ex_stab.json"), "w"), indent=1)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
