"""Zusatz zu (1) und (2), direkte Zählung mit mehrfach besetzten Geraden."""
import sys
from collections import Counter
from itertools import combinations, product
from math import comb

sys.dont_write_bytecode = True
from check import ROOT, fable


def project(row, free):
    return tuple(x for j, x in enumerate(row) if j not in free)


def test(path):
    rows = fable.read_array(ROOT / path)
    q = 4
    axes = range(q+2)
    B, N = q**q, len(rows)
    d = N-B
    assert len(set(rows)) == N
    pairs = Counter(fable.dist(a, b) for a, b in combinations(rows, 2))
    gap = B*(2*pairs[1] + 2*pairs[2] - (q-1)*N) - comb(q+1, 2)*N*d
    words = list(product(range(q), repeat=q))
    residual = 0
    hits = norm = size = 0
    for ij in combinations(axes, 2):
        m = Counter(project(row, ij) for row in rows)
        assert len(m) == B
        # B(1-P)g per Inklusion-Exklusion über nichtleere Richtungsmengen
        rem = Counter({x: -d for x in words})
        marks = []
        for j in range(1, q+1):
            for free in combinations(range(q), j):
                lines = {}
                for x in words:
                    lines.setdefault(project(x, free), []).append(x)
                for line in lines.values():
                    k = sum(m[x]-1 for x in line)
                    for x in line:
                        rem[x] += (-1)**(j+1)*k*(B//len(line))
                    if j == 1 and k >= 2:
                        marks.append((line, k))
        residual += sum(v*v for v in rem.values()) // B
        assert sum(v*v for v in rem.values()) == B*sum(rem[x]*(m[x]-1) for x in words)
        deg = Counter(x for line, k in marks for x in line)
        # Teilmenge mit mittlerer Überlappung höchstens 3
        kept = [(line, k) for line, k in marks if sum(deg[x] for x in line) <= 3*q]
        deg = Counter(x for line, k in kept for x in line)
        size += len(kept)
        norm += sum(t*t for t in deg.values())
        hits += sum(B*k-q*d for line, k in kept)
    assert 0 < residual <= 3*gap
    assert hits**2 <= B*residual*norm
    assert 0 < norm <= 3*q*size
    print(f"N={N} D1={2*pairs[1]} BG_corrected={gap} BZ={residual} kept={size} U={norm}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions erforderlich")
    for idx in (7, 8):
        test(fable.ARRAYS[idx])
