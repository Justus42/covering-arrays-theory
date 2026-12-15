#!/usr/bin/env python3
"""Fasst die sa.c-Ausgaben eines Laufverzeichnisses zusammen (Markdown-Tabelle).
Aufruf: tabelle.py roh/lauf1   (liest <inst>_m<m>_s<seed>.txt)
Je Instanz: bestes N2/m ueber alle m und Seeds, das zugehoerige m, die Werte je m
(Maximum ueber Seeds), und die Vergleichswerte rq - r^2/4 (Satz M, r gerade),
(r-1)q - (r-1)^2/4 + 1 (Satz M', r ungerade), r(q+r-2)/2 und q*C(r,2).
"""
import glob
import os
import re
import sys
from collections import defaultdict


def main():
    d = sys.argv[1]
    werte = defaultdict(dict)
    keine = defaultdict(list)
    for f in sorted(glob.glob(os.path.join(d, '*_m*_s*.txt'))):
        n = os.path.basename(f)[:-4]
        m = re.match(r'(.*)_m(\d+)_s(\d+)$', n)
        inst, mm = m.group(1), int(m.group(2))
        z = open(f).read().split('\n')
        if len(z) < 2 or 'N2/m=' not in z[1]:
            keine[inst].append(mm)
            continue
        x = float(re.search(r'N2/m=([\d.]+)', z[1]).group(1))
        unb = int(re.search(r'unbedeckt=(\d+)', z[1]).group(1))
        if unb:
            keine[inst].append(mm)
            continue
        werte[inst][mm] = max(werte[inst].get(mm, 0), x)
    print("| Instanz | `q` | `r` | bestes `N_{≥2}/e` | bei `m` | je `m` (max über Seeds) | Satz M / M′ | `r(q+r−2)/2` | `q·C(r,2)` |")
    print("|---|---|---|---|---|---|---|---|---|")
    for inst in sorted(set(werte) | set(keine)):
        q = int(re.search(r'_q(\d+)', inst).group(1))
        r = int(re.search(r'_r(\d+)', inst).group(1))
        w = werte.get(inst, {})
        if w:
            mb = max(w, key=w.get)
            best, bm = f"{w[mb]:.2f}", str(mb)
        else:
            best, bm = "–", "–"
        je = ", ".join(f"{m}: {w[m]:.2f}" for m in sorted(w))
        if keine.get(inst):
            je += "; ohne Überdeckung: m = " + ", ".join(map(str, sorted(set(keine[inst]))))
        sm = r * q - r * r / 4 if r % 2 == 0 else (r - 1) * q - (r - 1) ** 2 / 4 + 1
        print(f"| {inst} | {q} | {r} | {best} | {bm} | {je} | {sm:g} | {r * (q + r - 2) / 2:g} | {q * r * (r - 1) // 2} |")


if __name__ == '__main__':
    main()
