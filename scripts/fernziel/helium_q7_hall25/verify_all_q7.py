#!/usr/bin/env python3
"""
verify_all_q7.py -- Independent Python verifier for q = 7 delta witnesses.
For every q7_*.txt file in <witness_dir>:
  1. Checks R subseteq C_RS, E disjoint from C_RS, alphabet {0..6}, no duplicates.
  2. Checks d_min(T) >= 2 (geradeneinfach) on the FULL layer T = (C_RS \\ R) u E.
  3. Checks holes == 0 across ALL C(7,2)=21 projections on ALL 16807 faces.
  4. Computes exact M(T) = nu(G_2(T)) with an independent Python Edmonds' Blossom.
  5. Cross-checks against C binary check_q7 (which also reports D_RS and D_swap_ub).
  6. Note: exact L1-distance over ALL ~10^22 labeled OA(7^5;5,7,7) is NOT computed!

Usage: python3 verify_all_q7.py <witness_dir> <check_q7_bin>
"""
import glob
import itertools
import os
import subprocess
import sys

Q = 7
QQ = Q ** (Q - 2)  # 16807
INV = [0] + [pow(x, -1, Q) for x in range(1, Q)]
PAIRS = list(itertools.combinations(range(Q), 2))


def gen_rs7():
    C = set()
    for x0, x1, x2, x3, x4 in itertools.product(range(Q), repeat=5):
        s0 = (x0 + x1 + x2 + x3 + x4) % Q
        s1 = (x1 + 2 * x2 + 3 * x3 + 4 * x4) % Q
        x6 = (5 * s0 - s1) % Q
        x5 = (-s0 - x6) % Q
        C.add((x0, x1, x2, x3, x4, x5, x6))
    return C


def exact_matching_python(adj):
    n = len(adj)
    match = [-1] * n

    def lca(a, b, p, base):
        used = [False] * n
        while True:
            a = base[a]
            used[a] = True
            if match[a] == -1:
                break
            a = p[match[a]]
        while True:
            b = base[b]
            if used[b]:
                return b
            b = p[match[b]]

    def mark_path(v, b, child, p, base, blossom):
        while base[v] != b:
            blossom[base[v]] = blossom[base[match[v]]] = True
            p[v] = child
            child = match[v]
            v = p[match[v]]

    def find_path(root):
        used = [False] * n
        p = [-1] * n
        base = list(range(n))
        used[root] = True
        q = [root]
        while q:
            v = q.pop(0)
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and p[match[to]] != -1):
                    cb = lca(v, to, p, base)
                    bl = [False] * n
                    mark_path(v, cb, to, p, base, bl)
                    mark_path(to, cb, v, p, base, bl)
                    for u in range(n):
                        if bl[base[u]]:
                            base[u] = cb
                            if not used[u]:
                                used[u] = True
                                q.append(u)
                elif p[to] == -1:
                    p[to] = v
                    if match[to] == -1:
                        return to, p
                    to = match[to]
                    used[to] = True
                    q.append(to)
        return -1, p

    for i in range(n):
        if match[i] == -1 and adj[i]:
            v, p = find_path(i)
            while v != -1:
                pv = p[v]
                ppv = match[pv]
                match[v] = pv
                match[pv] = v
                v = ppv
    return sum(1 for i in range(n) if match[i] > i)


def main():
    wdir = sys.argv[1]
    check_bin = sys.argv[2]
    C0 = gen_rs7()
    assert len(C0) == QQ

    files = sorted(glob.glob(os.path.join(wdir, "q7_*.txt")))
    if not files:
        print("No q7 witness files found in", wdir)
        sys.exit(1)

    ok_cnt = 0
    for path in files:
        bn = os.path.basename(path)
        R, E = [], []
        with open(path) as f:
            for line in f:
                if line.startswith('#') or not line.strip():
                    continue
                parts = line.split()
                tag = parts[0]
                w = tuple(map(int, parts[1:]))
                assert len(w) == Q and all(0 <= x < Q for x in w), f"Bad word in {bn}"
                if tag == 'R':
                    R.append(w)
                elif tag == 'E':
                    E.append(w)
                else:
                    raise ValueError(f"Bad tag {tag} in {bn}")
        Rset, Eset = set(R), set(E)
        assert len(R) == len(Rset) and len(E) == len(Eset), f"Duplicates in {bn}"
        assert Rset <= C0, f"R not subset of C_RS in {bn}"
        assert Eset.isdisjoint(C0), f"E intersects C_RS in {bn}"

        # Check d_min >= 2 (geradeneinfach) on FULL T = (C0 \ R) u E
        for i in range(len(E)):
            for j in range(i + 1, len(E)):
                assert sum(a != b for a, b in zip(E[i], E[j])) >= 2, f"d(E,E)<2 in {bn}"
        for e in E:
            s0 = sum(e) % Q
            s1 = sum(k * e[k] for k in range(Q)) % Q
            if s0 != 0:
                col = (s1 * INV[s0]) % Q
                nb = list(e)
                nb[col] = (nb[col] - s0) % Q
                assert tuple(nb) in Rset, f"d(E, C_RS\\R)==1 in {bn}"

        # Check holes == 0 across all 21 projections on ALL 16807 faces
        # Since C0 covers every face exactly once, holes == 0 iff every face of R is covered by E.
        holes = {(p, tuple(r[k] for k in range(Q) if k not in p)) for r in R for p in PAIRS}
        for e in E:
            for p in PAIRS:
                holes.discard((p, tuple(e[k] for k in range(Q) if k not in p)))
        assert not holes, f"Holes={len(holes)} in {bn}"

        # Build full non-isolated G_2(T) independently via syndromes
        vid = {w: i for i, w in enumerate(E)}
        adj = [[] for _ in range(len(E))]
        for i in range(len(E)):
            for j in range(i + 1, len(E)):
                if sum(a != b for a, b in zip(E[i], E[j])) == 2:
                    adj[i].append(j)
                    adj[j].append(i)
        for i, e in enumerate(E):
            s0 = sum(e) % Q
            s1 = sum(k * e[k] for k in range(Q)) % Q
            for ci, cj in PAIRS:
                dj = ((s1 - ci * s0) * INV[cj - ci]) % Q
                di = (s0 - dj) % Q
                if di == 0 or dj == 0:
                    continue
                b = list(e)
                b[ci] = (b[ci] - di) % Q
                b[cj] = (b[cj] - dj) % Q
                bt = tuple(b)
                if bt in C0 and bt not in Rset:
                    if bt not in vid:
                        vid[bt] = len(adj)
                        adj.append([])
                    j = vid[bt]
                    adj[i].append(j)
                    adj[j].append(i)
        M_py = exact_matching_python(adj)

        out = subprocess.check_output([check_bin, path], text=True).strip()
        M_c = int(out.split(" M=")[1].split()[0])
        D_rs = int(out.split(" D_RS=")[1].split()[0])
        D_sw = int(out.split(" D_swap_ub=")[1].split()[0])
        assert M_py == M_c, f"Matching mismatch in {bn}: py={M_py} vs c={M_c}"
        c = len(E) - len(R)
        assert D_rs == c + 2 * len(R)
        assert M_py <= (c + D_rs) // 2
        print(f"OK {bn:34s} c={c:2d} |R|={len(R):2d} |E|={len(E):2d} D_RS={D_rs:3d} D_sw={D_sw:3d} M={M_py:2d} M/c={M_py/c:.5f} ub={(c+D_rs)/(2*c):.5f}")
        ok_cnt += 1
    print(f"VERIFIED {ok_cnt}/{ok_cnt} q=7 witnesses independently (full layer, Blossom C==Python).")


if __name__ == "__main__":
    main()
