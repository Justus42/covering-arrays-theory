"""Schreibt die Ebenen-Tabellen fuer die Bogensuche in ein Verzeichnis."""
import sys
from planes import ovoidal, opoly, write_table

out = sys.argv[1]
for q in [3, 4, 5, 7, 8, 9, 11, 13]:
    write_table(ovoidal(q), f"{out}/miq{q}.txt")
for e in [4, 6]:
    write_table(ovoidal(8, opoly(8, e)), f"{out}/ovo8_x{e}.txt")
