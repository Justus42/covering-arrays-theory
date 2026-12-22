"""Teil 1-2: Flocks, Ebenen, Axiome, Miquel-Test, bogenfreie Lemmata von Satz K.

Bogenfreie Lemmata (aus T4_X_EBENE_FABLE.md §1-§2): (F1), (F2), (F3), (Q) = Qvist in
der Ableitung bei P (dort als Beweisschritt in Lemma V (c), Lemma T, Satz V benutzt),
Lemma V (a)-(d). Lemma T, Lemma P und Schritt 1 setzen einen Bogen voraus.
"""
import sys
import time
import numpy as np
import flocks
from planes import ovoidal, opoly
from laguerre import Plane

NAMES = ["F1", "F2", "F3", "Q", "Va", "Vb", "Vc", "Vd"]


def run(label, T, points, seed=12345, trials=3000):
    t0 = time.time()
    L = Plane(T)
    ok, info = L.axioms()
    d, bad = L.miquel(np.random.default_rng(seed), trials)
    print(f"[{label}] q={L.q}: Laguerre-Axiome {ok} ({info}); Miquel: {d} Konfigurationen, {bad} verletzt")
    agg = {n: [0, 0] for n in NAMES}
    sample = None
    for P in points:
        r = L.lemmas_at(P)
        for n in NAMES:
            agg[n][0 if r[n][0] else 1] += 1
        if sample is None:
            sample = r
    print(f"[{label}]   Lemmata an {len(points)} Punkten (gilt/verletzt): " +
          ", ".join(f"{n} {agg[n][0]}/{agg[n][1]}" for n in NAMES))
    print(f"[{label}]   erster Punkt {points[0]}: " + "; ".join(f"{n}: {sample[n][1]}" for n in NAMES))
    print(f"[{label}]   Laufzeit {time.time() - t0:.1f} s", file=sys.stderr)


def main():
    flocks.main()
    print()
    print("== Ebenen: Axiome, Miquel-Test, bogenfreie Lemmata ==")
    for q in [3, 5, 7, 9, 11, 13]:
        pts = [(0, 0), (q, 0)] if q > 9 else [(g, v) for g in range(q + 1) for v in range(q)]
        run(f"miquelsch", ovoidal(q), pts)
    print("-- Kontrollen gerader Ordnung (ausserhalb von Satz K) --")
    for q in [4, 8]:
        run("miquelsch", ovoidal(q), [(g, v) for g in range(q + 1) for v in range(q)])
    for e in [4, 6]:
        run(f"ovoidal x^{e}", ovoidal(8, opoly(8, e)), [(g, v) for g in range(9) for v in range(8)])


if __name__ == "__main__":
    main()
