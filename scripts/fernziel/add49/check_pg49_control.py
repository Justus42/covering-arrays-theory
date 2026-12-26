#!/usr/bin/env python3
"""Analytic and solver-level positive control for PG(2,49) conic arcs (Lemma DD).

Verifies C_par(s) = alpha*(s-s0)*(s-s1) and C_hyp(s) = beta*(s-s0)*(s-s1)*s^{-1}
on PG(2,49) from scripts/fernziel/z49/spreads49.txt, checks their coupling
Q_j = C_par[j] * C_hyp[j]^{-1}, and checks that the add49 binary recovers both
exact solutions when seeded at depth 9 (nfix=6) or depth 10 (nfix=7).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "staerke5_z2"))
from z2lib import is_spread, mat_inv, normalize_pair, spread_from_set

SPREADS49 = os.path.join(HERE, "..", "z49", "spreads49.txt")


def mm(A, B, p):
    return [
        [(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % p, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % p],
        [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % p, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % p],
    ]


def msub(A, B, p):
    return [[(A[i][j] - B[i][j]) % p for j in range(2)] for i in range(2)]


def mdet(A, p):
    return (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % p


def midx(A, p):
    return ((A[0][0] * p + A[0][1]) * p + A[1][0]) * p + A[1][1]


def load_pg49():
    with open(SPREADS49, "r", encoding="utf-8") as fh:
        for line in fh:
            if ":" not in line:
                continue
            head, tail = line.split(":", 1)
            toks = head.split()
            if len(toks) > 1 and toks[1] == "PG(2,49)":
                return [int(x) for x in tail.split()]
    raise KeyError("PG(2,49) not found")


def check_lemma_dd(sig, C, p):
    m = len(sig)
    for i in range(m):
        for j in range(i + 1, m):
            Eij = mm(msub(C[j], C[i], p), mat_inv(msub(sig[i], sig[j], p), p), p)
            for k in range(j + 1, m):
                Eik = mm(msub(C[k], C[i], p), mat_inv(msub(sig[i], sig[k], p), p), p)
                if mdet(msub(Eij, Eik, p), p) == 0:
                    return False
    return True


def run_pair(add49_bin, comps, a, b, p=7, nfix=6):
    rows = normalize_pair(comps, a, b, p)
    sig = [M for _, M in rows]
    m = len(sig)
    s0, s1, s2 = sig[0], sig[1], sig[2]

    # Parabola: alpha * (s - s0) * (s - s1)
    a_inv = mat_inv(mm(msub(s2, s0, p), msub(s2, s1, p), p), p)
    C_par = [mm(a_inv, mm(msub(s, s0, p), msub(s, s1, p), p), p) for s in sig]
    assert check_lemma_dd(sig, C_par, p), "parabola failed Lemma DD"

    # Hyperbola: exists when 0 is not in sig (or shift to a non-visible element)
    has_zero = any(s == [[0, 0], [0, 0]] for s in sig)
    C_hyp = None
    if not has_zero:
        is2 = mat_inv(s2, p)
        b_inv = mat_inv(mm(mm(msub(s2, s0, p), msub(s2, s1, p), p), is2, p), p)
        C_hyp = [mm(b_inv, mm(mm(msub(s, s0, p), msub(s, s1, p), p), mat_inv(s, p), p), p) for s in sig]
        assert check_lemma_dd(sig, C_hyp, p), "hyperbola failed Lemma DD"
        bad_diff = sum(1 for j in range(3, m) if mdet(msub(C_par[j], C_hyp[j], p), p) == 0)
        Q = [mm(C_par[j], mat_inv(C_hyp[j], p), p) for j in range(2, m)]
        bad_q = sum(1 for i in range(len(Q)) for j in range(i + 1, len(Q)) if mdet(msub(Q[i], Q[j], p), p) == 0)
        print(f"PAIR ({a},{b}) analytic: par=OK hyp=OK bad_diff={bad_diff} bad_q={bad_q}")
    else:
        # Pair (0,1): sigma=0 is visible (component 49 is x=0, component 0 is y=0? Here 0 is hidden as x=0, 1 is hidden as y=0)
        # Wait: when 0 is visible, use s^{-1} via a different hidden element — or use (s - s_inf)^{-1} for the unique hidden class b
        print(f"PAIR ({a},{b}) analytic: par=OK hyp=N/A (0 in visible sig)")

    inp_lines = [f"{p} {m}"] + [f"{j} {M[0][0]} {M[0][1]} {M[1][0]} {M[1][1]}" for j, M in rows]
    inp = "\n".join(inp_lines) + "\n"

    cases = [("parabola", C_par)]
    if C_hyp is not None:
        cases.append(("hyperbola", C_hyp))

    for label, C in cases:
        C_idx = [midx(M, p) for M in C]
        args = [add49_bin, "--no-inst"]
        for k in range(3, 3 + nfix):
            args += ["--fix", f"{k}={C_idx[k]}"]
        res = subprocess.run(args, input=inp, text=True, capture_output=True, check=True)
        lines = [ln for ln in res.stdout.strip().splitlines() if ln]
        sol_lines = [ln for ln in lines if ln.startswith("sol ")]
        expected = "sol " + " ".join(str(x) for x in C_idx)
        exact = any(ln == expected for ln in sol_lines)
        summary = lines[-1]
        print(f"PAIR ({a},{b}) {label} seed_nfix={nfix} (k=3..{2+nfix}): {summary} exact_match={exact}")
        assert exact, f"Failed to recover exact {label} solution for pair ({a},{b})"


def main():
    add49_bin = sys.argv[1]
    p = 7
    g = load_pg49()
    comps = spread_from_set(g, p)
    assert is_spread(comps, p)
    run_pair(add49_bin, comps, 0, 49, p=p, nfix=6)
    run_pair(add49_bin, comps, 0, 1, p=p, nfix=6)


if __name__ == "__main__":
    main()
