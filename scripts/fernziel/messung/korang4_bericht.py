"""KORANG4-SUCHE: Rohzahlen aus <outdir>/ilp/*.json als CSV und Markdown-Tabelle.

Aufruf: python3 korang4_bericht.py <outdir> <csv>
"""
import glob
import json
import math
import os
import sys

ORDER = {"F0": 0, "FA": 1, "FB1": 2, "FC": 4}


def key(r):
    f = r["familie"]
    return (r["q"], ORDER.get(f, 3 if f.startswith("FB2") else 5), f)


def main():
    out, csvp = sys.argv[1], sys.argv[2]
    recs = [json.load(open(p)) for p in glob.glob(os.path.join(out, "ilp", "*.json"))]
    recs.sort(key=key)
    cols = ["id", "q", "familie", "L", "zeilen", "variablen", "best", "untere_schranke", "status",
            "delta4", "delta4_untere", "N", "k4_min_delta", "k4_ok", "kriterium_A", "zeitgrenze_s",
            "wall_s", "cpu_s", "lambdas", "W_koord"]
    with open(csvp, "w") as fh:
        fh.write(",".join(cols) + "\n")
        for r in recs:
            q = r["q"]
            r["delta4_untere"] = (r["untere_schranke"] - q * q) if r["untere_schranke"] is not None else ""
            row = []
            for c in cols:
                v = r.get(c, "")
                if c == "lambdas":
                    v = " ".join("".join(map(str, x)) for x in v)
                elif c == "W_koord":
                    v = " ".join(v or [])
                row.append("" if v is None else str(v))
            fh.write(",".join(row) + "\n")
    print("| `q` | Kandidat | `L(Λ)` | bester `|W|` | untere Schranke | Status | `δ₄` | `N` | K4: `δ₄ ≥` | Laufzeit (s) |")
    print("|---:|---|---:|---:|---:|---|---:|---:|---:|---:|")
    for r in recs:
        q = r["q"]
        N = r.get("N")
        print(f"| {q} | {r['familie']} | {r['L']} | {r['best']} | {r['untere_schranke']} | "
              f"{r['status']} | {r.get('delta4')} | {N} | {r['k4_min_delta']} | {r['wall_s']} |")
    print()
    for q in sorted({r["q"] for r in recs}):
        rq = [r for r in recs if r["q"] == q and r["best"] is not None]
        b = min(rq, key=lambda r: (r["best"], key(r)))
        ties = [r["familie"] for r in rq if r["best"] == b["best"]]
        print(f"q = {q}: min |W| = {b['best']} (delta4 = {b['delta4']}, N = {b['N']}) bei {', '.join(ties)}; "
              f"Punkte ({b['id']}): {' '.join(b['W_koord'])}")


if __name__ == "__main__":
    main()
