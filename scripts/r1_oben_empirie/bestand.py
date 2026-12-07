#!/usr/bin/env python3
"""R1-OBEN-EMPIRIE stage 1: best known Delta(3, q+2, q) = CAN - q^3 for odd q <= 31.

Reads ca-tools table/ (ca_frame.csv, derived.csv), data/r1_untergrenzen.csv,
data/INDEX.csv (own M(R) lists) and the fusion values verified in this run.
Writes data/r1_oben_empirie.csv and prints quotients and log-log fits.
Only the standard library; exact integers for Delta, floats only for fits.
"""
import argparse
import csv
import math
import os

# Fusion arrays built by scripts/r1_oben_empirie/fusion.py and dual-verified in this run
# (q -> (Q, N, sha256 of canonical text)).
OWN_FUSION = {
    27: (29, 24387, "587bb18ab03815002119e9a9ceead9de25369092046b02bfec8d779bf7b54e74"),
    29: (31, 29789, "63a3a320b3297512bfb598fcae0b0286971835fa3662b19772336d41fbe0ade8"),
    31: (32, 32767, "7f0869e97d00d564ce5d7afc6b3db504c5abc892da03ffb8a03c53d4316db7a3"),
}
# CAN lower bounds for q = 3, 5 (ca-tools lower_bounds.csv): R5 (33) and R15 (135).
LOWER_SMALL = {3: 6, 5: 10}


def family(construction, q):
    c = construction.lower()
    if "coset-lift" in c and "baer" in c:
        return "LIN-2D"
    if "coset-lift" in c:
        return "Coset-Lift M(R)"
    if "fuse" in c or "erasure" in c:
        return "Fusion"
    if "chateauneuf" in c:
        return "NRB (Chateauneuf-Kreher)"
    if "tabu" in c or "column extension" in c:
        return "Suche"
    return "andere"


def table_best(tabdir, q):
    best = None
    for name, ncol in (("ca_frame.csv", "construction"), ("derived.csv", "law")):
        with open(os.path.join(tabdir, name)) as fh:
            for x in csv.DictReader(fh):
                if x["t"] == "3" and int(x["v"]) == q and int(x["k"]) >= q + 2:
                    cand = (int(x["N"]), int(x["k"]), x.get(ncol, ""), name, x.get("id", ""))
                    if best is None or cand[:2] < best[:2]:
                        best = cand
    return best


def own_mr(repo, q):
    best = None
    with open(os.path.join(repo, "data/INDEX.csv"), encoding="utf-8-sig") as fh:
        for r in csv.reader(fh):
            if r[0] == "q" or not r[3].isdigit():
                continue
            if (int(r[0]) == q and int(r[1]) == q and r[2].startswith("M(R)")
                    and "lineare Liste" not in r[2]):  # LIN-2D listed separately
                m = int(r[3])
                if best is None or m < best[0]:
                    best = (m, r[4])
    return best


def fit(points):
    """Least squares log D = a + e log q; returns (e, se_e, C=exp(a))."""
    xs = [math.log(q) for q, _ in points]
    ys = [math.log(d) for _, d in points]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    e = sxy / sxx
    a = my - e * mx
    res = sum((y - a - e * x) ** 2 for x, y in zip(xs, ys))
    se = math.sqrt(res / (n - 2) / sxx) if n > 2 else float("nan")
    return e, se, math.exp(a)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--table", required=True, help="ca-tools table/ directory")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    lower = {}
    with open(os.path.join(a.repo, "data/r1_untergrenzen.csv")) as fh:
        for r in csv.DictReader(fh):
            lower[int(r["q"])] = int(r["max"])
    lower.update(LOWER_SMALL)

    rows = []
    for q in range(3, 32, 2):
        q3 = q ** 3
        tb = table_best(a.table, q)
        mr = own_mr(a.repo, q)
        d_mr = mr[0] * q - q3 if mr else None
        if tb:
            N, k, cons, src, rid = tb
            fam = family(cons, q)
            beleg = "A (Tabelle)"
            quelle = f"ca-tools {src} {rid}"
        else:
            Q, N, sha = OWN_FUSION[q]
            k, fam = q + 2, "Fusion"
            cons = f"symbol fusion of OA({Q}^3; 3, {Q + 1 if Q % 2 else Q + 2}, {Q}), this run"
            beleg = "A (beide Verifier, dieser Lauf)"
            quelle = f"scripts/r1_oben_empirie/fusion.py {q} {Q}, sha256 {sha[:16]}"
        d = N - q3
        rows.append(dict(q=q, N=N, k_quelle=k, Delta=d, familie=fam, belegart=beleg, quelle=quelle,
                         d_unten=lower.get(q, ""),
                         Delta_q2=f"{d / q ** 2:.3f}", Delta_q15=f"{d / q ** 1.5:.3f}",
                         d_unten_q15=f"{lower[q] / q ** 1.5:.3f}" if q in lower else "",
                         Delta_MR_eigen=d_mr if d_mr is not None else "",
                         Delta_MR_q3=f"{d_mr / q3:.3f}" if d_mr is not None else "",
                         bauart=cons[:110]))

    cols = list(rows[0].keys())
    print(" | ".join(cols[:11]))
    for r in rows:
        print(" | ".join(str(r[c]) for c in cols[:11]), "| MR:", r["Delta_MR_eigen"], r["Delta_MR_q3"])

    def pts(sel):
        return [(r["q"], r["Delta"]) for r in rows if sel(r)]

    fits = [
        ("alle q = 7..31", pts(lambda r: r["q"] >= 7)),
        ("alle q = 3..31", pts(lambda r: True)),
        ("ohne Fusion, q = 7..31", pts(lambda r: r["q"] >= 7 and r["familie"] != "Fusion")),
        ("nur Fusion, q = 15..31", pts(lambda r: r["familie"] == "Fusion")),
        ("Fusion-Teilfolge q = 2^h - 1 (7, 15, 31)", pts(lambda r: r["q"] in (7, 15, 31))),
        ("nur Tabelle, q = 7..25", pts(lambda r: 7 <= r["q"] <= 25)),
        ("Untergrenze d(q), q = 7..31", [(r["q"], r["d_unten"]) for r in rows if r["q"] >= 7]),
        ("eigene M(R) ohne LIN-2D, q = 11..31", [(r["q"], r["Delta_MR_eigen"]) for r in rows
                                     if r["Delta_MR_eigen"] != "" and r["q"] >= 11]),
    ]
    print()
    print("fit: Delta ~ C q^e (least squares in log-log)")
    out = []
    for name, p in fits:
        e, se, C = fit(p)
        line = f"{name}: n={len(p)} e={e:.3f} +- {se:.3f} C={C:.4g} q={[q for q, _ in p]}"
        print(line)
        out.append(line)

    print()
    print("fusion check: Delta / (Q^3 - q^3), Q = source alphabet")
    for q, Q in ((7, 8), (15, 16), (17, 19), (21, 23), (23, 25), (27, 29), (29, 31), (31, 32)):
        d = next(r["Delta"] for r in rows if r["q"] == q)
        print(f"  q={q} Q={Q} Q^3-q^3={Q ** 3 - q ** 3} best={d} ratio={d / (Q ** 3 - q ** 3):.3f}")
    print("local exponents along q = 2^h - 1:")
    dd = {r["q"]: r["Delta"] for r in rows}
    for q1, q2 in ((7, 15), (15, 31)):
        print(f"  {q1}->{q2}: {math.log(dd[q2] / dd[q1]) / math.log(q2 / q1):.3f}")

    if a.write:
        path = os.path.join(a.repo, "data/r1_oben_empirie.csv")
        with open(path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print("wrote", path)


if __name__ == "__main__":
    main()
