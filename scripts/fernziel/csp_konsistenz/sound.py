#!/usr/bin/env python3
"""Soundness-Probe: Nach dem Fixpunkt muss jede Einschraenkung einer echten Loesung auf eine Menge
mit hoechstens k Variablen noch leben (eine echte Loesung ist eine Tabelle mit einer Zeile).
Aufruf: sound.py <instanz> <dump> <k>; zaehlt die echten Faerbungen selbst. Nur Standardbibliothek."""
import sys, itertools
from klassen import count_colorings


def main():
    inst, dump, k = sys.argv[1], sys.argv[2], int(sys.argv[3])
    lines = [l for l in open(inst) if not l.startswith("#")]
    n, d, m, g = map(int, lines[0].split())
    E = [tuple(map(int, l.split())) for l in lines[1:1 + m]]
    sols = count_colorings(n, E, d)
    alive = set()
    for l in open(dump):
        p = l.split()
        alive.add(tuple(tuple(map(int, x.split(":"))) for x in p[1:]))
    need = set()
    for s in sols:
        for size in range(k + 1):
            for U in itertools.combinations(range(n), size):
                need.add(tuple((u, s[u]) for u in U))
    miss = need - alive
    print("Soundness %s k=%d: %d echte Loesungen, %d Einschraenkungen, davon gestrichen: %d, ueberlebend gesamt %d -> %s"
          % (inst.split("/")[-1], k, len(sols), len(need), len(miss), len(alive), "ok" if not miss else "FEHLER"))
    sys.exit(1 if miss else 0)


if __name__ == "__main__":
    main()
