#!/usr/bin/env python3
"""CP-SAT zu docs/fernziel/LEMMA_Z_KD_OPUS.md, Abschnitt 5: Codes K in einem festen S.

Bei festem S ist Summe_c u(c) k(c) linear in K:
    Summe_c u k = q Summe_c k(c) - Summe_{w in K} W(w),   W(w) = Summe_{c ∋ w} k(c),
denn u(c) = q - |K n c|. Die zulaessigen K sind die unabhaengigen Mengen des Konfliktgraphen G(S)
(hoechstens ein Wort von K je 2-Flaeche, Satz M). Fuer |K| = K0 fest ist daher
    max Summe u k  <=>  unabhaengige Menge der Groesse K0 mit kleinstem Gewicht W,
    min Summe u k  <=>  ... mit groesstem Gewicht W.
Das Modell hat nur |S| Variablen; Status OPTIMAL heisst bewiesenes Optimum, FEASIBLE nur bester Fund.
Ausgabe: alpha(G(S)) und fuer einige K0 Mittel u, gewichtetes Mittel, Verhaeltnis.
Die Maximierer werden nach witness/ geschrieben; check.py prueft sie ohne Loeser.

Aufruf: python3 solve_fix.py [Sekunden je Loesung]   (nicht Teil von run_all.sh)
"""
import sys
from itertools import combinations
from math import comb

from ortools.sat.python import cp_model

sys.dont_write_bytecode = True
from check import FZ, HERE, MOD, ROOT, SEED, WIT, drop, load, thinned_parity  # noqa: E402


def model(q, S):
    n = q + 2
    idx = {r: i for i, r in enumerate(S)}
    cliques = []
    for dr in combinations(range(n), 2):
        fl = {}
        for r in S:
            fl.setdefault(drop(r, dr), []).append(idx[r])
        cliques += [F for F in fl.values() if len(F) > 1]
    W = [0] * len(S)
    for tr in combinations(range(n), 3):
        cnt = {}
        for r in S:
            key = drop(r, tr)
            cnt[key] = cnt.get(key, 0) + 1
        for r in S:
            W[idx[r]] += cnt[drop(r, tr)] - q
    return cliques, W


def solve(S, cliques, W, K0, sense, secs):
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in S]
    for F in cliques:
        m.AddAtMostOne([x[i] for i in F])
    if K0 is None:
        m.Maximize(sum(x))
    else:
        m.Add(sum(x) == K0)
        obj = sum(W[i] * x[i] for i in range(len(S)))
        m.Minimize(obj) if sense == "max" else m.Maximize(obj)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = secs
    sol.parameters.num_workers = 4
    sol.parameters.random_seed = SEED
    st = sol.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sol.StatusName(st), [], None, None, sol.WallTime()
    K = [S[i] for i in range(len(S)) if sol.Value(x[i])]
    return sol.StatusName(st), K, sol.ObjectiveValue(), sol.BestObjectiveBound(), sol.WallTime()


def main():
    secs = float(sys.argv[1]) if len(sys.argv) > 1 else 300
    sets = [
        ("q3_CA33", 3, load(MOD / "CA_33_3_5_3_s1.txt")),
        ("q3_Faser33", 3, load(WIT / "q3_Q4_K.txt") + load(WIT / "q3_Q4_R_einfach.txt")),
        ("q4_Faser362", 4, load(WIT / "q4_Q5_K.txt") + load(WIT / "q4_Q5_R_einfach.txt")),
        ("q4_Faser404", 4, load(WIT / "q4_Q7_K.txt") + load(WIT / "q4_Q7_R_einfach.txt")),
        ("q5_CA4250", 5, load(ROOT / "results/phase7/CA_4250_5_7_5.txt")),
    ]
    out = HERE / "witness"
    out.mkdir(exist_ok=True)
    for name, q, S in sets:
        S = sorted(S)
        n, B = q + 2, q**q
        d = len(S) - B
        cliques, W = model(q, S)
        sk = comb(n, 3) * d
        st, K, val, bd, t = solve(S, cliques, W, None, None, secs)
        alpha = len(K)
        print(f"{name}: |S|={len(S)} d={d} alpha(G(S)): {st} {alpha} (Schranke {bd:.0f}) Zeit={t:.1f}s", flush=True)
        for K0 in sorted({alpha, alpha - -(-alpha // 10), -(-alpha // 2)}, reverse=True):
            U = B - K0
            mean = q * U / B
            for sense in ("max", "min"):
                st, K, val, bd, t = solve(S, cliques, W, K0, sense, secs)
                if st not in ("OPTIMAL", "FEASIBLE"):
                    print(f"    K0={K0} {sense}: {st} Zeit={t:.1f}s", flush=True)
                    continue
                suk = q * sk - sum(W[S.index(r)] for r in K)
                print(f"    K0={K0} {sense}: {st} Summe uk={suk} Summe k={sk} Mittel u={mean:.3f} "
                      f"gewichtet={suk / sk:.3f} Verhaeltnis={suk / sk / mean:.3f} Zeit={t:.1f}s", flush=True)
                if sense == "max":
                    tag = f"{name}_fix_K{K0}_max"
                    (out / f"{tag}_S.txt").write_text("".join(" ".join(map(str, r)) + "\n" for r in S))
                    (out / f"{tag}_K.txt").write_text("".join(" ".join(map(str, r)) + "\n" for r in sorted(K)))


if __name__ == "__main__":
    main()
