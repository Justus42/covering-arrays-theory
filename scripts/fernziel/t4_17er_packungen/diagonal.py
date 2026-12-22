"""Diagonalenregel (Schritt 1): In jeder Zerlegung von K_11 - C4(0123) liegen
die Diagonalen 02 und 13 in je einem Tripel. Gezaehlt wird, ob deren dritte
Punkte gleich sind. Erwartet: 5 040 (= Bahn Typ B) gleich, 10 080 (Typ A) verschieden.
Eingabe: p11.txt (Tripelnummern lexikographisch wie common.hpp)."""
import sys
from itertools import combinations
tr = list(combinations(range(11), 3))
same = diff = 0
for line in open(sys.argv[1]):
    T = [set(tr[int(i)]) for i in line.split()]
    a = [t - {0, 2} for t in T if {0, 2} <= t]
    b = [t - {1, 3} for t in T if {1, 3} <= t]
    assert len(a) == 1 and len(b) == 1
    same += a == b
    diff += a != b
print("Diagonalen 02, 13: gleicher dritter Punkt", same, "verschieden", diff)
