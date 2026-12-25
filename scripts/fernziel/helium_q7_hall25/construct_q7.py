#!/usr/bin/env python3
"""
construct_q7.py -- Deterministic closed-form witnesses for q = 7 in [7]^7
around the linear Reed-Solomon code C_RS = OA(7^5; 5, 7, 7):
  - glue_4   (Verklebung r=4): |R|=7, |E|=35, c=28, D_RS=42, M=35, M/c=1.2500
  - chain_1  (Kette m=1):      |R|=2, |E|=12, c=10, D_RS=14, M=12, M/c=1.2000
  - bridge_2 (Bruecke k=2):    |R|=2, |E|=17, c=15, D_RS=19, M=17, M/c=1.1333
  - bridge_3 (Bruecke k=3):    |R|=3, |E|=28, c=25, D_RS=31, M=28, M/c=1.1200
  - stars_2..5 (disjoint Achsensterne): |R|=k, |E|=6k, c=5k, D_RS=7k, M=6k, M/c=1.2000
  - star_c5, star_c6 (context, c < q=7): |R|=1, |E|=6/7, c=5/6

Usage: python3 construct_q7.py <outdir>
"""
import itertools
import os
import sys

Q = 7
INV = [0] + [pow(x, -1, Q) for x in range(1, Q)]


def rs7():
    C = []
    for x0, x1, x2, x3, x4 in itertools.product(range(Q), repeat=5):
        s0 = (x0 + x1 + x2 + x3 + x4) % Q
        s1 = (x1 + 2 * x2 + 3 * x3 + 4 * x4) % Q
        x6 = (5 * s0 - s1) % Q
        x5 = (-s0 - x6) % Q
        C.append((x0, x1, x2, x3, x4, x5, x6))
    return C


def change(w, i, v):
    l = list(w)
    l[i] = v
    return tuple(l)


def write_delta(path, name, R, E):
    R = sorted(set(R))
    E = sorted(set(E))
    c = len(E) - len(R)
    D_RS = c + 2 * len(R)
    with open(path, "w") as f:
        f.write(f"# q=7 c={c} R={len(R)} E={len(E)} D_RS={D_RS} mode={name}\n")
        for w in R:
            f.write("R " + " ".join(map(str, w)) + "\n")
        for w in E:
            f.write("E " + " ".join(map(str, w)) + "\n")


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(outdir, exist_ok=True)
    C0 = rs7()
    C0_set = set(C0)

    # 1. Verklebung 4 (glue_4): c=28, |R|=7, |E|=35
    R_g4 = [w for w in C0 if w[:4] == (0, 0, 0, 0)]
    E_g4 = []
    for w in R_g4:
        for i in range(4):
            E_g4.append(change(w, i, 1))
        E_g4.append(change(w, 4, (w[4] + 1) % Q))
    write_delta(os.path.join(outdir, "q7_cf_glue4_c28_R007.txt"), "cf_glue4", R_g4, E_g4)

    # 2. Kette 1 (chain_1): c=10, |R|=2, |E|=12
    x0 = C0[0]
    x1 = next(y for y in C0 if y[0] != x0[0] and all((0 <= j <= 2) or y[j] == x0[j] for j in range(Q)))
    R_ch1 = [x0, x1]
    E_ch1 = []
    for x in R_ch1:
        for i in range(Q):
            if i == 1:
                continue
            v = next(v for v in range(Q) if v != x[i] and (i > 2 or (v != x0[i] and v != x1[i])))
            E_ch1.append(change(x, i, v))
    write_delta(os.path.join(outdir, "q7_cf_chain1_c10_R002.txt"), "cf_chain1", R_ch1, E_ch1)

    # 3. Bruecke 2, 3 (bridge_2, bridge_3)
    y = None
    bs = None
    for x in C0:
        if any(v == 0 for v in x) or (x[0] + x[1]) % Q == 0 or (x[Q - 3] + x[Q - 2]) % Q == 0:
            continue
        b_list = []
        ok = True
        for t in range(1, Q - 1):
            u = [x[i] if i < t else 0 for i in range(Q)]
            u[Q - 1] = (-sum(u)) % Q
            if sum(i * u[i] for i in range(Q)) % Q == 0:
                ok = False
                break
            b_list.append(tuple(u))
        if ok:
            y = x
            bs = b_list
            break
    for k in (2, 3):
        Rl = [tuple((r * v) % Q for v in y) for r in range(k)]
        El = [tuple((r * v) % Q for v in u) for r in range(1, k) for u in bs]
        for r, x in enumerate(Rl):
            for i in range(Q):
                if i == 1:
                    continue
                for v in range(Q):
                    if v == x[i]:
                        continue
                    if r == 0:
                        ok = (i != 0 or not any(u[0] == v for u in Rl)) and (i != Q - 1 or not any((-u[0]) % Q == v for u in Rl))
                    else:
                        ok = (i != Q - 2 or v != 0) and (i != Q - 1 or v != (r * bs[-1][Q - 1]) % Q)
                    if ok:
                        El.append(change(x, i, v))
                        break
        c = len(El) - len(Rl)
        write_delta(os.path.join(outdir, f"q7_cf_bridge{k}_c{c:02d}_R{len(Rl):03d}.txt"), f"cf_bridge{k}", Rl, El)

    # 4. Disjoint Achsensterne (stars_1 context c=5, stars_2..5 c=10,15,20,25)
    stars = []
    for w in C0:
        if all(sum(a != b for a, b in zip(w, u)) >= 5 for u in stars):
            stars.append(w)
        if len(stars) == 5:
            break
    for k in range(1, 6):
        Rl = stars[:k]
        El = [change(x, i, (x[i] + 1) % Q) for x in Rl for i in range(Q - 1)]
        c = len(El) - len(Rl)
        tag = f"cf_star_ctx" if k == 1 else f"cf_stars{k}"
        write_delta(os.path.join(outdir, f"q7_{tag}_c{c:02d}_R{len(Rl):03d}.txt"), tag, Rl, El)

    # 5. Context star_c6 (7 arms, c=6)
    Rl = [C0[0]]
    El = [change(C0[0], i, (C0[0][i] + 1) % Q) for i in range(Q)]
    write_delta(os.path.join(outdir, "q7_cf_star_ctx_c06_R001.txt"), "cf_star_ctx6", Rl, El)

    print("Wrote closed-form q=7 witnesses to", outdir)


if __name__ == "__main__":
    main()
