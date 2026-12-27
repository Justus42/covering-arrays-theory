#!/usr/bin/env python3
"""Isomorphietest ueber Markierungsklassen: zwei Spreizungen sind genau dann aequivalent (GL(4,7)),
wenn ihre Mengen kanonischer Markierungsformen (Fingerabdruecke) gleich sind; schon ein gemeinsamer
Fingerabdruck beweist Aequivalenz. Eingabe: marken_*.txt. Nur Standardbibliothek."""
import re, sys
fps = {}
for fn in sys.argv[1:]:
    txt = open(fn).read()
    name = txt.split(': ')[0]
    fps[name] = set(re.findall(r'fp ([0-9a-f]+)', txt))
names = list(fps)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        common = fps[a] & fps[b]
        print(f"{a} ~ {b}: {'AEQUIVALENT' if common else 'verschieden'} (gemeinsame Klassen {len(common)})")
