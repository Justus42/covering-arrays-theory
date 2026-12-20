"""Direkter Projektionstest und Zertifikat für das Minimum bei q = 5."""
from itertools import combinations, product

q = 5
Q = q ** (q - 2)
V = range(q)


def project(row, omitted):
    return tuple(x for j, x in enumerate(row) if j not in omitted)


def coverage(rows, width):
    assert len(rows) == len(set(rows))
    for pair in combinations(range(width), 2):
        assert len({project(x, pair) for x in rows}) == q ** (width - 2)


# Perfekter Ausgangsstreifen. Die letzte Spalte ist das Label.
base = [x + (sum(i * t for i, t in enumerate(x)) % q,)
        for x in product(V, repeat=q) if sum(x) % q == 0]
assert len(base) == q * Q
coverage(base, q + 1)
strip = []
for v in V:
    layer = [row[:-1] for row in base if row[-1] == v]
    assert len(layer) == Q
    center, *rest = layer
    neighbors = [center[:i] + ((center[i] + 1) % q,) + center[i+1:] for i in V]
    changed = rest + neighbors
    coverage(changed, q)
    strip.extend(row + (v,) for row in changed)
    bounds = []
    for a, b in combinations(V, 2):
        pairs = [(s, i) for s in (a, b) for i in V if i not in (a, b)]
        # Für jedes Original die Zahl der durch Nachbarn erreichbaren Tests.
        images = {p: {project(z, p) for z in neighbors} for p in pairs}
        foreign = max(sum(project(x, p) in images[p] for p in pairs) for x in rest)
        own = max(sum(project(z, p) == project(center, p) for p in pairs)
                  for z in neighbors)
        # Bei r weiteren Streichungen: B >= len(pairs)*(1+r) - own*(1+r) - foreign*r.
        assert len(pairs) >= own + foreign
        lower = len(pairs) - own
        witness = rest + [neighbors[a]]
        upper = sum(Q - len({project(x, p) for x in witness}) for p in pairs)
        assert lower == upper == 3
        bounds.append(lower)
    print(f"v={v} c={len(changed)-Q} Sternpaare={len(bounds)} min B={min(bounds)}")
coverage(strip, q + 1)
print(f"Streifen: {len(strip)} Zeilen, alle 15 Projektionen vollständig")
