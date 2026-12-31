"""Zählungen zu STAERKE5_ANDRE_LUECKE_OPUS.md (ohne Geometrie, nur Kombinatorik):
1. Typklassen der Normmengen (|U| = 2 niedrig, |U| = 3 halbiert) unter Normrotation/Trägertausch.
2. Trägergrößen: beide Träger zusammen überdecken alle 50 Komponenten (34+18-2, 26+26-2).
3. DA12 typfrei: zwölf beliebige André-Sterne erzwingen ein gegenseitig gutes Paar mit zwei
   gemeinsamen guten Nachbarn in der Menge (Eckenzählung braucht nur die Zweiträgerüberdeckung).
4. Resttafel über s = Zahl niedriger Sterne: Route A (h = 49 - s >= 12 halbierte Sterne, DA12 auf
   zwölf halbierten Sternen + DL für alle halbierten Typtripel) und Route B (MIX31, s >= 31).
5. Kombinationen: 3 Typen, geordnete Tripel (Anker b, Anker a, Drittstern i) bis Ankertausch."""
from itertools import combinations, product
from math import comb
F7 = range(1, 7)
def rot(s, d): return frozenset(x * d % 7 for x in s)
def comp(s): return frozenset(set(F7) - set(s))
# 1. Typklassen
for k in (2, 3):
    cls = {}
    for s in map(frozenset, combinations(F7, k)):
        orb = {rot(s, d) for d in F7}
        if k == 3:  # bei |U| = 3 tauscht der Trägertausch U und Komplement (gleiche Größe)
            orb |= {rot(comp(s), d) for d in F7}
        key = min(tuple(sorted(t)) for t in orb)
        cls.setdefault(key, set()).add(tuple(sorted(s)))
    print(f'|U| = {k}: Typklassen', {key: len(v) for key, v in sorted(cls.items())})
    assert len(cls) == 3
# Quotientenklassen der Zweiermengen: Verhältnis 2/4, 3/5, 6
ratios = {tuple(sorted(s)): min(s[1] * pow(s[0], -1, 7) % 7, s[0] * pow(s[1], -1, 7) % 7) for s in combinations(F7, 2)}
assert ratios[(1, 2)] == 2 and ratios[(1, 3)] == 3 and ratios[(3, 4)] == 6
# 2. Träger: 2 gemeinsame Achsen, je Normklasse 8 Komponenten
for name, u in (('niedrig', 2), ('halbiert', 3)):
    big, small = 2 + 8 * (6 - u), 2 + 8 * u
    assert big + small - 2 == 50
    print(f'{name}: Träger {big} und {small} Komponenten, gemeinsam 2 Achsen, Überdeckung 50')
# niedrig-niedrig gegenseitig dominant: >= 47 - 16 - 16 = 15 gemeinsame gute Nachbarn
assert 47 - 16 - 16 == 15
# 3. DA12 typfrei
m = min(comb(x, 2) + comb(11 - x, 2) for x in range(12))
assert m == 25 and 12 * m - comb(12, 3) == 80 > comb(12, 2) == 66
assert all(comb(t, 2) >= t - 1 for t in range(4))
for n in range(3, 13):
    mm = min(comb(x, 2) + comb(n - 1 - x, 2) for x in range(n))
    if n * mm - comb(n, 3) > comb(n, 2):
        break
assert n == 12
print('DA12 typfrei: je Stern >= 25 gute Eckenpaare, 300 - 220 = 80 > 66 Paare; kleinste Sternzahl', n)
# CAP-Fall (gemeinsame Achsen): Summe der vier Trägerwahlen >= 46 + 4 = 50 > 48 = 4*12
assert 46 + 4 > 4 * 12
# 4. Resttafel
rows = []
for s in range(50):
    h = 49 - s
    routeA = h >= 12
    routeB = s >= 31
    rows.append((s, h, routeA, routeB))
    assert routeA or routeB
print('Resttafel: Route A (h >= 12) deckt s = 0..37, Route B (MIX31) s = 31..49; Lücke: keine')
assert [r[0] for r in rows if r[2]] == list(range(38)) and [r[0] for r in rows if r[3]] == list(range(31, 50))
# alter Stand: homogenes DL braucht zwölf Sterne eines Typs; bei h <= 33 sind (11, 11, 11) usw. möglich
assert all(max(v) >= 12 for v in product(range(50), repeat=3) if sum(v) >= 34)
assert any(max(v) <= 11 for v in product(range(50), repeat=3) if sum(v) == 33)
print('nur homogene DL-Tests: erst ab h >= 34 (s <= 15) erzwungen; 16 <= s <= 30 braucht gemischte Tripel')
# 5. Kombinationen
T = (0, 1, 2)
ordered = list(product(T, repeat=3))
unordered = {(min(a, b), max(a, b), c) for a, b, c in ordered}
assert len(ordered) == 27 and len(unordered) == 18
homo = {(t, t, t) for t in T}
print('Typtripel bis Ankertausch:', len(unordered), 'davon homogen', len(homo), 'neu', len(unordered - homo))
