"""KORANG4-SUCHE: kleinstes |W| mit S = Lambda^{-1}(W) echt, Lambda: F_q^{q+2} -> F_q^4.

Programm A (Kriterium ueber Nebenklassen, ILP mit scipy.optimize.milp / HiGHS).
Auftrag: docs/fernziel/AUFTRAG_KORANG4_SUCHE.md.

Aufrufe:
  python3 korang4_suche.py gate0 <CA_4250_5_7_5.txt> <outdir>
  python3 korang4_suche.py liste <outdir>            # Kandidatenliste (JSON)
  python3 korang4_suche.py ilp <outdir> <id> [<id> ...]  # ILPs einzeln, Ergebnis je JSON
  python3 korang4_suche.py rollout <q> <json> <datei>    # Lambda^{-1}(W) als Array
"""
import json
import math
import os
import random
import sys
import time
from itertools import combinations, product

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

from korang4_gf import GF, Vec4

TLIM = {3: 900, 4: 900, 5: 900, 7: 1800, 8: 1800, 9: 1800}
# Rekordschwellen laut Auftrag (|W| <=)
REKORD = {4: 21, 5: 33}

# Lambda des 4250-Arrays (SPEKTRAL_MESSUNG.md P4), Spalten lambda_0..lambda_6
F0_LAMBDA = [(4, 2, 0, 0), (3, 3, 0, 0), (2, 4, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0),
             (0, 0, 1, 0), (0, 0, 0, 1)]
F0_W = ("0000 0023 0042 0113 0201 0344 0430 1010 1043 1111 1204 1334 1420 1442 2041 "
        "2104 2231 2322 2340 2413 3014 3133 3202 3221 3240 3313 3401 4032 4120 4142 "
        "4203 4212 4301 4424").split()


# ---------------------------------------------------------------- Struktur
def normalize(F, x):
    """Projektiver Repraesentant: erste Koordinate != 0 auf 1 skaliert."""
    for c in x:
        if c:
            inv = F.inv[c]
            return tuple(F.mul[inv][y] for y in x)
    return None


def proj_line_points(F):
    """Punkte von PG(1, q) in fester Reihenfolge: (1,0), (0,1), (1,1), (1,t) ..."""
    pts = [(1, 0), (0, 1)] + [(1, t) for t in range(1, F.q)]
    return pts


def distinct_U(V, lambdas):
    """Liste der verschiedenen U = <l_i, l_j>; None, falls ein Paar abhaengig ist."""
    seen = {}
    for i, j in combinations(range(len(lambdas)), 2):
        if V.rank([lambdas[i], lambdas[j]]) < 2:
            return None
        U = V.span2(lambdas[i], lambdas[j])
        seen.setdefault(U, (i, j))
    return list(seen.items())


def coset_labels(V, U):
    """lab[w] = Nummer der Nebenklasse w + U (0..q^2-1)."""
    n = V.n
    lab = [-1] * n
    Uc = [V.decode(u) for u in U]
    nxt = 0
    for w in range(n):
        if lab[w] < 0:
            x = V.decode(w)
            for u in Uc:
                lab[V.encode(V.vadd(x, u))] = nxt
            nxt += 1
    return lab, nxt


def criterion(V, lambdas, W):
    """Programm A: W + U = F_q^4 fuer alle verschiedenen U. Rueckgabe (ok, #fehlende Nebenklassen)."""
    Us = distinct_U(V, lambdas)
    if Us is None:
        return None, None
    miss = 0
    for U, _ in Us:
        lab, ncos = coset_labels(V, U)
        hit = {lab[w] for w in W}
        miss += ncos - len(hit)
    return miss == 0, miss


def k4_ok(q, delta):
    J = math.comb(q + 2, 2)
    return q * q * (q - 1) <= (q + 1) * delta + J * delta * (delta + 1)


def k4_min(q):
    d = 0
    while not k4_ok(q, d):
        d += 1
    return d


# ---------------------------------------------------------------- Kandidaten
def cand_FA(F):
    q = F.q
    pts = [(1, t, 0, 0) for t in range(q)]  # alle Punkte von <e1,e2> ausser (0,1,0,0)
    return pts + [(0, 0, 1, 0), (0, 0, 0, 1)]


def cand_FB1(F):
    """q-1 Punkte auf <e1,e2> ((1,t,0,0), t != 1) plus e3, e4, (1,1,1,1)."""
    q = F.q
    pts = [(1, t, 0, 0) for t in range(q) if t != 1]
    return pts + [(0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 1, 1)]


def cand_FB2(F, a, b):
    """a Punkte auf <e1,e2>, b Punkte auf <e3,e4> (erste a bzw. b Punkte von PG(1,q))."""
    L = proj_line_points(F)
    return [(x, y, 0, 0) for x, y in L[:a]] + [(0, 0, x, y) for x, y in L[:b]]


def cand_FC(F):
    """Normkurve (1,t,t^2,t^3), dazu (0,0,0,1) und (0,1,0,0)."""
    M = F.mul
    pts = [(1, t, M[t][t], M[M[t][t]][t]) for t in range(F.q)]
    return pts + [(0, 0, 0, 1), (0, 1, 0, 0)]


def cand_random(F, V, seed):
    rng = random.Random(seed)
    q = F.q
    tries = 0
    while True:
        tries += 1
        pts = set()
        while len(pts) < q + 2:
            x = tuple(rng.randrange(q) for _ in range(4))
            nx = normalize(F, x)
            if nx is not None:
                pts.add(nx)
        pts = sorted(pts)
        rng.shuffle(pts)
        if V.rank(pts) == 4:
            return pts, tries


def candidate_list():
    """Alle Kandidaten des Auftrags: Liste von dicts (id, q, familie, lambdas)."""
    out = []
    for q in (3, 4, 5, 7, 8, 9):
        F = GF(q)
        V = Vec4(F)
        fam = []
        if q == 5:
            fam.append(("F0", F0_LAMBDA, "Lambda des CA(4250;5,7,5), SPEKTRAL P4"))
        fam.append(("FA", cand_FA(F), "q Punkte (1,t,0,0) auf <e1,e2>, dazu e3, e4"))
        if q <= 7:
            fam.append(("FB1", cand_FB1(F), "q-1 Punkte (1,t,0,0), t != 1, dazu e3, e4, (1,1,1,1)"))
            for a in range(3, (q + 2) // 2 + 1):
                b = q + 2 - a
                if b <= q + 1:
                    fam.append((f"FB2_{a}_{b}", cand_FB2(F, a, b),
                                f"{a} Punkte auf <e1,e2>, {b} auf <e3,e4>"))
        if q >= 4:
            fam.append(("FC", cand_FC(F), "(1,t,t^2,t^3), (0,0,0,1), (0,1,0,0)"))
        if q <= 7 and q != 6:
            nD = 20 if q <= 5 else 5
            for i in range(nD):
                seed = 1000 * q + i
                pts, tries = cand_random(F, V, seed)
                fam.append((f"FD{i:02d}", pts, f"Zufall, Seed {seed}, Versuche {tries}"))
        for name, lam, desc in fam:
            assert len(lam) == q + 2
            assert V.rank(lam) == 4, (q, name)
            Us = distinct_U(V, lam)
            assert Us is not None, (q, name)
            out.append({"id": f"q{q}_{name}", "q": q, "familie": name, "beschreibung": desc,
                        "lambdas": [list(x) for x in lam], "L": len(Us)})
    return out


# ---------------------------------------------------------------- ILP
def build_ilp(V, lambdas):
    Us = distinct_U(V, lambdas)
    rows, cols = [], []
    r = 0
    for U, _ in Us:
        lab, ncos = coset_labels(V, U)
        for w in range(V.n):
            rows.append(r + lab[w])
            cols.append(w)
        r += ncos
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(r, V.n))
    return A, len(Us)


def solve_ilp(q, lambdas, tlim, x0_fixed=True):
    F = GF(q)
    V = Vec4(F)
    A, L = build_ilp(V, lambdas)
    n = V.n
    lb = np.zeros(n)
    if x0_fixed:
        lb[0] = 1.0
    ub = np.ones(n)
    t0 = time.time()
    c0 = time.process_time()
    res = milp(c=np.ones(n), integrality=np.ones(n),
               bounds=Bounds(lb, ub),
               constraints=LinearConstraint(A, lb=np.ones(A.shape[0]), ub=np.inf),
               options={"time_limit": float(tlim), "disp": False, "mip_rel_gap": 0.0})
    wall = time.time() - t0
    cpu = time.process_time() - c0
    W = None
    best = None
    if res.x is not None:
        W = sorted(int(i) for i in np.flatnonzero(res.x > 0.5))
        best = len(W)
    dual = getattr(res, "mip_dual_bound", None)
    lower = int(math.ceil(dual - 1e-6)) if dual is not None and np.isfinite(dual) else None
    status = "optimal" if res.status == 0 else ("gap" if W is not None else "keine_loesung")
    if status == "optimal" and best is not None:
        lower = best
    return {"L": L, "zeilen": int(A.shape[0]), "variablen": n, "best": best,
            "untere_schranke": lower, "status": status, "highs_status": int(res.status),
            "highs_message": str(res.message), "wall_s": round(wall, 2),
            "cpu_s": round(cpu, 2), "W": W}


def run_one(cand, outdir):
    q = cand["q"]
    F = GF(q)
    V = Vec4(F)
    lam = [tuple(x) for x in cand["lambdas"]]
    r = solve_ilp(q, lam, TLIM[q])
    rec = dict(cand)
    rec.update(r)
    rec["zeitgrenze_s"] = TLIM[q]
    if r["W"] is not None:
        ok, miss = criterion(V, lam, r["W"])
        rec["kriterium_A"] = bool(ok)
        delta = r["best"] - q * q
        rec["delta4"] = delta
        rec["N"] = q ** (q - 2) * r["best"]
        rec["k4_ok"] = k4_ok(q, delta)
        rec["W_koord"] = ["".join(str(c) for c in V.decode(w)) for w in r["W"]]
    rec["k4_min_delta"] = k4_min(q)
    with open(os.path.join(outdir, cand["id"] + ".json"), "w") as fh:
        json.dump(rec, fh, indent=1)
    return rec


# ---------------------------------------------------------------- Ausrollen
def rollout(q, lambdas, W):
    """S = {x in F_q^{q+2} : Lambda x in W}, lexikographisch sortiert."""
    F = GF(q)
    V = Vec4(F)
    Wset = set(W)
    k = q + 2
    lam = [tuple(x) for x in lambdas]
    S = []
    # Lambda x = sum_i x_i lambda_i, inkrementell ueber product
    for x in product(range(q), repeat=k):
        acc = (0, 0, 0, 0)
        for xi, li in zip(x, lam):
            if xi:
                acc = V.vadd(acc, V.smul(xi, li))
        if V.encode(acc) in Wset:
            S.append(x)
    return S


def direct_ca_check(rows, t, q, k):
    """Direkte Abdeckungspruefung: Zahl fehlender t-Tupel ueber alle t-Spaltenmengen."""
    miss = 0
    for cols in combinations(range(k), t):
        seen = {tuple(r[c] for c in cols) for r in rows}
        miss += q ** t - len(seen)
    return miss


# ---------------------------------------------------------------- Gate 0
def gate0(arr4250, outdir):
    import korang4_pruef as B
    os.makedirs(outdir, exist_ok=True)
    log = []
    fails = 0

    def rep(name, ok, info=""):
        nonlocal fails
        if not ok:
            fails += 1
        line = f"{'OK  ' if ok else 'FAIL'} {name}: {info}"
        log.append(line)
        print(line, flush=True)

    # Koerper
    for q in (3, 4, 5, 7, 8, 9):
        F = GF(q)
        rep(f"Koerper F_{q} ({F.poly_name()})", F.check() == 0,
            "assoziativ, distributiv, kommutativ, Inverse")
        rep(f"Koerper F_{q}: Programm B gleich", B.field_tables_equal(q, F.add, F.mul), "")
    rep("Negativkontrolle F_2[x]/(x^2+1)", GF(4, irred=(2, 2, (1, 0, 1))).check() > 0, "faellt durch")
    rep("Negativkontrolle F_3[x]/(x^2+2)", GF(9, irred=(3, 2, (2, 0, 1))).check() > 0, "faellt durch")

    # (a) Kriterium gegen direkte Pruefung, q = 3, 20 Paare
    q = 3
    F = GF(q)
    V = Vec4(F)
    rng = random.Random(30303)
    n_cov = n_not = 0
    rows_csv = []
    for i in range(20):
        lam, _ = cand_random(F, V, 900 + i)
        if i % 4 == 0:
            W = solve_ilp(q, lam, 60)["W"]
            art = "ILP-Optimum"
        elif i % 4 == 1:
            W = solve_ilp(q, lam, 60)["W"]
            W = sorted(W)[:-1]
            art = "ILP-Optimum ohne letzten Punkt"
        else:
            m = rng.randint(10, 40)
            W = sorted(rng.sample(range(V.n), m))
            art = f"Zufall |W| = {m}"
        okA, _ = criterion(V, lam, W)
        okB = B.criterion_dual(q, lam, [V.decode(w) for w in W])
        S = rollout(q, lam, W)
        miss = direct_ca_check(S, q, q, q + 2)
        okD = (miss == 0)
        same = (okA == okD == okB) and len(S) == q ** (q - 2) * len(W)
        n_cov += okD
        n_not += (not okD)
        rows_csv.append(f"{i},{art},{len(W)},{len(S)},{okA},{okB},{miss}")
        rep(f"G0a Paar {i:2d} ({art})", same,
            f"|W| = {len(W)}, |S| = {len(S)}, A = {okA}, B = {okB}, direkt fehlend = {miss}")
    rep("G0a beide Faelle vorhanden", n_cov > 0 and n_not > 0, f"abdeckend {n_cov}, nicht {n_not}")
    with open(os.path.join(outdir, "korang4_gate0a.csv"), "w") as fh:
        fh.write("paar,art,W,S,kriterium_A,kriterium_B,direkt_fehlend\n")
        fh.write("\n".join(rows_csv) + "\n")

    # (b) F0
    q = 5
    F = GF(q)
    V = Vec4(F)
    W0 = [V.encode(tuple(int(c) for c in s)) for s in F0_W]
    okA, miss = criterion(V, F0_LAMBDA, W0)
    rep("G0b F0: 34 Punkte erfuellen Kriterium (A)", okA and len(W0) == 34, f"fehlend {miss}")
    okB = B.criterion_dual(q, F0_LAMBDA, [V.decode(w) for w in W0])
    rep("G0b F0: Kriterium (B)", okB, "")
    S = rollout(q, F0_LAMBDA, W0)
    arr = set()
    with open(arr4250) as fh:
        for line in fh:
            arr.add(tuple(int(x) for x in line.split()))
    rep("G0b F0: Lambda^{-1}(W) = CA_4250_5_7_5.txt als Zeilenmenge",
        set(S) == arr and len(S) == 4250 and len(arr) == 4250,
        f"|S| = {len(S)}, |Array| = {len(arr)}, gemeinsam {len(set(S) & arr)}")
    r = solve_ilp(q, F0_LAMBDA, TLIM[q])
    okI = r["best"] is not None and r["best"] <= 34
    if r["W"] is not None:
        okA2, _ = criterion(V, F0_LAMBDA, r["W"])
        okI = okI and okA2
    rep("G0b F0: ILP-Wert <= 34", okI,
        f"bester {r['best']}, untere Schranke {r['untere_schranke']}, Status {r['status']}, "
        f"{r['wall_s']} s")
    rec = {"id": "q5_F0", "q": 5, "familie": "F0",
           "beschreibung": "Lambda des CA(4250;5,7,5), SPEKTRAL P4",
           "lambdas": [list(x) for x in F0_LAMBDA]}
    rec.update(r)
    rec["zeitgrenze_s"] = TLIM[q]
    if r["W"] is not None:
        rec["kriterium_A"] = bool(criterion(V, F0_LAMBDA, r["W"])[0])
        rec["delta4"] = r["best"] - 25
        rec["N"] = 125 * r["best"]
        rec["k4_ok"] = k4_ok(5, rec["delta4"])
        rec["W_koord"] = ["".join(str(c) for c in V.decode(w)) for w in r["W"]]
    rec["k4_min_delta"] = k4_min(5)
    os.makedirs(os.path.join(outdir, "ilp"), exist_ok=True)
    with open(os.path.join(outdir, "ilp", "q5_F0.json"), "w") as fh:
        json.dump(rec, fh, indent=1)

    # (c) K4: Formel gegen bekannte Werte
    rep("G0c K4: delta4 = 9 bei q = 5 erfuellt die Ungleichung", k4_ok(5, 9), "")
    rep("G0c K4: kleinstes zulaessiges delta4 bei q = 5 ist 2", k4_min(5) == 2, f"{k4_min(5)}")
    rep("G0c K4 Negativkontrolle: delta4 = 1 bei q = 5 verletzt", not k4_ok(5, 1), "")

    log.append(f"GATE0 {'PASSED' if fails == 0 else 'FAILED'} ({len(log)} Pruefungen, {fails} Fehler)")
    print(log[-1])
    with open(os.path.join(outdir, "korang4_gate0.txt"), "w") as fh:
        fh.write(f"scipy {scipy.__version__}, numpy {np.__version__}\n")
        fh.write("\n".join(log) + "\n")
    return fails == 0


def main():
    cmd = sys.argv[1]
    if cmd == "gate0":
        ok = gate0(sys.argv[2], sys.argv[3])
        sys.exit(0 if ok else 1)
    elif cmd == "liste":
        out = sys.argv[2]
        os.makedirs(out, exist_ok=True)
        lst = candidate_list()
        with open(os.path.join(out, "korang4_kandidaten.json"), "w") as fh:
            json.dump(lst, fh, indent=1)
        for c in lst:
            print(c["id"], c["L"], c["beschreibung"])
    elif cmd == "ilp":
        out = sys.argv[2]
        os.makedirs(out, exist_ok=True)
        lst = {c["id"]: c for c in json.load(open(os.path.join(out, "..", "korang4_kandidaten.json")))}
        for cid in sys.argv[3:]:
            rec = run_one(lst[cid], out)
            print(cid, rec["L"], rec["best"], rec["untere_schranke"], rec["status"],
                  rec["wall_s"], rec.get("k4_ok"), flush=True)
    elif cmd == "rollout":
        q = int(sys.argv[2])
        rec = json.load(open(sys.argv[3]))
        S = rollout(q, rec["lambdas"], rec["W"])
        with open(sys.argv[4], "w") as fh:
            for r in S:
                fh.write(" ".join(map(str, r)) + "\n")
        print(len(S))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
