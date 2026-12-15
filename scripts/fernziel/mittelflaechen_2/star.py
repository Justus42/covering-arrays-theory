"""Alle q Würfel durch F, komprimiert nach dem Typ der Zusatzschicht."""
from collections import Counter
from fractions import Fraction


def run(s):
    q = s**3
    L = s*s+1
    D = Counter()
    load = Counter()
    max_line = max_light = 0
    F = {(a, a, 0) for a in range(q)}
    # (Anzahl, S im Würfel, erwartete volle Querfläche)
    cols = [0] + list(range(s+1, 2*s))
    clean = F | {(t % s, cols[(t//s) % s], t) for t in range(1, q)}
    types = [(q-2*s*s, clean, None)]
    for u in (0, 1):
        for b in (range(s) if u == 0 else cols):
            extra = {(b, (b+t) % q, t) if u == 0 else ((b+t) % q, b, t)
                     for t in range(q)}
            types.append((s, F | extra, (u, b)))
    for mult, pts, target in types:
        full = []
        for u in range(3):
            layers = Counter(p[u] for p in pts)
            assert len(layers) == q
            lines = Counter(p[:u]+p[u+1:] for p in pts)
            max_line = max(max_line, max(lines.values()))
            for b, m in layers.items():
                if m == q:
                    full.append((u, b))
                    for v in range(3):
                        if v != u:
                            assert len({p[v] for p in pts if p[u] == b}) == q
                    if u != 2:
                        D[u, b] += mult
                else:
                    assert m <= L
                    max_light = max(max_light, m)
                    if u != 2:
                        load[u, b] += mult*(m-1)
        assert set(full) == ({(2, 0), target} if target else {(2, 0)})
    price = sum(Fraction(v, 1+D[g]) for g, v in load.items())
    inv = q-s+Fraction(s, s+1)
    expected = (q-2*s*s)*2*Fraction(q-1, s+1) + 2*s*(s*inv-(s-1)-Fraction(1, s+1))
    assert price == expected and sum(D.values()) == 2*s*s
    assert (max_light, max_line) == (L, s)
    print(s, q, max_light, max_line, sum(D.values()), price, price/(q*L))


if __name__ == "__main__":
    for size in (3, 4, 5, 8, 12):
        run(size)
