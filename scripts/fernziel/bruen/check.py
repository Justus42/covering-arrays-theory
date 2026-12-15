"""Direktzählung in L, Standardbibliothek. Indizes ab 0."""
from ast import literal_eval
from collections import Counter, defaultdict
from fractions import Fraction as R
from functools import reduce
from itertools import combinations, product
from operator import xor
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "global/roh"


def examples(q):
    if q == 4:
        raw = (RAW / "kegelopt_q4_c4_einheit.txt").read_text()
        basis = literal_eval(next(l[2:] for l in raw.splitlines() if l.startswith("B ")))
        # GF(4), X² = X + 1
        mul = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
        yield "Baer", {complete(tuple(mul[a][v] for v in x))
                       for x in basis for a in range(q)}
    else:
        for path in sorted(RAW.glob("T_q5_s292*.txt")):
            yield path.stem, {tuple(map(int, l.split())) for l in path.read_text().splitlines()}


def complete(x):
    return x + (reduce(xor, x) if q == 4 else -sum(x) % q,)


def key(x, t):
    return tuple(a for i, a in enumerate(x) if i not in t)


def inspect(label, T, h):
    assert T <= L
    s = len(T) - b
    counts = {t: Counter(key(x, t) for x in T) for t in types}
    assert all(len(c) == b and sum(c.values()) == b+s for c in counts.values())
    hist = Counter(u for c in counts.values() for u in c.values())
    E = len(types)*s
    pi = sum(u*(u-1)*k for u, k in hist.items())
    essential = sum(any(counts[t][key(x, t)] == 1 for t in types) for x in T)
    heavy = {}
    for t, c in counts.items():
        heavy[t] = {k: u-1 for k, u in c.items() if u > h}
    H = sum(map(sum, (d.values() for d in heavy.values())))
    need = Counter()
    for t, a in heavy.items():
        for v, d in heavy.items():
            block = set(t+v)
            if len(block) != 3:
                continue
            def project(k, pair):
                return tuple(y for y, i in zip(k, (i for i in range(q+1) if i not in pair))
                             if i not in block)
            partners = {project(k, v) for k in d}
            need[v] += sum(w for k, w in a.items() if project(k, t) not in partners)
    M = max((R(need[t], 2*(s-sum(heavy[t].values()))) for t in types
             if s > sum(heavy[t].values())), default=0)
    p = 1-R(sum(need.values()), 2*(q-1)*H) if H else "-"
    print(label, "s", s, "essential", essential, "/", len(T), "hist", sorted(hist.items()),
          "mean", R(pi, E), "h", h, "phi", R(H, E), "M", M, "p", p)
    return M, p, essential


def plant(T):
    pairs = list(combinations(range(2, q+1), 2))[:q]
    lines = defaultdict(set)
    for x in L:
        for t in types:
            lines[t, key(x, t)].add(x)
    F = lines[(0, 1), (0,)*(q-1)]
    D = set()
    for x, t in zip(sorted(F), pairs):
        D.update(lines[t, key(x, t)] - {x})
    U = (T-D) | F
    lost = 0
    for _, line in sorted(lines.items()):
        if not U & line:
            U.add(min(line-D))
            lost += 1
    counts = Counter((t, key(x, t)) for x in U for t in types)
    for x in sorted(U):
        if all(counts[t, key(x, t)] > 1 for t in types):
            U.remove(x)
            counts.subtract((t, key(x, t)) for t in types)
    assert F <= U and not U & D
    print("plant removed", len(D & T), "repairs", lost)
    return U


for q in (4, 5):
    types = list(combinations(range(q+1), 2))
    b = q**(q-1)
    L = {complete(x) for x in product(range(q), repeat=q)}
    print("q", q)
    for label, T in examples(q):
        assert len(T)-b == {4: 24, 5: 292}[q]
        inspect(label, T, 2)
        if q == 5:
            U = plant(T)
            assert inspect("plant", U, 2)[2] == len(U)
        A = {x for x in L if x[0] == 0 and x[1] < 2}
        inspect(label+"+A", T | A, q-1)
    if q == 5:
        cross = {x for x in L if x[0] == 0 or sum(i*a for i, a in enumerate(x)) % q == 0}
        M, p, ess = inspect("cross", cross, 2)
        assert ess == len(cross) and M == R(q, 2) and p == 1-R(q, q*(q-1)+2)
    # Exakte Mittelung des Verlusts pro Tripel für v=03, t=3j.
    for label, T in examples(q):
        h = q-1
        v = (0, 3)
        counts = Counter(key(x, v) for x in T)
        loss = Counter()
        for j in range(4, q+1):
            block = (0, 3, j)
            bad = {key(x, block) for x in T if counts[key(x, v)] >= h}
            for x in L:
                if key(x, block) in bad:
                    loss[x[:3]] += 1
        rate = R(sum(loss.values()), len(L)*(q-3))
        bound = R(q*(len(T)-b), b*(h-1))
        assert rate <= bound
        m = min(q*q, ((len(T)-b)*q*q+b-1)//b)
        best = [min(((i, j, k) for i in range(q)), key=lambda x: loss[x])
                for j, k in product(range(q), repeat=2)]
        patterns = sorted(best, key=lambda x: loss[x])[:m]
        U = T | {x for x in L if x[:3] in patterns}
        M, p, _ = inspect(label+"+triples", U, h)
        a = m*b//(q*q)
        lower = (q-3)*(1-rate)*R((q-1)*a, 2*q*(len(T)-b+a))
        assert M >= lower
        print("m", m, "loss", rate, "bound", bound, "lower_M", lower)
