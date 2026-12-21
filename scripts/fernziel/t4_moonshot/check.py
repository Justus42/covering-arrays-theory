"""Finite certificates for the one-generator relaxation. Python 3, stdlib."""
from itertools import combinations
from collections import Counter


def profiles(q):
    edges = q * (q - 1) // 2
    sizes = [e for e in range(q + 1) if e not in (1, 2) and (edges-e) % 3 == 0]

    def visit(i, count, remaining, prefix):
        if not count * sizes[i] <= remaining <= count * sizes[-1]:
            return
        if i == len(sizes) - 1:
            yield prefix + (count,)
            return
        for n in range(count + 1):
            yield from visit(i+1, count-n, remaining-n*sizes[i], prefix+(n,))

    return sizes, list(visit(0, q-1, edges, ()))


def check():
    # Simultaneous rotation of two pentagons, a = 10 fixed.
    starters = [
        "348 016 047 23a 039 028 246 14a 459 279 05a 157 189 367 568 78a 69a",
        "012 134 046 236 247 035 169 489 178 258 45a 079 29a 08a 37a 567",
    ]
    vertices = range(11)
    all_edges = set(combinations(vertices, 2))
    triples, leaves, sizes = Counter(), Counter(), []
    for row in starters:
        for shift in range(5):
            rotate = [5*(x//5) + (x+shift) % 5 for x in range(10)] + [10]
            edges = Counter()
            for word in row.split():
                t = tuple(sorted(rotate[int(c, 16)] for c in word))
                triples[t] += 1
                edges.update(combinations(t, 2))
            if max(edges.values()) > 1:
                raise ValueError("pair repeated")
            leave = all_edges.difference(edges)
            degree = Counter(v for edge in leave for v in edge)
            if set(degree.values()) - {2}:
                raise ValueError("leave degree")
            leaves.update(leave)
            sizes.append(len(leave))
    if triples != Counter(combinations(vertices, 3)) or leaves != Counter(all_edges):
        raise ValueError("partition")
    print("C5 OK", len(triples), len(leaves), sizes)


if __name__ == "__main__":
    for q in (5, 7, 9, 11):
        print(q, *profiles(q))
    check()
