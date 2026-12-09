"""Abnahme KORANG4-SUCHE Durchgang 2 (PR #323): alle Lösungen der CSV mit eigenem Code prüfen.

Prüfer: Claude (Orchestrator R3/R4), 09.12.2026. Nutzt die Körper- und Nebenklassenroutinen aus
abnahme_k4l_bau_check.py (eigener Code, nicht der Liefercode).
Aufruf: python3 -I abnahme_korang4_2_check.py <korang4_ilp_2.csv>
"""
import csv
import importlib.util
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("k", os.path.join(here, "abnahme_k4l_bau_check.py"))
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)


def k4p(q):
    J = (q + 2) * (q + 1) // 2
    return next(d for d in range(1, 999) if q*q*(q-1) + (q*q+q-1)*d <= J*d*(d+1))


def main():
    rows = list(csv.DictReader(open(sys.argv[1])))
    dec = lambda s: [tuple(int(c) for c in t) for t in s.split()]
    bad = 0
    best = {}
    for r in rows:
        q = int(r["q"])
        lams, W = dec(r["lambdas"]), dec(r["W_koord"])
        L, dep, miss, stab = k.check(q, lams, W)
        ok = (miss == 0 and dep == 0 and len(set(W)) == int(r["best"]) and L == int(r["L"]))
        bad += not ok
        if not ok:
            print("ABWEICHUNG", r["id"], L, dep, miss, len(set(W)), r["best"])
        b = best.get(q)
        if b is None or int(r["best"]) < b[0]:
            best[q] = (int(r["best"]), r["id"])
    print(f"{len(rows)} Lösungen geprüft, Abweichungen: {bad}")
    print("q | bestes #W (Kandidat) | delta4 | K4'-Schranke #W >=")
    for q in sorted(best):
        print(f"{q} | {best[q][0]} ({best[q][1]}) | {best[q][0]-q*q} | {q*q + k4p(q)}")


if __name__ == "__main__":
    main()
