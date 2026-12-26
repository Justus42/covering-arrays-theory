"""Schreibt die Nebenklassen-Tabelle einer Spreizung fuer arcz2.c.
Aufruf: python3 mktab.py p fable <datei> <id>   (Fable-Format, Ordnung 9/25)
        python3 mktab.py 7 <name>                (Spreizungen der Ordnung 49 aus spreads49.py)"""
import sys
sys.path.insert(0, __import__('os').path.dirname(__file__) or '.')
from z2lib import *
p = int(sys.argv[1])
if sys.argv[2] == 'fable':
    g = dict(read_fable(sys.argv[3]))[sys.argv[4]]
    comps = spread_from_set(g, p)
else:
    import spreads49
    comps = spreads49.get(sys.argv[2])
assert is_spread(comps, p), 'keine Spreizung'
maps = coset_maps(comps, p)
print(p)
for m in maps:
    print(' '.join(map(str, m)))
