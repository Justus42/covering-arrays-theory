#!/usr/bin/env python3
"""Getrennte Pruefung von BODEN_ABGLEICH.csv (kein Import aus boden_abgleich.py).

Aufruf:  python3 scripts/fernziel/boden/pruefe_abgleich.py <pfad_zu_ca-tools> <BODEN_ABGLEICH.csv>

Prueft: (1) Spalte ca_tools_boden = Boden laut lower_bounds.csv; (2) differenz = eigener_wert - boden > 0;
(3) jede abgeleitete Zeile ist v * Wert(t-1,k-1) bzw. Wert(t,k-1) einer Zeile bzw. direkten Zelle;
(4) Abgeschlossenheit: kein Gewinn fehlt, der aus einer Zeile per R2 oder Monotonie in k folgt;
(5) direkte Zeilen: Wert aus eigener, hier neu geschriebener Auswertung der Formeln (Theorem D, R2-K, B2).
"""
import csv
import math
import sys


def floor_lookup(path):
    rng = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            rng.setdefault((int(r["t"]), int(r["v"])), []).append((int(r["k_min"]), int(r["k_max"]), int(r["bound"])))

    def get(t, k, v):
        for a, b, x in rng.get((t, v), ()):
            if a <= k <= b:
                return x
        return None
    return get


def b2(q, t):
    # B2 neu: kleinstes x mit t*x + (q*J - n*s)*y - J*r*(s-r) >= q^(t-1)*s*(n-q), y = x // q, r = y mod s
    n, s, J = t + 1, q - 1, (t + 1) * t // 2
    need = q ** (t - 1) * s * (n - q)
    bad, good = -1, need                      # ok_b2(need) gilt, da t*need >= need und Rest >= 0
    while good - bad > 1:
        mid = (bad + good) // 2
        if ok_b2(mid, q, t, n, s, J, need):
            good = mid
        else:
            bad = mid
    return good


def ok_b2(x, q, t, n, s, J, need):
    y = x // q
    r = y % s if s else 0
    return t * x + (q * J - n * s) * y - J * r * (s - r) >= need


def r2k(q):
    t, k, V = q - 1, q + 2, q * q + q - 1
    x = 0
    while True:
        r = x % (q - 1)
        if (V + k * q ** 4) * x - k * q * q * (q + 1) * r * (q - 1 - r) >= q ** t * (q ** 3 - V):
            return x
        x += 1


def thm_d(q):
    L = (q + 3) // 4
    num, den = q * q * (q - 1) * L, q * (q + 1) * (q - 1) // 6 - L
    return min(2 * q, (num + den - 1) // den)


def main():
    get = floor_lookup(sys.argv[1] + "/table/lower_bounds.csv")
    rows = {}
    with open(sys.argv[2], newline="") as f:
        for r in csv.DictReader(f):
            rows[(int(r["t"]), int(r["k"]), int(r["v"]))] = r
    err = []
    val = {key: int(r["eigener_wert"]) for key, r in rows.items()}
    for (t, k, v), r in rows.items():
        fl = get(t, k, v)
        if fl != int(r["ca_tools_boden"]):
            err.append(("boden", t, k, v))
        if int(r["differenz"]) != val[(t, k, v)] - fl or int(r["differenz"]) <= 0:
            err.append(("differenz", t, k, v))
        art = r["direkt_oder_abgeleitet"]
        if art == "direkt":
            satz = r["satz"].split(" = ")[0]
            soll = {"R1-D": lambda: v ** 3 + thm_d(v), "R1-D/BR": lambda: v ** 3 + 2 * v,
                    "R1-D/q7": lambda: 343 + 14, "R2-K": lambda: v ** t + r2k(v),
                    "B2": lambda: v ** t + b2(v, t)}[satz]()
            if soll != val[(t, k, v)]:
                err.append(("direkt", t, k, v, soll))
        elif art.startswith("abgeleitet (R2)"):
            if val.get((t - 1, k - 1, v), 0) * v != val[(t, k, v)]:
                err.append(("R2", t, k, v))
        elif art.startswith("abgeleitet (Monotonie k)"):
            if val.get((t, k - 1, v)) != val[(t, k, v)]:
                err.append(("mono", t, k, v))
        else:
            err.append(("art", t, k, v))
    # Abgeschlossenheit
    for (t, k, v), x in val.items():
        for (tt, kk, w) in ((t + 1, k + 1, v * x), (t, k + 1, x)):
            fl = get(tt, kk, v)
            if fl is not None and w > fl and val.get((tt, kk, v), 0) < w:
                err.append(("fehlt", tt, kk, v, w, fl))
    print("Zeilen: %d; direkt: %d; Fehler: %d" % (len(rows), sum(1 for r in rows.values() if r["direkt_oder_abgeleitet"] == "direkt"), len(err)))
    for e in err:
        print("  ", e)
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main()
