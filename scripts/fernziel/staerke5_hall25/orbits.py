#!/usr/bin/env python3
"""Bahnen von Lagen (V, {a, b}) unter einer Kollineationsgruppe (nur Standardbibliothek).

Die Gruppe ist durch erzeugende Permutationen der Punkte und Geraden gegeben.  Jede
Untergruppe der vollen Kollineationsgruppe liefert hoechstens feinere Bahnen; eine
Rechnung fuer je einen Vertreter jeder Bahn der Untergruppe deckt also alle Lagen ab.
"""


def compose(p, r):
    """(p o r)(x) = p[r[x]]."""
    return [p[x] for x in r]


def inverse(p):
    inv = [0] * len(p)
    for i, x in enumerate(p):
        inv[x] = i
    return inv


class Elt:
    __slots__ = ("pt", "ln")

    def __init__(self, pt, ln):
        self.pt, self.ln = pt, ln

    def __mul__(self, other):          # self o other
        return Elt(compose(self.pt, other.pt), compose(self.ln, other.ln))

    def inv(self):
        return Elt(inverse(self.pt), inverse(self.ln))

    def key(self):
        return tuple(self.pt)


def dual_elt(e):
    return Elt(e.ln, e.pt)


def orbit_transversal(x, gens, act):
    """Bahn von x und je ein Element, das x dorthin bringt.  act(e, x) -> Bild."""
    n = len(gens[0].pt)
    ident = Elt(list(range(n)), list(range(len(gens[0].ln))))
    T = {x: ident}
    queue = [x]
    for y in queue:
        for g in gens:
            z = act(g, y)
            if z not in T:
                T[z] = g * T[y]
                queue.append(z)
    return T


def schreier_gens(x, gens, act):
    """Schreier-Erzeuger des Stabilisators von x (erzeugen ihn exakt)."""
    T = orbit_transversal(x, gens, act)
    out, seen = [], set()
    for y, t in T.items():
        for g in gens:
            z = act(g, y)
            s = T[z].inv() * g * t
            k = s.key()
            if k not in seen and k != tuple(range(len(k))):
                seen.add(k)
                out.append(s)
            # Probe: s fixiert x
            assert act(s, x) == x
    return out, len(T)


def act_point(e, x):
    return e.pt[x]


def act_line(e, x):
    return e.ln[x]


def union_find_orbits(items, gens, act):
    """Bahnen einer endlichen Menge items (hashbar) unter gens; act(e, item) -> item."""
    parent = {it: it for it in items}

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for g in gens:
        for it in items:
            jt = act(g, it)
            assert jt in parent
            ra, rb = find(it), find(jt)
            if ra != rb:
                parent[max(ra, rb)] = min(ra, rb)
    orb = {}
    for it in items:
        orb.setdefault(find(it), []).append(it)
    return sorted(orb.values(), key=lambda o: min(o))

