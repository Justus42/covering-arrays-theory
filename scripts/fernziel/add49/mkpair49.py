#!/usr/bin/env python3
"""Normalize a spread pair from z49/spreads49.txt or fable c9/c25 files."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "staerke5_z2"))
from z2lib import is_spread, normalize_pair, spread_from_set


def read_entries(path):
    out = []
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            if ":" not in line:
                continue
            head, tail = line.split(":", 1)
            toks = head.split()
            pid = toks[0]
            name = toks[1] if len(toks) > 1 else toks[0]
            out.append((pid, name, [int(x) for x in tail.split()]))
    return out


def main():
    p = int(sys.argv[1])
    path = sys.argv[2]
    ident = sys.argv[3]
    a = int(sys.argv[4])
    b = int(sys.argv[5])
    ext = "ext" in sys.argv[6:]
    g = next(gv for pid, name, gv in read_entries(path) if pid == ident or name == ident)
    comps = spread_from_set(g, p)
    assert is_spread(comps, p)
    rows = normalize_pair(comps, a, b, p)
    if ext:
        rows = [(b, [[0, 0], [0, 0]])] + rows
    print(p, len(rows))
    for j, M in rows:
        print(j, M[0][0], M[0][1], M[1][0], M[1][1])


if __name__ == "__main__":
    main()
