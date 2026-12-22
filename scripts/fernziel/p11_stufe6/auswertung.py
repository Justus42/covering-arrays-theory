#!/usr/bin/env python3
"""Auswertung der Funde aus translation.c / untergruppe.c.

Eingabe: Ausgabe von kanon.c (je Zeile: Index, zyklische Tripel laut Suchprogramm, Hash, kanonische Punkte).
Je Klasse (gleicher Hash) wird ein Vertreter unabhaengig vom Suchprogramm geprueft:
  1. Woerter aus den Punkten aufbauen; Staerke 3 / MDS und zyklische Tripel mit familie.brute
     (Fable, p11_tripelzwang; Gruppentest je Tripel) -- unabhaengig von translation.c;
  2. Ordnung der woertlichen Translationsgruppe {u : C + u = C};
  3. Linearitaetstest ueber additive Relationen (siehe linear_test);
  4. Netze je Wort (aufstieg.c, alle Woerter) -- Invariante unter voller Aequivalenz;
  5. sechste Spalte: zerlegung.py (vollstaendige Zerlegungen in p Netze), falls jedes Wort in einem Netz liegt.
Aufruf: auswertung.py p w KANONDATEI [--ohne-netze] [--code-ablage VERZ]
"""
import collections
import itertools
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TZ = os.path.join(HERE, "..", "p11_tripelzwang")
sys.path.insert(0, TZ)
from familie import brute, rref  # noqa: E402


def words_from_points(pts, p, w):
    code = []
    if w == 5:
        for r in pts:
            base = (0, r // p ** 3, r // p ** 2 % p, r // p % p, r % p)
            for t in range(p):
                code.append(tuple((x + t) % p for x in base))
    else:  # kanonische Form: p Klassen zu je p Punkten, Klasse x = Symbol x in Spalte 0
        for x in range(p):
            for e in pts[x * p:(x + 1) * p]:
                base = (x, 0, e // p ** 2, e // p % p, e % p)
                for t in range(p):
                    code.append((x,) + tuple((y + t) % p for y in base[1:]))
    return sorted(code)


def translation_order(code, p):
    S = set(code)
    c0 = code[0]
    return sum(1 for c in code if all(tuple((x + c[i] - c0[i]) % p for i, x in enumerate(d)) in S
                                      for d in code))


def linear_test(code, p):
    """Additive Relationen sum_i R_i(c_i) = 0 auf C (R_i(0) = 0, sonst frei).
    Linear-aequivalent (B): Raum V der Relationen hat Dimension 2, und je Spalte spannen die
    Komponenten hoechstens eine Gerade auf, erzeugt von einer Bijektion. Dann ist sigma(C) = A^perp
    fuer A = {(a_i)} der Dimension 2. Rueckgabe: (dim V, Urteil)."""
    n = len(code[0])
    nv = n * (p - 1)
    rows = []
    for c in code:
        r = [0] * nv
        for i, x in enumerate(c):
            if x:
                r[i * (p - 1) + x - 1] = 1
        rows.append(r)
    # Nullraum der Matrix (Zeilen = Woerter, Spalten = Unbekannte) ueber F_p
    red, piv = rref(rows, p)
    free = [j for j in range(nv) if j not in piv]
    basis = []
    for f in free:
        v = [0] * nv
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-red[i][f]) % p
        basis.append(v)
    dimV = len(basis)
    if dimV != 2:
        return dimV, "unklar" if dimV > 2 else "nicht linear"
    for i in range(n):
        comps = [[0] + b[i * (p - 1):(i + 1) * (p - 1)] for b in basis]
        rk = len(rref(comps, p)[1]) if any(any(x for x in c) for c in comps) else 0
        if rk > 1:
            return dimV, "nicht linear"
        if rk == 1:
            g = next(c for c in comps if any(c))
            if len(set(g)) != p:
                return dimV, "nicht linear"
    return dimV, "linear-aequivalent"


def nets_per_word(code, p, path):
    exe = os.path.join(TZ, "aufstieg")
    dist = collections.Counter()
    for w in range(len(code)):
        out = subprocess.run([exe, path, str(p), str(w)], capture_output=True, text=True, check=True).stdout
        k = int(out.split("Netze durch Wort")[1].split(":")[1].split(",")[0])
        dist[k] += 1
        if k == 0:
            return dist, w
    return dist, None


def main():
    p, w, path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    nets = "--ohne-netze" not in sys.argv
    store = sys.argv[sys.argv.index("--code-ablage") + 1] if "--code-ablage" in sys.argv else None
    classes = collections.OrderedDict()
    for line in open(path):
        f = line.split()
        classes.setdefault(f[2], []).append((int(f[0]), int(f[1]), list(map(int, f[3:]))))
    print(f"p = {p}, Gewicht {w}: {sum(len(v) for v in classes.values())} Loesungen, "
          f"{len(classes)} Klassen unter dem Normalisator")
    for h, members in classes.items():
        idx, cyc_search, pts = members[0]
        code = words_from_points(pts, p, w)
        mds, cyc, tot = brute(code, p, 3)
        T = translation_order(code, p)
        dimV, lin = linear_test(code, p)
        print(f"Klasse {h} ({len(members)} Loesungen): MDS {mds}, zyklische Tripel {cyc}/{tot} "
              f"(Suche: {cyc_search}), Translationsgruppe {T}, Relationen dim {dimV}: {lin}")
        if not nets or cyc:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            f = os.path.join(store if store else tmp, f"code_{p}_{w}_{h}.txt")
            with open(f, "w") as fh:
                for c in code:
                    fh.write(" ".join(map(str, c)) + "\n")
            dist, zero = nets_per_word(code, p, f)
            if zero is not None:
                print(f"  Wort {zero} liegt in keinem Netz: keine sechste Spalte")
                continue
            print(f"  Netze je Wort (Zahl: Woerter): {dict(sorted(dist.items()))}")
            out = subprocess.run([sys.executable, os.path.join(TZ, "zerlegung.py"), f, str(p)],
                                 capture_output=True, text=True, check=True).stdout
            for l in out.splitlines()[1:]:
                print("  " + l.strip())


if __name__ == "__main__":
    main()
