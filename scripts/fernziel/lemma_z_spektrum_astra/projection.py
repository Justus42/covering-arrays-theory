"""Finite tests for common transversals, the third axis and density."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def drop(x, ij):
    return tuple(a for i, a in enumerate(x) if i not in ij)


def exact_profile(adj, weight, q):
    # Bit masks for connected components. Independent subsets include empty.
    unseen = set(adj)
    answer = [0]*(q+1)
    while unseen:
        stack = [unseen.pop()]
        comp = []
        while stack:
            v = stack.pop()
            comp.append(v)
            stack.extend(adj[v] & unseen)
            unseen.difference_update(adj[v])
        assert len(comp) <= 15
        full = (1 << len(comp))-1
        mask = [sum(1 << comp.index(w) for w in adj[v]) for v in comp]
        free = {}
        for a in range(full+1):
            if all(not (a >> i & 1 and a & mask[i]) for i in range(len(comp))):
                free[a] = sum(weight[v] for i, v in enumerate(comp) if a >> i & 1)

        @lru_cache(None)
        def opt(available, k):
            if k == 0:
                return 0
            return max(value+opt(available ^ a, k-1) for a, value in free.items()
                       if a & available == a)

        for k in range(1, q+1):
            answer[k] += opt(full, k)
    return answer


def unequal(q, S, j, G, m, g, scale, d):
    # k has the full alphabet, l has a singleton and its complement.
    k, l = G[:2]
    lam, L = F(3, 2), 2
    B = q**q
    boxes = defaultdict(list)
    for v, x in enumerate(S):
        boxes[drop(x, G+[j]), x[l] == 0].append(v)
    short = sum(x[l] == 0 for x in S)-B//q
    assert 0 <= short <= d
    for i in G:
        if i != l:
            assert sum(F(m[v,i]-1, m[v,i]) for v,x in enumerate(S) if x[l] == 0) == short
    counts = Counter()
    budget = Counter()
    for (_, tiny), block in boxes.items():
        rl = 1 if tiny else q-1
        K = {k: rl*q**(len(G)-2), l: q**(len(G)-1)}
        for a in (k, l):
            budget[a] += max(len(block)-K[a], 0)
        tally = Counter(sum(S[v][i] for i in G) % q for v in block)
        assert max(tally.values()) <= K[k]
        for v in block:
            w = F(tally[sum(S[v][i] for i in G) % q], K[k])
            for i in G:
                if not g[v,i]:
                    continue
                a = l if i == k else k
                if i == k and rl < L:
                    typ = 'short'
                elif len(block) <= lam*K[a]:
                    typ = 'low_k' if i == k else 'low_other'
                elif m[v,a] >= 2:
                    typ = 'partner'
                else:
                    typ = 'single'
                counts[typ] += w*g[v,i]
    assert max(budget.values()) <= d
    assert counts['short'] <= F(q*short*scale,2)
    assert counts['low_k'] <= lam*q*d*scale/(2*L)
    assert counts['low_other'] <= lam*(len(G)-1)*d*scale
    assert counts['single'] <= (q-1)*sum(budget.values())*scale/(lam-1)
    return counts


def marginals(q, S, d):
    # Exponentiate subadditivity after multiplication by d.
    # (product_{a,v} (q*d_av/d)^d_av) <= ((q-1)*B/d)^d.
    num = den = 1
    for i in range(2, q+2):
        pop = Counter(x[i] for x in S)
        for t in range(q):
            a = pop[t]-q**(q-1)
            assert a >= 0
            num *= (q*a)**a
            den *= d**a
    assert num*d**d <= den*((q-1)*q**q)**d


def control(q, path):
    S = sorted(tuple(map(int, row.split())) for row in (ROOT/path).read_text().splitlines())
    n, B = q+2, q**q
    d = len(S)-B
    scale = factorial(n)
    ids = range(len(S))
    h = Counter()
    for x in S:
        for i in range(n):
            for a in range(q):
                if a != x[i]:
                    h[x[:i]+(a,)+x[i+1:]] += 1
    assert all(not h[x] for x in S)
    D = sum(t-1 for t in h.values())
    R = comb(n, 2)*d
    cutoff = max(2, (q+1)//2)
    nonheavy = bad = 0
    tri = outside = joint = 0
    repeat = Counter()
    lb, ub, exact = ([0]*(q+1) for _ in range(3))
    isolated = total = weighted = 0
    density = rainbow = 0
    pieces = Counter()
    marginals(q, S, d)
    for j in range(n):
        axes = [i for i in range(n) if i != j]
        faces = {}
        m = {}
        g = {}
        degree = Counter()
        adj = {v: set() for v in ids}
        for i in axes:
            row = defaultdict(list)
            for v, x in enumerate(S):
                row[drop(x, (i,j))].append(v)
            assert len(row) == B
            faces[i] = list(row.values())
            for line in faces[i]:
                if len(line) < cutoff:
                    nonheavy += len(line)-1
                for v in line:
                    x = S[v]
                    degree[v] += len(line) >= cutoff
                    m[v,i] = len(line)
                    adj[v].update(w for w in line if w != v)
                    g[v,i] = sum(scale//h[x[:j]+(S[w][j],)+x[j+1:]]
                                 for w in line if w != v)
                    assert 2*g[v,i] <= scale*(m[v,i]-1)
                    assert all(S[w][j] != x[j] for w in line if w != v)
                ranked = sorted((g[v,i] for v in line), reverse=True)
                for k in range(1, q+1):
                    ub[k] += sum(ranked[:k])
        bad += sum(a for a in degree.values() if a >= 3)
        mass = {v: sum(g[v,i] for i in axes) for v in ids}
        assert max(mass.values()) <= (q-1)*scale
        total += sum(mass.values())
        clean = {v for v in ids if not adj[v]}
        assert len(clean) >= B-(2*n-3)*d
        assert all(not (adj[v] & clean) for v in ids)
        isolated += len(clean)
        label = sorted((sum(mass[v] for v in ids if S[v][j] == a)
                        for a in range(q)), reverse=True)
        for k in range(1,q+1):
            lb[k] += sum(label[:k])
        # Fill the heaviest label with all isolated points and use the other
        # labels for the remaining active points. This is one valid partition.
        parts = [{v for v in ids if v not in clean and S[v][j] == a} for a in range(q)]
        best = max(parts, key=lambda a: sum(mass[v] for v in a))
        best.update(clean)
        assert sum(map(len, parts)) == len(S)
        weighted += sum(len(a)*sum(mass[v] for v in a) for a in parts)
        if q == 3:
            exact = [x+y for x,y in zip(exact, exact_profile(adj, mass, q))]
        # Choose the maximizing companion separately for each ordered pair.
        for i in axes:
            score, k = max((sum(g[v,i] for v in ids if m[v,k] >= 2), k)
                           for k in axes if k != i)
            joint += score
            cubes = defaultdict(list)
            for v in ids:
                cubes[drop(S[v], (j,i,k))].append(v)
            for cube in cubes.values():
                good = [v for v in cube if m[v,i] >= cutoff and degree[v] <= 2]
                # All triangles in the three bipartite shadows of the good words.
                edge = {(S[v][i], S[v][k]): v for v in good}
                left = {(S[v][i], S[v][j]) for v in good}
                right = {(S[v][k], S[v][j]) for v in good}
                assert len(edge) == len(left) == len(right) == len(good)
                tri += len(good)
                for (a,b), v in edge.items():
                    for c in range(q):
                        if (a,c) in left and (b,c) in right and c != S[v][j]:
                            y = S[v][:j]+(c,)+S[v][j+1:]
                            assert h[y] >= 3
                            repeat[y,j] += 1
                            outside += 1
                both = sum(m[v,i] >= cutoff and m[v,k] >= cutoff for v in cube)
                I = len({S[v][k] for v in cube if m[v,i] >= cutoff})
                assert both*cutoff <= len(cube)*I
        # Two groups, full alphabets. Exact uniform random-permutation average
        # via the Hamming distance of pairs inside each box.
        for G in [axes[:2], axes[2:]]:
            pieces.update(unequal(q, S, j, G, m, g, scale, d))
            boxes = defaultdict(list)
            K = q**(len(G)-1)
            for v in ids:
                boxes[drop(S[v], G+[j])].append(v)
            for block in boxes.values():
                tally = Counter(sum(S[v][i] for i in G) % q for v in block)
                for v in block:
                    gv = sum(g[v,i] for i in G)
                    density += F(gv*len(block), q*K)
                    rainbow += F(gv*tally[sum(S[v][i] for i in G) % q], K)
                    if q == 3:
                        dist = Counter(sum(S[v][i] != S[w][i] for i in G) for w in block)
                        avg = sum(c*F(1+F((-1)**l,(q-1)**(l-1)), q)
                                  if l else c for l,c in dist.items())
                        assert avg >= F(len(block), q)-len(G)
    assert pieces["partner"] <= joint and sum(pieces.values()) <= total
    assert total == D*scale and nonheavy <= 2*R
    assert max(repeat.values(), default=0) <= 2
    assert outside <= 2*sum(t for t in h.values() if t >= 3)
    assert tri <= 4*R
    assert rainbow**2 <= q*R*scale*density
    assert weighted <= len(S)*ub[1] and weighted <= len(S)*scale*R
    for k in range(1,q+1):
        assert k*total <= q*lb[k] and lb[k] <= ub[k] <= min(total, k*R*scale)
        if q == 3:
            assert lb[k] <= exact[k] <= ub[k]
    print(f"projection q={q} N={len(S)} D={D} isolated={isolated} weighted={F(weighted,B*total)}")
    def ratios(values):
        return ','.join(str(F(x,total)) for x in values[1:])
    print(f"  labels={ratios(lb)} upper={ratios(ub)}")
    if q == 3:
        print(f"  exact={ratios(exact)}")
    print(f"  companion={F(joint,total)} cutoff={cutoff} light_oriented={nonheavy} bad={bad}")
    print(f"  words={tri} extra_triangles={outside} max_repeat={max(repeat.values(),default=0)}")
    print(f"  density={density/total} latin={rainbow/total}")
    print("  unequal " + " ".join(f"{key}={pieces[key]/F(total)}"
          for key in ["low_k", "low_other", "short", "partner", "single"]))


def positive_controls():
    # A full Latin square in one triple, two ordered choices with the same j.
    # Every external triangle occurs twice in the j-line accounting.
    for q in (3, 5, 7):
        words = {(a, b, (a+b) % q) for a,b in product(range(q), repeat=2)}
        pairs = [{drop(x, (i,)) for x in words} for i in range(3)]
        repeats = Counter()
        for i,k in ((1,2),(2,1)):
            for x in words:
                for t in range(q):
                    y = (t,x[1],x[2])
                    if y not in words and all(drop(y,(j,)) in pairs[j] for j in (0,i,k)):
                        repeats[y] += 1
        assert set(repeats.values()) == {2} and len(repeats) == q*q*(q-1)
        print(f"Latin q={q} extra_triangles={sum(repeats.values())} max_repeat=2")
    # Check the distance kernel with independent permutations on each axis.
    for r in (3, 4):
        for l in range(1,4):
            perms = list(permutations(range(r)))
            good = sum(sum(p[0]-p[1] for p in row) % r == 0
                       for row in product(perms, repeat=l))
            assert F(good, len(perms)**l) == F(1+F((-1)**l, (r-1)**(l-1)), r)
    print("Latin kernel r=3,4 distances=1,2,3 OK")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for args in [(3, "scripts/fernziel/lemma_z_kd/hint/q3_N33_S.txt"),
                 (4, "scripts/fernziel/konstruktiv464/out/best_fam2_d3n0_B43_344.txt"),
                 (5, "results/phase7/CA_4250_5_7_5.txt")]:
        control(*args)
    positive_controls()
