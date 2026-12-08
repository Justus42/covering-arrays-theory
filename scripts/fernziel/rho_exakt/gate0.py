#!/usr/bin/env python3
"""Gate 0 of task A3 (AUFTRAG_R3_TQ_RHO_EXAKT.md), for every tool used in the main run.

(a)  model fidelity, x fixed, CP-SAT and HiGHS, form A (model of the task) and form V
     (identity (I)): X, T, Z (form A) and r, V_1, T, objective (form V) against the
     independent counter count_ref.py, for N random hole-free S (q = 4 and q = 5) and for
     S_0, S_1, S_2, Muster (6), S_3(q) (q = 3..6).
(a') identity (I) 2qk rho = 3(q+1)k - 3q(q-1) + q r + V_1 + 3(q-2)/n V_3 on all these sets.
(a'') C enumerators: enum_q4 'eval' mode against count_ref on the same random q = 4 sets.
(neg) negative controls: corrupted count (X+1), model without T term, enum_skel built with
     -DBREAK_T (T dropped) must report sets with rho < 1 at q = 4.
(b)  positive control q = 3: Dinkelbach (CP-SAT and HiGHS, form A, and form V with k-bound)
     and enum_skel against the complete enumeration of all 2^27 subsets (enum_q3).
(b') q = 4: enum_q4 (reduced) against its brute-force mode (k <= 3), and enum_skel at threshold
     3/2 against enum_q4 per k (k <= 5).
(c)  rho(S_2) = 1 and rho(S_3(q)) = 1 + (q-4)/(q(q+2)), counted, q = 3..8.
Usage: python3 gate0.py BUILD_DIR [N_RANDOM]   (default 1000), seed 20261208.
"""
import random
import re
import subprocess
import sys
import time
from fractions import Fraction as Fr
from itertools import product

from common import NAMED, S2, S3, rho_from_counts
from count_ref import counts
from dinkel import dinkelbach
from model import objective_coeffs, solve_cpsat, solve_highs

SEED = 20261208
BUILD = sys.argv[1]
NR = int(sys.argv[2]) if len(sys.argv) > 2 else 1000


def random_holefree(q, rng):
    C = list(product(range(q), repeat=3))
    mode = rng.random()
    if mode < 0.5:
        size = rng.randint(q + 1, 3 * q)
    elif mode < 0.85:
        size = rng.randint(3 * q, q ** 3 // 2)
    else:
        size = rng.randint(q ** 3 // 2, q ** 3)
    S = set(rng.sample(C, size))
    for c in range(3):
        for v in range(q):
            if not any(p[c] == v for p in S):
                p = [rng.randrange(q) for _ in range(3)]
                p[c] = v
                S.add(tuple(p))
    while len(S) < q + 1:
        S.add(rng.choice(C))
    return S


def model_A(q, S, solver, k0=False):
    f = solve_cpsat if solver == "cpsat" else solve_highs
    kw = {"workers": 1} if solver == "cpsat" else {}
    r = f(q, 1, 1, form="A", fixed=S, symbreak=False, min_size=(q if k0 else None), **kw)
    assert r["status"].upper().startswith("OPTIMAL"), r["status"]
    k = len(S) - q
    cx, cy, ct, const = objective_coeffs(q, 1, 1)
    assert r["obj"] == cx * len(S) + cy * r["X"] + ct * r["T"] + const
    return dict(X=r["X"], T=r["T"], Z=3 * q * k - r["X"], obj=r["obj"])


def model_V(q, S, solver, k0=False):
    f = solve_cpsat if solver == "cpsat" else solve_highs
    kw = {"workers": 1} if solver == "cpsat" else {}
    r = f(q, 1, 1, form="V", fixed=S, symbreak=False, min_size=(q if k0 else None), **kw)
    assert r["status"].upper().startswith("OPTIMAL"), r["status"]
    return dict(r=r["r"], V1=r["V1"], T=r["T"], obj=r["obj"])


def identity_ok(q, c):
    k, n = c["k"], q + 2
    if k == 0:
        return 3 * (q + 1) * k - 3 * q * (q - 1) + q * c["r"] + c["V"][1] + Fr(3 * (q - 2), n) * c["V"][3] == 0
    lhs = 2 * q * k * rho_from_counts(q, k, c["Z"], c["T"])
    return lhs == 3 * (q + 1) * k - 3 * q * (q - 1) + q * c["r"] + c["V"][1] + Fr(3 * (q - 2), n) * c["V"][3]


def check_set(q, S, k0=False):
    """Return list of failures for one set."""
    ref = counts(q, S)
    bad = []
    for solver in ("cpsat", "highs"):
        a = model_A(q, S, solver, k0)
        if (a["X"], a["T"], a["Z"]) != (ref["X"], ref["T"], ref["Z"]):
            bad.append(f"A/{solver}")
        v = model_V(q, S, solver, k0)
        if (v["r"], v["V1"], v["T"]) != (ref["r"], ref["V"][1], ref["T"]):
            bad.append(f"V/{solver}")
        if v["obj"] != 2 * a["obj"]:
            bad.append(f"V=2A/{solver}")
    if not identity_ok(q, ref):
        bad.append("identity")
    return ref, bad


def mask_q4(S):
    m = 0
    for (x, y, z) in S:
        m |= 1 << (16 * x + 4 * y + z)
    return m


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def main():
    rng = random.Random(SEED)
    out = []
    t0 = time.time()
    ok_all = True

    # ---------------- (a), (a'), (a'')
    q4sets = []
    for q in (4, 5):
        nbad = {}
        for _ in range(NR):
            S = random_holefree(q, rng)
            if q == 4:
                q4sets.append(S)
            ref, bad = check_set(q, S)
            assert ref["e"] == 0 and ref["k"] >= 1
            for b in bad:
                nbad[b] = nbad.get(b, 0) + 1
        out.append(f"(a) q={q}: {NR} random hole-free S, forms A and V, CP-SAT and HiGHS, identity (I): "
                   f"failures {nbad or 0}")
        ok_all &= not nbad
    for q in (3, 4, 5, 6):
        for name, fn in NAMED.items():
            S = fn(q)
            ref, bad = check_set(q, S, k0=(len(S) == q))
            out.append(f"(a) q={q} {name}: k={ref['k']} X={ref['X']} Z={ref['Z']} T={ref['T']} r={ref['r']} "
                       f"V={ref['V']} -> {'ok' if not bad else bad}")
            ok_all &= not bad
    txt = "\n".join(f"{mask_q4(S):016x}" for S in q4sets) + "\n"
    res = subprocess.run([f"{BUILD}/enum_q4", "0", "eval"], input=txt, capture_output=True, text=True,
                         check=True).stdout.split("\n")
    nb = 0
    for S, line in zip(q4sets, res):
        X, T = map(int, line.split())
        ref = counts(4, S)
        nb += (X, T) != (ref["X"], ref["T"])
    out.append(f"(a'') enum_q4 eval vs count_ref, {len(q4sets)} random q=4 sets: mismatches {nb}")
    ok_all &= nb == 0

    # ---------------- negative controls
    S = NAMED["Muster (6)"](4)
    ref = counts(4, S)
    mod = model_A(4, S, "cpsat")
    neg1 = (ref["X"] + 1, ref["T"]) != (mod["X"], mod["T"])
    import model as M
    orig = M.objective_coeffs
    M.objective_coeffs = lambda q, a, b: (orig(q, a, b)[0], orig(q, a, b)[1], 0, orig(q, a, b)[3])
    rr = M.solve_cpsat(4, 1, 1, form="A", fixed=S, symbreak=False, workers=1)
    M.objective_coeffs = orig
    cx, cy, ct, const = orig(4, 1, 1)
    neg2 = rr["obj"] != cx * len(S) + cy * ref["X"] + ct * ref["T"] + const
    br = run([f"{BUILD}/enum_skel_breakT", "4", "1", "1"])
    neg3 = re.search(r"found\(rho<1/1\) (\d+)", br) and int(re.search(r"found\(rho<1/1\) (\d+)", br).group(1)) > 0
    out.append(f"(neg) corrupted X detected {neg1}; model without T term detected {neg2}; "
               f"enum_skel -DBREAK_T reports false sets at q=4: {bool(neg3)}")
    ok_all &= bool(neg1 and neg2 and neg3)

    # ---------------- (b)
    e3 = run([f"{BUILD}/enum_q3"])
    mm = re.search(r"min rho = (\d+)/(\d+), minimisers (\d+)", e3)
    rho_enum = Fr(int(mm.group(1)), int(mm.group(2)))
    out.append(f"(b) enum_q3 (all 2^27 subsets): rho_3 = {rho_enum} ({mm.group(3)} minimisers)")
    ok_all &= rho_enum == Fr(14, 15)
    for form, kb in (("A", False), ("V", True)):
        for solver in ("cpsat", "highs"):
            res = dinkelbach(3, solver=solver, form=form, kbound=kb, log=lambda s: out.append("   " + s))
            good = res["certified"] and res["rho"] == rho_enum
            ok_all &= good
            out.append(f"(b) q=3 Dinkelbach form {form}{'+kbound' if kb else ''} {solver}: rho_3 = {res['rho']} "
                       f"certified={res['certified']} witness {res['witness']} -> {'equal' if good else 'DIFFERENT'}")
    sk = run([f"{BUILD}/enum_skel", "3", "1", "1"])
    m3 = re.search(r"min rho found = (\d+)/(\d+)", sk)
    good = m3 is not None and Fr(int(m3.group(1)), int(m3.group(2))) == rho_enum
    out.append(f"(b) enum_skel q=3 threshold 1: min {m3.group(1)}/{m3.group(2) if m3 else '-'} -> {'equal' if good else 'DIFFERENT'}")
    ok_all &= good

    # ---------------- (b')
    red = run([f"{BUILD}/enum_q4", "3"])
    full = run([f"{BUILD}/enum_q4", "3", "full"])
    pr = lambda t: {int(k): Fr(int(a), int(b)) for k, a, b in re.findall(r"k=(\d+) min rho = (\d+)/(\d+)", t)}
    good = pr(red) == pr(full)
    out.append(f"(b') enum_q4 reduced vs brute force (k<=3): {pr(red)} vs {pr(full)} -> {'equal' if good else 'DIFFERENT'}")
    ok_all &= good
    q4 = pr(run([f"{BUILD}/enum_q4", "5"]))
    sk4 = {int(k): Fr(int(a), int(b)) for k, a, b in
           re.findall(r"k=(\d+): \d+ sets with rho < 3/2, min (\d+)/(\d+)", run([f"{BUILD}/enum_skel", "4", "3", "2"]))}
    want = {k: v for k, v in q4.items() if v < Fr(3, 2)}
    sk4_low = {k: v for k, v in sk4.items() if k <= 5}
    good = sk4_low == want
    out.append(f"(b') enum_skel q=4 threshold 3/2 vs enum_q4, per k<=5: {sk4_low} vs {want} -> {'equal' if good else 'DIFFERENT'}")
    ok_all &= good

    # ---------------- (c)
    for q in range(3, 9):
        c2, c3 = counts(q, S2(q)), counts(q, S3(q))
        r2 = rho_from_counts(q, c2["k"], c2["Z"], c2["T"])
        r3 = rho_from_counts(q, c3["k"], c3["Z"], c3["T"])
        want3 = 1 + Fr(q - 4, q * (q + 2))
        good = r2 == 1 and r3 == want3
        ok_all &= good
        out.append(f"(c) q={q}: rho(S_2)={r2} (T={c2['T']}), rho(S_3(q))={r3} want {want3} -> {'ok' if good else 'FAIL'}")

    out.append(f"GATE0 {'PASSED' if ok_all else 'FAILED'}  seed={SEED} N_RANDOM={NR} time={time.time() - t0:.1f}s")
    print("\n".join(out))


if __name__ == "__main__":
    main()
