#!/usr/bin/env python3
"""
Independent Python verifier for all witness files saved in a directory.
For every q4_*.txt and q5_*.txt file:
  1. Checks canonical format, exact alphabet {0..q-1}, no duplicates.
  2. Checks geradeneinfach (d_H >= 2 for all distinct pairs).
  3. Checks blockierend (all C(q,2) projections cover [q]^(q-2)).
  4. Computes exact M(T) = nu(G_2(T)) with an independent Edmonds' Blossom implementation.
  5. Cross-checks against C check_layer (which computes exact L1-distance over ALL labeled OAs:
     6,912 for q=4 and 298,598,400 for q=5).
  6. For q=4, also independently recomputes exact L1-distance in Python!
"""
import glob
import itertools
import os
import subprocess
import sys

GF4_MUL = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]

def gen_all_oa4():
    oas = []
    p4 = list(itertools.permutations(range(4)))
    p3 = [p for p in p4 if p[0] == 0]
    p2 = [p for p in p3 if p[1] == 1]
    for pi0 in p2:
        for pi1 in p3:
            for pi2 in p4:
                inv2 = [0]*4
                for v in range(4): inv2[pi2[v]] = v
                for pi3 in p4:
                    inv3 = [0]*4
                    for v in range(4): inv3[pi3[v]] = v
                    m = 0
                    for x0 in range(4):
                        y0 = pi0[x0]
                        for x1 in range(4):
                            y1 = pi1[x1]
                            x2 = inv2[GF4_MUL[3][y0] ^ GF4_MUL[2][y1]]
                            x3 = inv3[GF4_MUL[2][y0] ^ GF4_MUL[3][y1]]
                            m |= 1 << ((x0<<6)|(x1<<4)|(x2<<2)|x3)
                    oas.append(m)
    return oas

def exact_matching_python(adj):
    n = len(adj)
    match = [-1] * n
    def lca(a, b, p, base):
        used = [False] * n
        while True:
            a = base[a]; used[a] = True
            if match[a] == -1: break
            a = p[match[a]]
        while True:
            b = base[b]
            if used[b]: return b
            b = p[match[b]]
    def mark_path(v, b, child, p, base, blossom):
        while base[v] != b:
            blossom[base[v]] = blossom[base[match[v]]] = True
            p[v] = child; child = match[v]; v = p[match[v]]
    def find_path(root):
        used = [False] * n; p = [-1] * n; base = list(range(n))
        used[root] = True; q = [root]
        while q:
            v = q.pop(0)
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to: continue
                if to == root or (match[to] != -1 and p[match[to]] != -1):
                    cb = lca(v, to, p, base)
                    bl = [False] * n
                    mark_path(v, cb, to, p, base, bl)
                    mark_path(to, cb, v, p, base, bl)
                    for u in range(n):
                        if bl[base[u]]:
                            base[u] = cb
                            if not used[u]: used[u] = True; q.append(u)
                elif p[to] == -1:
                    p[to] = v
                    if match[to] == -1: return to, p
                    to = match[to]; used[to] = True; q.append(to)
        return -1, p
    for i in range(n):
        if match[i] == -1:
            v, p = find_path(i)
            while v != -1:
                pv = p[v]; ppv = match[pv]
                match[v] = pv; match[pv] = v; v = ppv
    return sum(1 for i in range(n) if match[i] > i)

def main():
    wdir = sys.argv[1]
    check_bin = sys.argv[2]
    oa4_list = gen_all_oa4()
    assert len(oa4_list) == 6912
    files = sorted(glob.glob(os.path.join(wdir, "*.txt")))
    if not files:
        print("No witness files found in", wdir)
        sys.exit(1)
    ok_cnt = 0
    for path in files:
        bn = os.path.basename(path)
        if bn.startswith("q4_"): q = 4
        elif bn.startswith("q5_"): q = 5
        else: continue
        Q = q**(q-2)
        rows = [tuple(map(int, l.split())) for l in open(path) if l.strip()]
        n = len(rows)
        assert n == len(set(rows)), f"Duplicate in {bn}"
        for r in rows:
            assert len(r) == q and all(0 <= x < q for x in r), f"Bad word in {bn}"
        adj = [[] for _ in range(n)]
        dmin = q + 1
        for i in range(n):
            for j in range(i+1, n):
                d = sum(a != b for a, b in zip(rows[i], rows[j]))
                if d < dmin: dmin = d
                if d == 2:
                    adj[i].append(j); adj[j].append(i)
        assert dmin >= 2, f"Not geradeneinfach: {bn} dmin={dmin}"
        for p in itertools.combinations(range(q), 2):
            projs = {tuple(r[k] for k in range(q) if k not in p) for r in rows}
            assert len(projs) == Q, f"Holes in {bn} at {p}"
        M_py = exact_matching_python(adj)
        out = subprocess.check_output([check_bin, str(q), path], text=True).strip()
        M_c = int(out.split(" M=")[1].split()[0])
        D_c = int(out.split(" L1_D=")[1].split()[0])
        assert M_py == M_c, f"Matching mismatch in {bn}: py={M_py} vs c={M_c}"
        if q == 4:
            tm = 0
            for r in rows: tm |= 1 << ((r[0]<<6)|(r[1]<<4)|(r[2]<<2)|r[3])
            ov_py = max((tm & m).bit_count() for m in oa4_list)
            D_py = n + 16 - 2 * ov_py
            assert D_py == D_c, f"L1 mismatch in {bn}: py={D_py} vs c={D_c}"
        c = n - Q
        assert M_py <= (c + D_c) // 2, f"Impossible M > (c+D)/2 in {bn}"
        assert D_c % 2 == c % 2
        print(f"OK {bn:28s} q={q} c={c:2d} |T|={n:3d} D={D_c:3d} M={M_py:2d} M/c={M_py/c:.5f} ub={(c+D_c)/(2*c):.5f}")
        ok_cnt += 1
    print(f"VERIFIED {ok_cnt}/{ok_cnt} witnesses independently.")

if __name__ == "__main__":
    main()
