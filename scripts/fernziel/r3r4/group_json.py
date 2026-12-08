#!/usr/bin/env python3
"""Schreibt eine Gruppenfaerbung aus einer FOUND-Zeile von groupsearch als JSON (Multiplikationstafel, S, H).
Aufruf: group_json.py groups60.txt "FOUND ...zeile..." > datei.json
"""
import json
import re
import sys


def load(path, n0, i0):
    with open(path) as f:
        lines = iter(f.read().split("\n"))
    for line in lines:
        if not line.startswith("G "):
            continue
        p = line.split()
        n, i = int(p[1]), int(p[2])
        if (n, i) != (n0, i0):
            continue
        name = line.split(None, 5)[5] if len(p) > 5 else "?"
        mult = [[int(x) for x in next(lines).split()] for _ in range(n)]
        return name, mult
    raise SystemExit("Gruppe nicht gefunden")


def main():
    path, found = sys.argv[1], sys.argv[2]
    m = re.search(r"SmallGroup\((\d+),(\d+)\).*S=([\d,]+) H=([\d,]+)", found)
    n, i = int(m.group(1)), int(m.group(2))
    S = [int(x) for x in m.group(3).split(",")]
    H = [int(x) for x in m.group(4).split(",")]
    name, mult = load(path, n, i)
    assert S[0] == 0
    print(json.dumps({"name": "SmallGroup(%d,%d) %s" % (n, i, name), "n": n, "one": 0, "S": S[1:], "H": H, "mult": mult}))


if __name__ == "__main__":
    main()
