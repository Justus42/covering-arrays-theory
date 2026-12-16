"""Exportiert ein Quotientenmodell als Textinstanz fuer quot_tabu.c:
Zeile 1: nv ncons ; dann je Bedingung: Laenge und Orbit-Indizes; letzte Zeile: Index des Nullorbits."""
import orbit


def export(M, path):
    with open(path, "w") as f:
        f.write(f"{M.nv} {len(M.cons)}\n")
        for con in M.cons:
            f.write(f"{len(con)} " + " ".join(map(str, con)) + "\n")
        f.write(f"{M.coset[0]}\n")
