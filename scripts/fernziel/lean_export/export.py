#!/usr/bin/env python3
"""Export of the chain certificates for the Lean project combinatorics-lean/mds-q9.

Building plan: docs/fernziel/LEAN_MDS_Q9_BAUPLAN_OPUS.md §6.2. Usage:

    python3 export.py k4          # writes out/k4.json and out/MANIFEST.json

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

Every number in the output is checked again here (agreements, colors, iso); the Lean kernel
checks them independently. Deterministic: same input, same bytes.
"""
import gzip
import hashlib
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


def main(argv):
    steps = {"k4": k4}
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
