#!/usr/bin/env python3
"""Zweitpruefung zu LUECKEN.csv (getrennt geschrieben von luecken.py).

Aufruf:  python3 scripts/fernziel/luecken/pruefe_luecken.py <ca-tools> <LUECKEN.csv> [<BODEN_ABGLEICH.csv>]

Prueft je Zeile: Boden (eigene Bereichssuche in lower_bounds.csv, eigener Wert, A3), Obergrenze
(lineare Suche in ca_frame.csv), abstand, rel_abstand, familie, commit. Prueft die Auswahl: je Familie
die 50 kleinsten Abstaende neu ermittelt (heapq ueber alle Zellen) und mit der Datei verglichen.
Nebenbei: Obergrenze nach Colbourn-Regel aus ca_table.csv (tier CITED/VERIFIED, kleinstes N mit k' >= k),
um Zellen zu zeigen, an denen die Frame-Stufe (abgeleitete Groesse) kleiner ist.
Exit 0 nur ohne Fehler.
"""
import csv
import heapq
import subprocess
import sys
from fractions import Fraction

A3 = {(4, 6, 4): 285, (5, 7, 5): 3372, (6, 8, 6): 49410}


def main():
    ct, path = sys.argv[1], sys.argv[2]
    own_path = sys.argv[3] if len(sys.argv) > 3 else "docs/fernziel/boden/BODEN_ABGLEICH.csv"
    commit = subprocess.run(["git", "-C", ct, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    ranges = {}
    for r in csv.DictReader(open(ct + "/table/lower_bounds.csv", encoding="utf-8")):
        ranges.setdefault((int(r["t"]), int(r["v"])), []).append((int(r["k_min"]), int(r["k_max"]), int(r["bound"])))
    frame = {}
    for r in csv.DictReader(open(ct + "/table/ca_frame.csv", encoding="utf-8")):
        frame.setdefault((int(r["t"]), int(r["v"])), []).append((int(r["k"]), int(r["N"])))
    rowbest = {}
    for r in csv.DictReader(open(ct + "/table/ca_table.csv", encoding="utf-8")):
        if r["tier"] in ("CITED", "VERIFIED"):
            rowbest.setdefault((int(r["t"]), int(r["v"])), []).append((int(r["k"]), int(r["N"])))
    own = {}
    for r in csv.DictReader(open(own_path, encoding="utf-8")):
        own[(int(r["t"]), int(r["k"]), int(r["v"]))] = int(r["eigener_wert"])
    for key, val in A3.items():
        own[key] = max(val, own.get(key, 0))

    def lb(t, k, v):
        hits = [b for (a, z, b) in ranges[(t, v)] if a <= k <= z]
        assert len(hits) == 1, (t, k, v, hits)
        return max(hits[0], own.get((t, k, v), 0))

    def ob(t, k, v, src=frame):
        return min(n for kk, n in src[(t, v)] if kk >= k)

    def fam(t, k, v):
        f = [n for n, c in (("t=2", t == 2), ("t=3", t == 3), ("k=t+2", k == t + 2), ("t=v-1", t == v - 1)) if c]
        return f or ["uebrige"]

    err = []
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    for r in rows:
        t, k, v = int(r["t"]), int(r["k"]), int(r["v"])
        b, o = lb(t, k, v), ob(t, k, v)
        if int(r["boden"]) != b:
            err.append(("boden", t, k, v, r["boden"], b))
        if int(r["obergrenze"]) != o:
            err.append(("ob", t, k, v, r["obergrenze"], o))
        if int(r["abstand"]) != o - b or o - b <= 0:
            err.append(("abstand", t, k, v, r["abstand"], o - b))
        rel = "inf" if b == v ** t else "%.6f" % float(Fraction(o - b, b - v ** t))
        if r["rel_abstand"] != rel:
            err.append(("rel", t, k, v, r["rel_abstand"], rel))
        if r["familie"] != ";".join(fam(t, k, v)):
            err.append(("familie", t, k, v, r["familie"]))
        if r["ca_tools_commit"] != commit:
            err.append(("commit", t, k, v))

    # Auswahl neu: je Familie die 50 kleinsten (abstand, rel, t, v, k) ueber alle Zellen
    heaps = {f: [] for f in ("t=2", "t=3", "k=t+2", "t=v-1", "uebrige")}
    big = Fraction(10 ** 18)
    for (t, v), lst in ranges.items():
        fr = sorted(frame[(t, v)])
        kmax = fr[-1][0]
        for (a, z, bnd) in lst:
            for k in range(a, min(z, kmax) + 1):
                b = max(bnd, own.get((t, k, v), 0))
                # Minimum ueber kk >= k: Suffix-Minima je (t, v) einmal vorberechnen, dann binaere Suche
                key = (t, v)
                if key not in suffix_cache:
                    s, m = [], None
                    for kk, n in reversed(fr):
                        m = n if m is None else min(m, n)
                        s.append((kk, m))
                    suffix_cache[key] = list(reversed(s))
                s = suffix_cache[key]
                lo, hi = 0, len(s) - 1
                while lo < hi:
                    mid = (lo + hi) // 2
                    if s[mid][0] >= k:
                        hi = mid
                    else:
                        lo = mid + 1
                o_ = s[lo][1]
                if o_ <= b:
                    continue
                g = o_ - b
                rel = Fraction(g, b - v ** t) if b > v ** t else big
                item = (-g, -rel, -t, -v, -k)
                for f in fam(t, k, v):
                    h = heaps[f]
                    if len(h) < 50:
                        heapq.heappush(h, item)
                    elif item > h[0]:
                        heapq.heapreplace(h, item)
    want = set()
    for f, h in heaps.items():
        for (g, rel, t, v, k) in h:
            want.add((-t, -k, -v))
    have = {(int(r["t"]), int(r["k"]), int(r["v"])) for r in rows}
    if want != have:
        err.append(("auswahl", sorted(want - have)[:10], sorted(have - want)[:10]))

    # Colbourn-Regel gegen Frame an den Zeilen der Datei
    diff = []
    for r in rows:
        t, k, v = int(r["t"]), int(r["k"]), int(r["v"])
        cb = ob(t, k, v, rowbest)
        if cb != int(r["obergrenze"]):
            diff.append((t, k, v, int(r["obergrenze"]), cb))
    for c in [(4, 6, 4), (5, 7, 5), (3, 7, 3), (2, 8, 4), (4, 6, 3)]:
        print("Kontrollzelle %s: boden %d, ob(frame) %d, ob(Colbourn-Regel ca_table) %d"
              % (c, lb(*c), ob(*c), ob(*c, src=rowbest)))
    print("Zeilen: %d; Frame-Stufe kleiner als Colbourn-Regel an %d Zeilen: %s" % (len(rows), len(diff), diff[:12]))
    print("Fehler: %d %s" % (len(err), err[:10]))
    sys.exit(1 if err else 0)


suffix_cache = {}

if __name__ == "__main__":
    main()
