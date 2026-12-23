#!/usr/bin/env python3
"""Export of the chain certificates for the Lean project combinatorics-lean/mds-q9.

Building plan: docs/fernziel/LEAN_MDS_Q9_BAUPLAN_OPUS.md §6.2. Usage:

    python3 export.py k4          # writes out/k4.json and out/MANIFEST.json
    python3 export.py k5          # writes out/k5.json and out/MANIFEST.json

Step k4 (no (11, 9^4, 8)_9 code, chain of Nr. 317, under the classification of 7-MOLS(9)):

* `reps`: the 11 classes n09k2-01 … n09k2-11 of the data set data/mds_q9 (the 11 species of
  7-MOLS(9)), word lists as numbers `sum_j 9^j w_j`, sorted; with their `sha256_words`.
* `target`: the class n10k3-01 (the doubly extended Reed-Solomon code [10,3,8]_9), likewise.
* `cands[p]`: all words `u` of length 9 that agree with every word of `reps[p]` in at most 2
  coordinates (candidate set of the layer step), sorted (depth-first search with counters).
* For the one species with 648 candidates (n09k2-01): a coloring of the candidates with colors
  1..8, obtained by propagation: the first 8 candidates sharing the coordinates 0, 1 (the
  smallest such prefix) get the colors 1..8, then repeatedly the candidate of smallest index with
  only one admissible color gets it (`prop`: vertex, color, and for each other color an earlier
  colored conflicting vertex, conflict = agreement in at least 2 coordinates).
* `iso`: column permutation `sigma` and symbol permutations `pi` with
  `w ↦ (pi[j][w[sigma[j]]])_j` mapping every word of n10k3-01 to a word of
  `Y_g = {(x, 0) : x ∈ reps[0]} ∪ {(c, g(c)) : c ∈ cands[0]}`, and for each word the index in the
  list `reps[0] ++ cands[0]` of its image's first 9 coordinates. Found with nauty (pynauty);
  any isomorphism will do, the Lean kernel checks it.

Step k5 (no (11, 9^5, 7)_9 code, chain MDS_Q9_REST_OPUS.md, under the classification of
6-MOLS(9)): see `k5` below.

Step k6a (K6.1, (7, 9^2, 6) -> (8, 9^3, 6) under the classification of 5-MOLS(9)): see `k6a`.

Step k6b (K6.2, (8, 9^3, 6) -> (9, 9^4, 6), and the candidates of the three (9, 9^4, 6) codes
for the count step): see `k6b`.

Step k6m (measurements for K6.2 - K6.4 and the coloring question, no certificates): see `k6m`.

Steps k7a, k7b, k7n (t = 7 without K7.1: K7.2 (7, 9^3, 5) -> (8, 9^4, 5), K7.3 (8, 9^4, 5) ->
(9, 9^5, 5), and the candidates of the three (9, 9^5, 5) codes for the count step): see `k7a`,
`k7b`, `k7n`.

Needs numpy and pynauty.

Every number in the output is checked again here (agreements, colors, iso); the Lean kernel
checks them independently. Deterministic: same input, same bytes.
"""
import gzip
import hashlib
import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data" / "mds_q9"
OUT = Path(__file__).resolve().parent / "out"


def classes():
    return {c["id"]: c for c in json.loads((DATA / "classes.json").read_text())}


def words(cid, cl):
    raw = gzip.open(DATA / cl[cid]["file"], "rt").read()
    sha = hashlib.sha256(raw.encode()).hexdigest()
    assert sha == cl[cid]["sha256_words"], cid
    return [tuple(map(int, line.split())) for line in raw.splitlines() if line.strip()], sha


def enc(w):
    return sum(v * 9 ** j for j, v in enumerate(w))


def agree(a, b):
    return sum(x == y for x, y in zip(a, b))


def candidates(X, s):
    n = len(X[0])
    col = [[[i for i, x in enumerate(X) if x[j] == v] for v in range(9)] for j in range(n)]
    cnt = [0] * len(X)
    out = []

    def rec(j, w):
        if j == n:
            out.append(tuple(w))
            return
        for v in range(9):
            ok = True
            for i in col[j][v]:
                cnt[i] += 1
                ok = ok and cnt[i] <= s
            if ok:
                rec(j + 1, w + [v])
            for i in col[j][v]:
                cnt[i] -= 1

    rec(0, [])
    return sorted(out, key=enc)


def propagate(L, conflict):
    n = len(L)
    groups = {}
    for i, c in enumerate(L):
        groups.setdefault((c[0], c[1]), []).append(i)
    first = min(groups, key=lambda pq: pq[0] + 9 * pq[1])
    rainbow = groups[first]
    assert len(rainbow) == 8
    color = {v: k + 1 for k, v in enumerate(rainbow)}
    rank = {v: r for r, v in enumerate(rainbow)}
    prop = []
    changed = True
    while changed:
        changed = False
        for v in range(n):
            if v in color:
                continue
            seen = {}
            for w in sorted((w for w in conflict[v] if w in color), key=lambda w: rank[w]):
                seen.setdefault(color[w], w)
            free = [k for k in range(1, 9) if k not in seen]
            assert free, "propagation: no admissible color"
            if len(free) == 1:
                k = free[0]
                color[v] = k
                rank[v] = len(rank)
                prop.append([v, k, [seen[kk] for kk in range(1, 9) if kk != k]])
                changed = True
    assert len(color) == n, "propagation stalls"
    return rainbow, prop, [color[i] for i in range(n)]


def iso(A, B):
    """Column permutation sigma, symbol permutations pi with {psi(a)} = B, psi(a)_j = pi_j(a_sigma_j)."""
    import pynauty
    n = len(A[0])

    def graph(C):
        N = len(C)
        adj = {i: [] for i in range(N + 9 * n + n)}
        for i, w in enumerate(C):
            for j, v in enumerate(w):
                adj[i].append(N + 9 * j + v)
        for j in range(n):
            for v in range(9):
                adj[N + 9 * j + v].append(N + 9 * n + j)
        parts = [set(range(N)), set(range(N, N + 9 * n)), set(range(N + 9 * n, N + 10 * n))]
        return pynauty.Graph(len(adj), adjacency_dict=adj, vertex_coloring=parts), N

    ga, N = graph(A)
    gb, _ = graph(B)
    assert pynauty.certificate(ga) == pynauty.certificate(gb), "not isomorphic"
    la, lb = pynauty.canon_label(ga), pynauty.canon_label(gb)
    inv_b = {x: i for i, x in enumerate(lb)}
    m = {la[i]: lb[i] for i in range(len(la))}  # vertex of A -> vertex of B
    col = {j: m[N + 9 * n + j] - N - 9 * n for j in range(n)}  # A column -> B column
    sigma = [None] * n
    for ja, jb in col.items():
        sigma[jb] = ja
    pi = [[None] * 9 for _ in range(n)]
    for ja in range(n):
        for v in range(9):
            t = m[N + 9 * ja + v] - N
            jb, vb = divmod(t, 9)
            assert jb == col[ja]
            pi[jb][v] = vb
    del inv_b
    Bset = set(B)
    for a in A:
        assert tuple(pi[j][a[sigma[j]]] for j in range(n)) in Bset
    return sigma, pi


def k4():
    cl = classes()
    rep_ids = [f"n09k2-{i:02d}" for i in range(1, 12)]
    reps, shas, cands = [], [], []
    for cid in rep_ids:
        X, sha = words(cid, cl)
        reps.append(sorted(X, key=enc))
        shas.append(sha)
        cands.append(candidates(X, 2))
    counts = [len(c) for c in cands]
    assert counts[0] == 648 and all(c < 648 for c in counts[1:]), counts
    L = cands[0]
    conflict = [[j for j in range(len(L)) if j != i and agree(L[i], L[j]) >= 2]
                for i in range(len(L))]
    rainbow, prop, colors = propagate(L, conflict)
    # independent re-check of the propagation certificate
    order = {v: r for r, v in enumerate(rainbow + [p[0] for p in prop])}
    for v, k, wit in prop:
        assert [colors[w] for w in wit] == [kk for kk in range(1, 9) if kk != k]
        assert all(order[w] < order[v] and agree(L[v], L[w]) >= 2 for w in wit)
    D, dsha = words("n10k3-01", cl)
    D = sorted(D, key=enc)
    Yg = [x + (0,) for x in reps[0]] + [c + (colors[i],) for i, c in enumerate(L)]
    sigma, pi = iso(D, Yg)
    prefix = {y[:9]: i for i, y in enumerate(Yg)}
    index = [prefix[tuple(pi[j][d[sigma[j]]] for j in range(10))[:9]] for d in D]
    for d, i in zip(D, index):
        assert tuple(pi[j][d[sigma[j]]] for j in range(10)) == Yg[i]
    # every pair of candidates of one color agrees in at most 1 coordinate (Y_g is a code)
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            assert colors[i] != colors[j] or agree(L[i], L[j]) <= 1
    return {
        "step": "k4",
        "encoding": "word w of length n as sum_j 9^j w_j; symbols s = a + 3b <-> a + b i",
        "reps": [{"id": cid, "sha256_words": sha, "words": [enc(x) for x in X]}
                 for cid, sha, X in zip(rep_ids, shas, reps)],
        "cands": [[enc(c) for c in C] for C in cands],
        "desarg": 0,
        "rainbow": rainbow,
        "prop": prop,
        "colors": colors,
        "target": {"id": "n10k3-01", "sha256_words": dsha, "words": [enc(d) for d in D]},
        "iso": {"sigma": sigma, "pi": pi, "index": index},
    }


# ---------------------------------------------------------------- step k5

def bkey(e):
    """Order of the candidate lists: bucket e % 81 (the leaf test of the Lean checker), then e."""
    return (e % 81, e)


def cand_list(X, s):
    return sorted((enc(c) for c in candidates(X, s)), key=bkey)


def dec(e, n):
    return tuple(e // 9 ** j % 9 for j in range(n))


def popcount(x):
    return x.bit_count()


def ec_search(W, n, k, admissible):
    """Exact-cover search over the vertex words W (numbers, length n), as checked by `ecRun`
    (MdsQ9/Chain/Cover.lean): patterns of k columns; a state (S, A) with A = 0 whose S hits
    every admissible pattern is a solution, every other state gets a record (P, us): an
    admissible pattern P that S misses, with the minimum number of available hitters, and the
    list us of all available vertices hitting P. Returns records (depth first, children in
    order), the solutions and the number of nodes."""
    N = len(W)
    words = [dec(e, n) for e in W]
    M = [[sum(1 << i for i, c in enumerate(words) if c[j] == v) for v in range(9)]
         for j in range(n)]
    Ts = list(itertools.combinations(range(n), k))
    pats = [tuple(zip(T, vals)) for T in Ts for vals in itertools.product(range(9), repeat=k)]
    pats = [P for P in pats if admissible(P)]
    full = (1 << N) - 1

    def H(P):
        m = full
        for j, v in P:
            m &= M[j][v]
        return m

    HP = [H(P) for P in pats]
    conf = []
    for u in range(N):
        m = 0
        for T in Ts:
            m |= H(tuple((j, words[u][j]) for j in T))
        conf.append(m)
    records, sols, nodes = [], [], [0]

    def rec(S, A):
        nodes[0] += 1
        best = None
        for P, h in zip(pats, HP):
            if S & h:
                continue
            c = popcount(A & h)
            if best is None or c < best[0]:
                best = (c, P, h)
                if c <= 1:
                    break
        if best is None:
            assert A == 0
            sols.append(S)
            return
        _, P, h = best
        us = [u for u in range(N) if (A & h) >> u & 1]
        records.append([[list(p) for p in P], us])
        for u in us:
            rec(S | 1 << u, A ^ (A & conf[u]))

    sys.setrecursionlimit(100000)
    rec(0, full)
    return {"records": records, "sols": sols, "nodes": nodes[0],
            "masks": M, "Ts": [list(T) for T in Ts]}


def sim_ec(W, n, ec, admissible_lean, sols):
    """Independent re-run of the certificate with the semantics of `ecRun`."""
    N = len(W)
    words = [dec(e, n) for e in W]

    def hits(u, P):
        return all(words[u][j] == v for j, v in P)

    def conf(u, v):
        return any(all(words[u][j] == words[v][j] for j in T) for T in ec["Ts"])

    cs = list(ec["records"])
    st = [(0, (1 << N) - 1)]
    pos = 0
    steps = 0
    while st:
        S, A = st.pop(0)
        steps += 1
        if A == 0 and S in sols:
            continue
        P, us = cs[pos]
        pos += 1
        assert admissible_lean(P)
        HPset = {u for u in range(N) if hits(u, P)}
        assert not any(S >> u & 1 for u in HPset)
        assert sorted(u for u in HPset if A >> u & 1) == sorted(us)
        st = [(S | 1 << u, A & ~sum(1 << v for v in range(N) if conf(u, v))) for u in us] + st
    assert pos == len(cs)
    return steps


def layer_ec(W, n, k):
    """Layers of the vertex set W: exact covers of all k-patterns, the 8 solutions partition W."""
    ec = ec_search(W, n, k, lambda P: True)
    assert len(ec["sols"]) == 8, len(ec["sols"])
    N = len(W)
    assert sum(ec["sols"]) == (1 << N) - 1 and all(popcount(m) == N // 8 for m in ec["sols"])
    colors = [next(i + 1 for i, m in enumerate(ec["sols"]) if m >> v & 1) for v in range(N)]
    return ec, colors


def iso_to(D, Yg):
    sigma, pi = iso(D, Yg)
    n = len(D[0])
    prefix = {y[:n - 1]: i for i, y in enumerate(Yg)}
    index = [prefix[tuple(pi[j][d[sigma[j]]] for j in range(n))[:n - 1]] for d in D]
    for d, i in zip(D, index):
        assert tuple(pi[j][d[sigma[j]]] for j in range(n)) == Yg[i]
    assert sorted(index) == list(range(len(Yg)))
    return {"sigma": sigma, "pi": pi, "index": index}


def k5():
    cl = classes()
    rep_ids = [f"n08k2-{i:02d}" for i in range(1, 16)]
    reps, shas, cands = [], [], []
    for cid in rep_ids:
        X, sha = words(cid, cl)
        reps.append(sorted(X, key=enc))
        shas.append(sha)
        cands.append(cand_list(X, 2))
    counts = [len(c) for c in cands]
    assert counts == [0, 1296, 0, 1080, 432, 192, 324, 0, 408, 0, 270, 384, 384, 84, 192], counts
    trip8 = list(itertools.combinations(range(8), 3))

    def not_hit_by(X):
        hit = {tuple((j, x[j]) for j in T) for x in X for T in trip8}
        return lambda P: P not in hit

    def lean_ok(X):
        def ok(P):
            P = [tuple(p) for p in P]
            return (len(P) == 3 and len({j for j, _ in P}) == 3 and all(j < 8 and v < 9 for j, v in P)
                    and not any(all(x[j] == v for j, v in P) for x in X))
        return ok

    # n08k2-04 (dual Hall): one pattern hit neither by X nor by a candidate
    X3 = reps[3]
    ok3 = not_hit_by(X3)
    W3 = [dec(e, 8) for e in cands[3]]
    dead = next(tuple(zip(T, v)) for T in trip8 for v in itertools.product(range(9), repeat=3)
                if ok3(tuple(zip(T, v))) and not any(all(w[j] == x for j, x in zip(T, v)) for w in W3))
    dual = {"species": 3, "pattern": [list(p) for p in dead]}
    # n08k2-02 (desarguesian): the union of the layers 1..8
    X1 = reps[1]
    un = ec_search(cands[1], 8, 3, not_hit_by(X1))
    assert len(un["sols"]) == 2 and all(popcount(m) == 648 for m in un["sols"]), un["nodes"]
    sim_ec(cands[1], 8, un, lean_ok(X1), un["sols"])
    D3, sha3 = words("n09k3-01", cl)
    D3 = sorted(D3, key=enc)
    sols51 = []
    for m in un["sols"]:
        U = [e for i, e in enumerate(cands[1]) if m >> i & 1]
        ec, colors = layer_ec(U, 8, 2)
        sim_ec(U, 8, ec, lambda P: len(P) == 2 and P[0][0] < P[1][0] < 8 and all(v < 9 for _, v in P),
               ec["sols"])
        Yg = [x + (0,) for x in X1] + [dec(e, 8) + (c,) for e, c in zip(U, colors)]
        sols51.append({"mask": m, "words": U, "records": ec["records"], "layers": ec["sols"],
                       "colors": colors, "nodes": ec["nodes"], "iso": iso_to(D3, Yg)})
    # K5.2: the candidates of n09k3-01 and their layers
    C3 = cand_list(D3, 3)
    assert len(C3) == 5832
    ec, colors = layer_ec(C3, 9, 3)
    D4, sha4 = words("n10k4-01", cl)
    D4 = sorted(D4, key=lambda d: enc(d) % 6561)
    assert [enc(d) % 6561 for d in D4] == list(range(6561))
    Yg = [x + (0,) for x in D3] + [dec(e, 9) + (c,) for e, c in zip(C3, colors)]
    k52 = {"cands": C3, "records": ec["records"], "layers": ec["sols"], "colors": colors,
           "nodes": ec["nodes"], "iso": iso_to(D4, Yg)}
    return {
        "step": "k5",
        "encoding": "word w of length n as sum_j 9^j w_j; symbols s = a + 3b <-> a + b i; "
                    "candidate lists ordered by (e % 81, e)",
        "reps": [{"id": cid, "sha256_words": sha, "words": [enc(x) for x in X]}
                 for cid, sha, X in zip(rep_ids, shas, reps)],
        "cands": cands,
        "dualhall": dual,
        "desarg": {"species": 1, "records": un["records"], "sols": un["sols"], "nodes": un["nodes"],
                   "split": sols51},
        "t3": {"id": "n09k3-01", "sha256_words": sha3, "words": [enc(d) for d in D3]},
        "k52": k52,
        "t4": {"id": "n10k4-01", "sha256_words": sha4, "words": [enc(d) for d in D4]},
    }


# ---------------------------------------------------------------- step k6a (K6.1)

def nauty_graph(C):
    import pynauty
    n = len(C[0])
    N = len(C)
    adj = {i: [] for i in range(N + 9 * n + n)}
    for i, w in enumerate(C):
        for j, v in enumerate(w):
            adj[i].append(N + 9 * j + v)
    for j in range(n):
        for v in range(9):
            adj[N + 9 * j + v].append(N + 9 * n + j)
    parts = [set(range(N)), set(range(N, N + 9 * n)), set(range(N + 9 * n, N + 10 * n))]
    return pynauty.Graph(len(adj), adjacency_dict=adj, vertex_coloring=parts)


def code_cert(C):
    import pynauty
    return pynauty.certificate(nauty_graph(C))


def sim_ec_np(W, n, ec, admissible, sols, k_conf):
    """Independent re-run of a search-tree certificate (semantics of `ecRun`), with conflicts from
    an agreement matrix (numpy) instead of masks: u, v conflict iff they agree in >= k_conf
    coordinates (which is the same as sharing a pattern on some k_conf-set of columns)."""
    import numpy as np
    N = len(W)
    A_ = np.array([dec(e, n) for e in W], dtype=np.int8)
    sols = set(sols)
    conf_cache = {}

    def confm(u):
        if u not in conf_cache:
            ag = (A_ == A_[u]).sum(axis=1) >= k_conf
            conf_cache[u] = int("".join("1" if b else "0" for b in ag[::-1]), 2)
        return conf_cache[u]

    def hits(P):
        m = np.ones(N, dtype=bool)
        for j, v in P:
            m &= A_[:, j] == v
        return [int(i) for i in np.nonzero(m)[0]]

    cs = ec["records"]
    st = [(0, (1 << N) - 1)]
    pos = steps = 0
    while st:
        S, A = st.pop(0)
        steps += 1
        if A == 0 and S in sols:
            continue
        P, us = cs[pos]
        pos += 1
        P = [tuple(p) for p in P]
        assert admissible(P)
        HP = hits(P)
        assert not any(S >> u & 1 for u in HP)
        assert [u for u in HP if A >> u & 1] == sorted(us)
        st = [(S | 1 << u, A & ~confm(u)) for u in us] + st
    assert pos == len(cs)
    return steps


def skey(e, n):
    """Order of the depth-first search of the Lean checker `dfsS`: digit 0 first."""
    return tuple(e // 9 ** j % 9 for j in range(n))


def cand_list_s(X, s):
    n = len(X[0])
    return sorted((enc(c) for c in candidates(X, s)), key=lambda e: skey(e, n))


def k6a():
    """K6.1: (7, 9^2, 6) -> (8, 9^3, 6) under the classification of 5-MOLS(9) (56 species)."""
    import time
    cl = classes()
    rep_ids = [f"n07k2-{i:02d}" for i in range(1, 57)]
    t3_ids = [f"n08k3-{i:02d}" for i in range(1, 6)]
    t3, t3certs = [], []
    for cid in t3_ids:
        D, sha = words(cid, cl)
        D = sorted(D, key=enc)
        t3.append({"id": cid, "sha256_words": sha, "words": [enc(d) for d in D], "D": D})
        t3certs.append(code_cert(D))
    assert len(set(t3certs)) == 5
    trip7 = list(itertools.combinations(range(7), 3))
    reps, cands, unions = [], [], []
    for p, cid in enumerate(rep_ids):
        t0 = time.time()
        X, sha = words(cid, cl)
        X = sorted(X, key=enc)
        L = cand_list_s(X, 2)
        hit = {tuple((j, x[j]) for j in T) for x in X for T in trip7}

        def okP(P, hit=hit):
            P = tuple(tuple(q) for q in P)
            return (len(P) == 3 and len({j for j, _ in P}) == 3 and all(j < 7 and v < 9 for j, v in P)
                    and P not in hit)
        un = ec_search(L, 7, 3, lambda P, hit=hit: P not in hit)
        assert all(popcount(m) == 648 for m in un["sols"])
        sim_ec_np(L, 7, un, okP, un["sols"], 3)
        split = []
        for m in un["sols"]:
            U = [e for i, e in enumerate(L) if m >> i & 1]
            ec, colors = layer_ec(U, 7, 2)
            sim_ec_np(U, 7, ec, lambda P: len(P) == 2 and P[0][0] < P[1][0] < 7 and all(v < 9 for _, v in P),
                      ec["sols"], 2)
            Yg = [x + (0,) for x in X] + [dec(e, 7) + (c,) for e, c in zip(U, colors)]
            q = t3certs.index(code_cert(Yg))
            split.append({"mask": m, "records": ec["records"], "layers": ec["sols"], "colors": colors,
                          "nodes": ec["nodes"], "cls": q, "iso": iso_to(t3[q]["D"], Yg)})
        reps.append({"id": cid, "sha256_words": sha, "words": [enc(x) for x in X]})
        cands.append(L)
        unions.append({"records": un["records"], "sols": un["sols"], "nodes": un["nodes"], "split": split})
        print(f"k6a {cid}: {len(L)} candidates, union nodes {un['nodes']}, solutions {len(un['sols'])}, "
              f"classes {[s['cls'] for s in split]}, layer nodes {[s['nodes'] for s in split]}, "
              f"{time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    return {
        "step": "k6a",
        "encoding": "word w of length n as sum_j 9^j w_j; symbols s = a + 3b <-> a + b i; "
                    "candidate lists in the order of the depth-first search (digit 0 first)",
        "reps": reps,
        "cands": cands,
        "union": unions,
        "t3": [{k: v for k, v in c.items() if k != "D"} for c in t3],
    }


# ---------------------------------------------------------------- step k6b (K6.2 and the count)

def ec_np_rec(C, k, adm=None):
    """Exact cover of the k-patterns (admissible ones) by the words C (numpy array), as checked
    by `ecRun`/`ecTo` (MdsQ9/Chain/Cover.lean, Closed.lean): at every node the first admissible
    unhit pattern with the fewest available hitters, all of them as children in increasing
    order. Returns the records [pattern, hitters] in depth-first order and the solutions
    (sorted index lists). Iterative (the trees of K6.2 are chains of thousands of nodes)."""
    import numpy as np
    N, n = C.shape
    Ts = list(itertools.combinations(range(n), k))
    PID, NP = pat_ids(C, k)
    if adm is None:
        adm = np.ones(NP, bool)
    order = np.argsort(PID.ravel(), kind="stable")
    owners = order // PID.shape[1]
    starts = np.searchsorted(PID.ravel()[order], np.arange(NP + 1))
    avail = np.ones(N, bool)
    cnt = np.bincount(PID.ravel(), minlength=NP).astype(np.int64)
    hit = np.zeros(NP, bool)
    recs, sols, chosen = [], [], []

    def pat(i):
        T, r = Ts[i // 9 ** k], i % 9 ** k
        return [[j, r // 9 ** (k - 1 - a) % 9] for a, j in enumerate(T)]

    stack = [("node",)]
    while stack:
        act = stack.pop()
        if act[0] == "node":
            m = np.where(adm & ~hit, cnt, 1 << 40)
            i = int(np.argmin(m))
            if m[i] == 1 << 40:
                sols.append(sorted(chosen))
                continue
            us = [int(u) for u in owners[starts[i]:starts[i + 1]] if avail[u]]
            recs.append([pat(i), sorted(us)])
            stack.extend(("child", u) for u in reversed(sorted(us)))
        elif act[0] == "child":
            u = act[1]
            av = np.nonzero(avail)[0]
            conf = av[(C[av] == C[u]).sum(1) >= k]
            avail[conf] = False
            np.subtract.at(cnt, PID[conf].ravel(), 1)
            new = PID[u][~hit[PID[u]]]
            hit[new] = True
            chosen.append(u)
            stack.append(("undo", conf, new))
            stack.append(("node",))
        else:
            _, conf, new = act
            chosen.pop()
            hit[new] = False
            np.add.at(cnt, PID[conf].ravel(), 1)
            avail[conf] = True
    return recs, sols


def k6b():
    """K6.2: (8, 9^3, 6) -> (9, 9^4, 6), and the candidates of the three (9, 9^4, 6) codes.

    * `t3`, `t4`: the classes n08k3-01 … 05 and n09k4-01 … 03, word lists sorted.
    * `cands3[q]`: the words of length 8 agreeing with every word of `t3[q]` in at most 3
      coordinates, in the order of the depth-first search (digit 0 first; 0 or 11 664 words).
    * `union[q]`: the search tree (`records`) over `cands3[q]` of the exact covers of the patterns
      of 4 columns missed by `t3[q]` (conflict: agreement >= 4), its solutions `sols` (bit sets
      over the candidates), and per solution (`split`) the search tree of the layers (patterns of
      3 columns, conflict: agreement >= 3), the 8 layers, the colors 1..8, the class `cls` of
      the extension (index into `t4`) and an isomorphism `iso` from `t4[cls]` to
      `Y_g = {(x, 0) : x ∈ t3[q]} ∪ {(c, g(c))}` (as in k6a).
    * `cands4[r]`: the words of length 9 agreeing with every word of `t4[r]` in at most 4
      coordinates, in search order (52 488 = 9^5 - 9^4 words each).
    """
    import time
    import numpy as np
    cl = classes()
    t3_ids = [f"n08k3-{i:02d}" for i in range(1, 6)]
    t4_ids = [f"n09k4-{i:02d}" for i in range(1, 4)]
    t3, t4, t4certs = [], [], []
    for cid in t3_ids:
        D, sha = words(cid, cl)
        D = sorted(D, key=enc)
        t3.append({"id": cid, "sha256_words": sha, "words": [enc(d) for d in D], "D": D})
    for cid in t4_ids:
        D, sha = words(cid, cl)
        D = sorted(D, key=enc)
        t4.append({"id": cid, "sha256_words": sha, "words": [enc(d) for d in D], "D": D})
        t4certs.append(code_cert(D))
    assert len(set(t4certs)) == 3
    cands3, unions = [], []
    for q, c in enumerate(t3):
        t0 = time.time()
        X = c["D"]
        P, _ = cand_levels_np(X, 3)
        L = sorted((enc(tuple(int(v) for v in w)) for w in P), key=lambda e: skey(e, 8))
        cands3.append(L)
        if not L:
            unions.append({"records": [], "sols": [], "split": []})
            print(f"k6b {c['id']}: no candidates", file=sys.stderr, flush=True)
            continue
        C = np.array([dec(e, 8) for e in L], dtype=np.int64)
        PX, NP = pat_ids(np.array(X, dtype=np.int64), 4)
        adm = np.ones(NP, bool)
        adm[PX.ravel()] = False
        recs, sl = ec_np_rec(C, 4, adm)
        sols = [sum(1 << i for i in s) for s in sl]
        assert all(len(s) == 9 ** 4 - 9 ** 3 for s in sl)
        hit = {tuple((j, x[j]) for j in T) for x in X for T in itertools.combinations(range(8), 4)}

        def okP(P, hit=hit):
            P = tuple(tuple(p) for p in P)
            return (len(P) == 4 and len({j for j, _ in P}) == 4 and all(j < 8 and v < 9 for j, v in P)
                    and P not in hit)
        sim_ec_np(L, 8, {"records": recs}, okP, sols, 4)
        split = []
        for m, s in zip(sols, sl):
            U = [L[i] for i in s]
            lrecs, lsl = ec_np_rec(C[s], 3)
            assert len(lsl) == 8 and sorted(sum(lsl, [])) == list(range(len(U)))
            layers = [sum(1 << i for i in x) for x in lsl]
            sim_ec_np(U, 8, {"records": lrecs},
                      lambda P: len(P) == 3 and len({j for j, _ in P}) == 3 and all(j < 8 and v < 9 for j, v in P),
                      layers, 3)
            colors = [next(g + 1 for g, x in enumerate(layers) if x >> v & 1) for v in range(len(U))]
            Yg = [x + (0,) for x in X] + [dec(e, 8) + (g,) for e, g in zip(U, colors)]
            r = t4certs.index(code_cert(Yg))
            split.append({"mask": m, "records": lrecs, "layers": layers, "colors": colors, "cls": r,
                          "iso": iso_to(t4[r]["D"], Yg)})
        unions.append({"records": recs, "sols": sols, "split": split})
        print(f"k6b {c['id']}: {len(L)} candidates, union records {len(recs)}, solutions {len(sols)}, "
              f"classes {[x['cls'] for x in split]}, layer records {[len(x['records']) for x in split]}, "
              f"{time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    cands4 = []
    for c in t4:
        P, _ = cand_levels_np(c["D"], 4)
        L = sorted((enc(tuple(int(v) for v in w)) for w in P), key=lambda e: skey(e, 9))
        assert len(L) == 9 ** 5 - 9 ** 4
        cands4.append(L)
        print(f"k6b {c['id']}: {len(L)} candidates", file=sys.stderr, flush=True)
    return {
        "step": "k6b",
        "encoding": "word w of length n as sum_j 9^j w_j; symbols s = a + 3b <-> a + b i; "
                    "candidate lists in the order of the depth-first search (digit 0 first)",
        "t3": [{k: v for k, v in c.items() if k != "D"} for c in t3],
        "t4": [{k: v for k, v in c.items() if k != "D"} for c in t4],
        "cands3": cands3,
        "union": unions,
        "cands4": cands4,
    }


# ---------------------------------------------------------------- step k6m (measurements)

def cand_levels_np(X, t):
    """Candidates (agreement <= t with every word) of an MDS code X of strength t, by a
    level-wise depth-first search: a prefix of length j + 1 survives if for no t-set T of the
    first j columns the codeword determined by T agrees in column j. Returns the candidates and
    the number of surviving prefixes per level (the nodes of the search)."""
    import numpy as np
    X = np.array(X, dtype=np.int64)
    N, n = X.shape
    assert N == 9 ** t
    look = {}
    for T in itertools.combinations(range(n), t):
        key = sum(X[:, j] * 9 ** i for i, j in enumerate(T))
        tab = np.full(9 ** t, -1, dtype=np.int64)
        tab[key] = np.arange(N)
        assert (tab >= 0).all()
        look[T] = tab
    P = np.zeros((1, 0), dtype=np.int64)
    sizes = []
    for j in range(n):
        P = np.repeat(P, 9, axis=0)
        P = np.hstack([P, np.tile(np.arange(9), len(P) // 9)[:, None]])
        ok = np.ones(len(P), bool)
        for T in itertools.combinations(range(j), t):
            key = sum(P[:, a] * 9 ** i for i, a in enumerate(T))
            ok &= X[look[T][key], j] != P[:, j]
        P = P[ok]
        sizes.append(int(len(P)))
    return P, sizes


def pat_ids(C, k):
    import numpy as np
    n = C.shape[1]
    Ts = list(itertools.combinations(range(n), k))
    P = np.empty((len(C), len(Ts)), dtype=np.int64)
    for ti, T in enumerate(Ts):
        P[:, ti] = ti * 9 ** k + sum(C[:, j] * 9 ** (k - 1 - i) for i, j in enumerate(T))
    return P, len(Ts) * 9 ** k


def ec_np(C, k, adm=None):
    """Exact cover of the k-patterns (admissible ones) by words of C, numpy version of
    `ec_search` (pattern with the fewest available hitters, all of them as children).
    Returns nodes, solutions (lists of indices), dead nodes, largest branching."""
    import numpy as np
    import threading
    N = len(C)
    PID, NP = pat_ids(C, k)
    if adm is None:
        adm = np.ones(NP, bool)
    order = np.argsort(PID.ravel(), kind="stable")
    owners = order // PID.shape[1]
    starts = np.searchsorted(PID.ravel()[order], np.arange(NP + 1))
    avail = np.ones(N, bool)
    cnt = np.bincount(PID.ravel(), minlength=NP).astype(np.int64)
    hit = np.zeros(NP, bool)
    st = {"nodes": 0, "sols": [], "dead": 0, "maxus": 0}
    chosen = []

    def rec():
        st["nodes"] += 1
        m = np.where(adm & ~hit, cnt, 1 << 40)
        i = int(np.argmin(m))
        if m[i] == 1 << 40:
            st["sols"].append(sorted(chosen))
            return
        del m
        us = [int(u) for u in owners[starts[i]:starts[i + 1]] if avail[u]]
        st["maxus"] = max(st["maxus"], len(us))
        st["dead"] += not us
        for u in us:
            av = np.nonzero(avail)[0]
            conf = av[(C[av] == C[u]).sum(1) >= k]
            del av
            avail[conf] = False
            np.subtract.at(cnt, PID[conf].ravel(), 1)
            new = PID[u][~hit[PID[u]]]
            hit[new] = True
            chosen.append(u)
            rec()
            chosen.pop()
            hit[new] = False
            np.add.at(cnt, PID[conf].ravel(), 1)
            avail[conf] = True

    sys.setrecursionlimit(1000000)
    threading.stack_size(1 << 29)
    th = threading.Thread(target=rec)
    th.start()
    th.join()
    return st


def propagation_np(U, t, max_groups=None):
    """Propagation coloring of K4 (a vertex gets the last color not excluded by a conflicting
    colored vertex; conflict = agreement >= t), started from every rainbow group: the 8 words
    sharing a t-pattern. Returns {outcome: number of groups}, outcome ok / stall / contra."""
    import numpy as np
    U = np.array(U)
    N, n = U.shape
    conf = ((U[:, None, :] == U[None, :, :]).sum(2) >= t) & ~np.eye(N, dtype=bool)
    res, tried = {}, 0
    for T in itertools.combinations(range(n), t):
        groups = {}
        for u in range(N):
            groups.setdefault(tuple(U[u, list(T)]), []).append(u)
        for key in sorted(groups):
            rb = groups[key]
            if len(rb) != 8 or (max_groups is not None and tried >= max_groups):
                continue
            tried += 1
            color = np.zeros(N, np.int64)
            color[rb] = np.arange(1, 9)
            seen = np.zeros((N, 9), bool)
            for i, v in enumerate(rb):
                seen[conf[v], i + 1] = True
            out = "stall"
            while True:
                c7 = seen[:, 1:].sum(1)
                cand = np.nonzero((color == 0) & (c7 >= 7))[0]
                if len(cand) == 0:
                    out = "ok" if (color > 0).all() else "stall"
                    break
                v = cand[0]
                if c7[v] == 8:
                    out = "contra"
                    break
                c = int(np.nonzero(~seen[v, 1:])[0][0]) + 1
                color[v] = c
                seen[conf[v], c] = True
            res[out] = res.get(out, 0) + 1
    return res


def k6m():
    """Measurements for K6.2 - K6.4 (no certificates): candidate numbers and search sizes of
    the classes n08k3, n09k4, n10k5; union and layer trees of K6.2 with the class of every
    extension; layer trees of K6.3; propagation (K4) on the layer steps."""
    import time
    import numpy as np
    cl = classes()
    out = {"step": "k6m", "cands": {}, "k62": {}, "k63": {}, "prop": {}}
    C = {}
    for cid, t in ([(f"n08k3-{i:02d}", 3) for i in range(1, 6)] + [(f"n09k4-{i:02d}", 4) for i in range(1, 4)]
                   + [(f"n10k5-{i:02d}", 5) for i in range(1, 4)]):
        t0 = time.time()
        X, _ = words(cid, cl)
        P, sizes = cand_levels_np(X, t)
        C[cid] = P
        out["cands"][cid] = {"s": t, "cands": int(len(P)), "need": 9 ** (t + 1) - 9 ** t,
                             "levels": sizes, "nodes": sum(sizes)}
        print(f"k6m {cid}: {len(P)} candidates, levels {sizes}, {time.time() - t0:.0f} s",
              file=sys.stderr, flush=True)
    t4 = {}
    for cid in ["n09k4-01", "n09k4-02", "n09k4-03"]:
        D, _ = words(cid, cl)
        t4[code_cert(D)] = cid
    for cid in ["n08k3-01", "n08k3-02", "n08k3-03", "n08k3-04", "n08k3-05"]:
        if len(C[cid]) == 0:
            continue
        t0 = time.time()
        X, _ = words(cid, cl)
        PX, NP = pat_ids(np.array(X, dtype=np.int64), 4)
        adm = np.ones(NP, bool)
        adm[PX.ravel()] = False
        un = ec_np(C[cid], 4, adm)
        sols = []
        for s in un["sols"]:
            U = C[cid][s]
            ls = ec_np(U, 3)
            assert len(ls["sols"]) == 8 and sorted(sum(ls["sols"], [])) == list(range(len(U)))
            Yg = [tuple(x) + (0,) for x in X]
            for c, layer in enumerate(ls["sols"]):
                Yg += [tuple(int(v) for v in U[j]) + (c + 1,) for j in layer]
            sols.append({"layer_nodes": ls["nodes"], "layer_dead": ls["dead"], "cls": t4[code_cert(Yg)],
                         "prop": propagation_np(U, 3, max_groups=81)})
        out["k62"][cid] = {"union_nodes": un["nodes"], "union_dead": un["dead"], "maxus": un["maxus"],
                           "sols": sols}
        print(f"k6m K6.2 {cid}: {out['k62'][cid]}, {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    for cid in ["n09k4-01", "n09k4-02", "n09k4-03"]:
        t0 = time.time()
        assert len(C[cid]) == 9 ** 5 - 9 ** 4
        ls = ec_np(C[cid], 4)
        assert len(ls["sols"]) == 8
        out["k63"][cid] = {"layer_nodes": ls["nodes"], "layer_dead": ls["dead"]}
        print(f"k6m K6.3 {cid}: {out['k63'][cid]}, {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    k6 = json.loads((OUT / "k6a.json").read_text())
    for p, un in enumerate(k6["union"]):
        for i, s in enumerate(un["split"]):
            U = [dec(e, 7) for j, e in enumerate(k6["cands"][p]) if s["mask"] >> j & 1]
            out["prop"][f"{k6['reps'][p]['id']}/{i}"] = propagation_np(U, 2)
    print(f"k6m K6.1 propagation: {sorted(set(map(str, out['prop'].values())))}", file=sys.stderr, flush=True)
    return out


# ---------------------------------------------------------------- steps k7a, k7b, k7n (t = 7)

def bliss_graph(C):
    """The graph of `nauty_graph` (words, (column, symbol) pairs, columns) for igraph/BLISS,
    which handles the sparse graphs of the (9, 9^5, 5) codes (59 049 words; dense nauty fails)."""
    import igraph
    n, N = len(C[0]), len(C)
    edges = [(i, N + 9 * j + v) for i, w in enumerate(C) for j, v in enumerate(w)]
    edges += [(N + 9 * j + v, N + 9 * n + j) for j in range(n) for v in range(9)]
    return igraph.Graph(n=N + 10 * n, edges=edges), [0] * N + [1] * (9 * n) + [2] * n, N


def code_cert_bliss(C):
    g, col, _ = bliss_graph(C)
    perm = g.canonical_permutation(color=col)
    h = g.permute_vertices(perm)
    pcol = [0] * len(col)
    for i, c in enumerate(col):
        pcol[perm[i]] = c
    key = repr((sorted(tuple(sorted(e)) for e in h.get_edgelist()), pcol))
    return hashlib.sha256(key.encode()).hexdigest()


def iso_bliss(A, B):
    """As `iso`, with the isomorphism from BLISS (igraph)."""
    n = len(A[0])
    ga, ca, N = bliss_graph(A)
    gb, cb, _ = bliss_graph(B)
    ok, m12, _ = ga.isomorphic_bliss(gb, return_mapping_12=True, color1=ca, color2=cb)
    assert ok, "not isomorphic"
    col = {j: m12[N + 9 * n + j] - N - 9 * n for j in range(n)}
    sigma = [None] * n
    for ja, jb in col.items():
        sigma[jb] = ja
    pi = [[None] * 9 for _ in range(n)]
    for ja in range(n):
        for v in range(9):
            jb, vb = divmod(m12[N + 9 * ja + v] - N, 9)
            assert jb == col[ja]
            pi[jb][v] = vb
    Bset = set(B)
    for a in A:
        assert tuple(pi[j][a[sigma[j]]] for j in range(n)) in Bset
    return sigma, pi


def iso_to_bliss(D, Yg):
    sigma, pi = iso_bliss(D, Yg)
    n = len(D[0])
    prefix = {y[:n - 1]: i for i, y in enumerate(Yg)}
    index = [prefix[tuple(pi[j][d[sigma[j]]] for j in range(n))[:n - 1]] for d in D]
    for d, i in zip(D, index):
        assert tuple(pi[j][d[sigma[j]]] for j in range(n)) == Yg[i]
    assert sorted(index) == list(range(len(Yg)))
    return {"sigma": sigma, "pi": pi, "index": index}


def sim_ec_np2(C, ec_records, admissible, sols, k_conf, start=None):
    """Independent re-run of a search-tree certificate (semantics of `ecRun`) on numpy boolean
    vectors: conflicts from the agreement matrix (agreement >= k_conf), hitters by comparing the
    columns. `sols` are index sets. For the large trees of t = 7 (10^5 vertices)."""
    import numpy as np
    N = len(C)
    sols = {tuple(sorted(s)) for s in sols}
    st = [(np.zeros(N, bool), np.ones(N, bool))]
    pos = steps = 0
    while st:
        S, A = st.pop(0)
        steps += 1
        if not A.any() and tuple(np.nonzero(S)[0].tolist()) in sols:
            continue
        P, us = ec_records[pos]
        pos += 1
        P = [tuple(p) for p in P]
        assert admissible(P)
        m = np.ones(N, bool)
        for j, v in P:
            m &= C[:, j] == v
        assert not (S & m).any()
        assert np.nonzero(A & m)[0].tolist() == sorted(us)
        new = []
        for u in us:
            S2 = S.copy()
            S2[u] = True
            new.append((S2, A & ~((C == C[u]).sum(1) >= k_conf)))
        st = new + st
    assert pos == len(ec_records)
    return steps


def chain_step(lo_ids, hi_ids, t, bliss=False):
    """One step (n, 9^t, d) -> (n + 1, 9^(t + 1), d) of the chain (d = n - t + 1), as k6b:
    candidates of each `lo` class (agreement <= t), the union search tree (patterns of t + 1
    columns missed by the class, conflict: agreement >= t + 1) and per solution the layer search
    tree (patterns of t columns, conflict: agreement >= t), the 8 layers, the colors, the class
    of the extension and an isomorphism. A class with exactly 9^(t + 1) - 9^t candidates is
    `forced` (the union is all of them; Lean proves this by counting), then the union tree is
    not exported, only its one solution. Classes and isomorphisms by nauty, or by BLISS
    (`bliss`; for the codes of t = 7 dense nauty runs for hours or fails)."""
    import time
    import numpy as np
    cert, isoT = (code_cert_bliss, iso_to_bliss) if bliss else (code_cert, iso_to)
    cl = classes()
    lo, hi, hicerts = [], [], []
    for cid in lo_ids:
        D, sha = words(cid, cl)
        D = sorted(D, key=enc)
        lo.append({"id": cid, "sha256_words": sha, "words": [enc(d) for d in D], "D": D})
    for cid in hi_ids:
        D, sha = words(cid, cl)
        D = sorted(D, key=enc)
        hi.append({"id": cid, "sha256_words": sha, "words": [enc(d) for d in D], "D": D})
        hicerts.append(cert(D))
    assert len(set(hicerts)) == len(hi)
    n = len(lo[0]["D"][0])
    need = 9 ** (t + 1) - 9 ** t
    cands, unions = [], []
    for c in lo:
        t0 = time.time()
        X = c["D"]
        P, _ = cand_levels_np(X, t)
        L = sorted((enc(tuple(int(v) for v in w)) for w in P), key=lambda e: skey(e, n))
        cands.append(L)
        if not L:
            unions.append({"forced": False, "records": [], "sols": [], "split": []})
            print(f"{c['id']}: no candidates", file=sys.stderr, flush=True)
            continue
        assert len(L) >= need
        C = np.array([dec(e, n) for e in L], dtype=np.int64)
        forced = len(L) == need
        if forced:
            recs, sl = [], [list(range(len(L)))]
        else:
            PX, NP = pat_ids(np.array(X, dtype=np.int64), t + 1)
            adm = np.ones(NP, bool)
            adm[PX.ravel()] = False
            recs, sl = ec_np_rec(C, t + 1, adm)
            assert all(len(s) == need for s in sl)
            hit = {tuple((j, x[j]) for j in T) for x in X for T in itertools.combinations(range(n), t + 1)}

            def okP(P, hit=hit):
                P = tuple(tuple(p) for p in P)
                return (len(P) == t + 1 and len({j for j, _ in P}) == t + 1
                        and all(j < n and v < 9 for j, v in P) and P not in hit)
            sim_ec_np2(C, recs, okP, sl, t + 1)
        sols = [sum(1 << i for i in s) for s in sl]
        split = []
        for m, s in zip(sols, sl):
            U = [L[i] for i in s]
            lrecs, lsl = ec_np_rec(C[s], t)
            assert len(lsl) == 8 and sorted(sum(lsl, [])) == list(range(len(U)))
            sim_ec_np2(C[s], lrecs,
                       lambda P: len(P) == t and len({j for j, _ in P}) == t and all(j < n and v < 9 for j, v in P),
                       lsl, t)
            layers = [sum(1 << i for i in x) for x in lsl]
            colors = [0] * len(U)
            for g, x in enumerate(lsl):
                for v in x:
                    colors[v] = g + 1
            Yg = [x + (0,) for x in X] + [dec(e, n) + (g,) for e, g in zip(U, colors)]
            r = hicerts.index(cert(Yg))
            split.append({"mask": m, "records": lrecs, "layers": layers, "colors": colors, "cls": r,
                          "iso": isoT(hi[r]["D"], Yg)})
        unions.append({"forced": forced, "records": recs, "sols": sols, "split": split})
        print(f"{c['id']}: {len(L)} candidates, forced {forced}, union records {len(recs)}, "
              f"solutions {len(sols)}, classes {[x['cls'] for x in split]}, layer records "
              f"{[len(x['records']) for x in split]}, {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    return {
        "encoding": "word w of length n as sum_j 9^j w_j; symbols s = a + 3b <-> a + b i; "
                    "candidate lists in the order of the depth-first search (digit 0 first)",
        "lo": [{k: v for k, v in c.items() if k != "D"} for c in lo],
        "hi": [{k: v for k, v in c.items() if k != "D"} for c in hi],
        "cands": cands,
        "union": unions,
    }


def k7a():
    """K7.2: (7, 9^3, 5) -> (8, 9^4, 5). `lo`: the six classes n07k3-01 … 06 (the classes of the
    hypothesis of t = 7), `hi`: the six classes n08k4-01 … 06; otherwise as `chain_step`."""
    out = chain_step([f"n07k3-{i:02d}" for i in range(1, 7)], [f"n08k4-{i:02d}" for i in range(1, 7)], 3,
                     bliss=True)
    return {"step": "k7a", **out}


def k7b():
    """K7.3: (8, 9^4, 5) -> (9, 9^5, 5). `lo`: n08k4-01 … 06, `hi`: n09k5-01 … 03."""
    out = chain_step([f"n08k4-{i:02d}" for i in range(1, 7)], [f"n09k5-{i:02d}" for i in range(1, 4)], 4,
                     bliss=True)
    return {"step": "k7b", **out}


def k7n():
    """Count step of t = 7: `t5`: the classes n09k5-01 … 03; `cands5[r]`: the words of length 9
    agreeing with every word of `t5[r]` in at most 5 coordinates, in the order of the
    depth-first search (472 392 = 9^6 - 9^5 words for n09k5-01, none for the other two)."""
    cl = classes()
    t5, cands5 = [], []
    for cid in [f"n09k5-{i:02d}" for i in range(1, 4)]:
        D, sha = words(cid, cl)
        D = sorted(D, key=enc)
        t5.append({"id": cid, "sha256_words": sha, "words": [enc(d) for d in D]})
        P, sizes = cand_levels_np(D, 5)
        L = sorted((enc(tuple(int(v) for v in w)) for w in P), key=lambda e: skey(e, 9))
        assert len(L) <= 9 ** 6 - 9 ** 5
        cands5.append(L)
        print(f"k7n {cid}: {len(L)} candidates, levels {sizes}", file=sys.stderr, flush=True)
    return {
        "step": "k7n",
        "encoding": "word w of length n as sum_j 9^j w_j; candidate lists in the order of the "
                    "depth-first search (digit 0 first)",
        "t5": t5,
        "cands5": cands5,
    }


def main(argv):
    sys.set_int_max_str_digits(1000000)
    steps = {"k4": k4, "k5": k5, "k6a": k6a, "k6b": k6b, "k6m": k6m, "k7a": k7a, "k7b": k7b,
             "k7n": k7n}
    if len(argv) != 1 or argv[0] not in steps:
        print(f"usage: export.py {{{','.join(steps)}}}")
        return 2
    OUT.mkdir(exist_ok=True)
    data = steps[argv[0]]()
    text = json.dumps(data, separators=(",", ":"), sort_keys=True) + "\n"
    (OUT / f"{argv[0]}.json").write_text(text)
    me = Path(__file__).read_bytes()
    man_path = OUT / "MANIFEST.json"
    man = json.loads(man_path.read_text()) if man_path.exists() else {}
    man[f"{argv[0]}.json"] = {
        "sha256": hashlib.sha256(text.encode()).hexdigest(),
        "command": f"python3 scripts/fernziel/lean_export/export.py {argv[0]}",
        "exporter_sha256": hashlib.sha256(me).hexdigest(),
        "inputs": "data/mds_q9 (classes.json, codes/*.txt.gz)",
    }
    man_path.write_text(json.dumps(man, indent=1, sort_keys=True) + "\n")
    print(f"export {argv[0]}: {len(text)} bytes, sha256 {man[f'{argv[0]}.json']['sha256']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
