#!/usr/bin/env python3
"""Fuehrt die Teilausgaben von quot7 (Modi lokal6, lokal7, rang7) zusammen.

Zeilen je Raum (L6 ..., L7 ..., R7 ...) werden nach dem Index e sortiert ausgegeben, die
Teilsummen der Prozesse verworfen und eine Gesamtsumme neu berechnet.  Die Ausgabe haengt damit
nicht von der Zahl der Prozesse ab.  Eine ABBRUCH-Zeile in einer Teilausgabe beendet mit Fehler.
"""
import re
import sys


def main():
    rows = []
    for fn in sys.argv[1:]:
        with open(fn) as f:
            for line in f:
                line = line.rstrip("\n")
                if line.startswith("ABBRUCH"):
                    print(line)
                    sys.exit(2)
                m = re.match(r"(L6|L7|R7) k=(\d+) e=(\d+) ", line)
                if m:
                    rows.append((m.group(1), int(m.group(2)), int(m.group(3)), line))
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    seen = set()
    for r in rows:
        if (r[0], r[1], r[2]) in seen:
            print("doppelter Eintrag", r[3])
            sys.exit(2)
        seen.add((r[0], r[1], r[2]))
        print(r[3])
    kinds = sorted({(r[0], r[1]) for r in rows})
    for kind, k in kinds:
        sel = [r[3] for r in rows if r[0] == kind and r[1] == k]
        fall = sum(1 for s in sel if " faellt " in s)
        rest = len(sel) - fall
        extra = ""
        if kind == "R7":
            orbit = sum(int(re.search(r" Bahn (\d+) ", s).group(1)) for s in sel)
            perm = [int(re.search(r"\|P\|=(\d+)", s).group(1)) for s in sel]
            extra = f", Geraden (mit Bahnlaenge) {orbit}, |P| {min(perm)}..{max(perm)}"
        label = {"L6": "Stufe 1, Rang 6 (Punkte)", "L7": "Stufe 1/2, Rang 7 (Geraden)", "R7": "exakter G-Fixpunkt, Rang 7 (Geraden)"}[kind]
        print(f"Summe {label}, Anker {k}: Vertreter {len(sel)}{extra}; Anker faellt {fall}, nicht gefallen {rest}")


if __name__ == "__main__":
    main()
