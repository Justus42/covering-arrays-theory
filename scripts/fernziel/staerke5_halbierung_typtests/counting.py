"""Zählungen für den Schluss reiner Halbierungssysteme (Dot §4, §5.2), je Typ gleich:
Eckenzählung DA12, Typklassen der 20 Normdreiermengen, Schubfach '≥17', '≥19', '≤33<49'."""
from itertools import combinations, product
from math import comb
# DA12: zwölf Sterne eines Typs, jeder andere Punkt liegt in mindestens einem der zwei Träger.
m = min(comb(x, 2) + comb(11 - x, 2) for x in range(12))
corners = 12 * m; tri = comb(12, 3); pairs = comb(12, 2)
assert m == 25 and corners == 300 and tri == 220 and pairs == 66
assert all(comb(t, 2) >= t - 1 for t in range(4))
contrib = corners - tri
assert contrib == 80 > pairs
print('DA12 je Typ: gute Eckenpaare je Stern >=', m, 'gesamt >=', corners, 'Dreiecke', tri,
      'Paarbeitraege >=', contrib, '> Paare', pairs)
# Kleinster Fall mit erzwungenem Doppelbeitrag: n Sterne eines Typs
for n in range(3, 13):
    mm = min(comb(x, 2) + comb(n - 1 - x, 2) for x in range(n))
    if n * mm - comb(n, 3) > comb(n, 2):
        print('kleinste Sternzahl mit erzwungenem Paar (Eckenzaehlung):', n); break
# Typklassen: 3-Teilmengen von F7*, Rotation (Normskalierung) und Komplement (Traegertausch)
def rot(s, d): return frozenset(x * d % 7 for x in s)
def comp(s): return frozenset(set(range(1, 7)) - set(s))
cls = {}
for s in map(frozenset, combinations(range(1, 7), 3)):
    key = min(tuple(sorted(t)) for d in range(1, 7) for t in (rot(s, d), rot(comp(s), d)))
    cls.setdefault(key, []).append(tuple(sorted(s)))
print('Typklassen:', {k: len(v) for k, v in sorted(cls.items())})
assert sorted(len(v) for v in cls.values()) == [2, 6, 12]
# Schubfach
assert -(-49 // 3) == 17
assert (49 - 11) - (49 - 11) // 2 == 19
print('49 Sterne, 3 Typen: ein Typ >= 17; Dickson <= 11 => ein anderer Typ >= 19; alle Typen <= 11 => <= 33 < 49')
# Brute force: keine Verteilung (d, s, t) mit d+s+t=49 und allen <= 11
assert not [v for v in product(range(50), repeat=3) if sum(v) == 49 and max(v) <= 11]
assert all(max(v) >= 17 for v in product(range(50), repeat=3) if sum(v) == 49)
assert all(max(v[1:]) >= 19 for v in product(range(50), repeat=3) if sum(v) == 49 and v[0] <= 11)
print('Schubfach brute force: ok')
