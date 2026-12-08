"""Prüfrechnung zur K3-Gegenlese (Claude, 08.12.2026).

p_n(q): größte Farbzahl M, mit der sich [q]^n so färben lässt, dass jede
Koordinaten-2-Fläche alle M Farben trägt. ChatGPT (R3_K3_GEGENLESE_CHATGPT.md §4)
zeigt p_n(3) = 5 nur für alle hinreichend großen n (Ramsey-Schwelle).
Hier: direkter SAT-Test für kleine n. Da p_n nicht steigt, genügt ein n_0 mit
"6 Farben unlösbar"; dann p_n(3) = 5 für alle n >= n_0 (Summenfaser Z_5 gibt >= 5).

Kodierung: x[v,c] = "Ecke v hat Farbe c"; höchstens eine Farbe je Ecke;
für jede Fläche und Farbe eine Klausel (Farbe kommt vor). Symmetriebrechung:
Nullvektor hat Farbe 0 (Farbpermutation). CaDiCaL, Konfliktbudget je Instanz.
Aufruf: python3 r3r4_k3_pn.py <ausgabedatei>
"""
import itertools, sys, time
from pysat.solvers import Solver

BUDGET = 2_000_000


def faces(q, n):
    for i, j in itertools.combinations(range(n), 2):
        rest = [k for k in range(n) if k not in (i, j)]
        for fix in itertools.product(range(q), repeat=n - 2):
            pts = []
            for a in range(q):
                for b in range(q):
                    v = [0] * n
                    for k, f in zip(rest, fix):
                        v[k] = f
                    v[i], v[j] = a, b
                    pts.append(sum(x * q ** t for t, x in enumerate(v)))
            yield pts


def test(q, n, M):
    V = q ** n
    var = lambda v, c: v * M + c + 1
    s = Solver(name="cadical153")
    for v in range(V):
        for c1, c2 in itertools.combinations(range(M), 2):
            s.add_clause([-var(v, c1), -var(v, c2)])
    for F in faces(q, n):
        for c in range(M):
            s.add_clause([var(v, c) for v in F])
    s.add_clause([var(0, 0)])
    s.conf_budget(BUDGET)
    r = s.solve_limited()
    model = s.get_model() if r else None
    s.delete()
    if r:  # Lösung unabhängig prüfen
        col = {}
        for lit in model:
            if lit > 0 and lit <= V * M:
                v, c = divmod(lit - 1, M)
                col[v] = c
        ok = all(len({col.get(v, -1) for v in F} - {-1}) == M for F in faces(q, n))
        return "lösbar" + (" (geprüft)" if ok else " (PRÜFUNG FEHLGESCHLAGEN)")
    return "unlösbar" if r is False else "offen (Budget)"


def main(out):
    q = 3
    lines = [f"p_n(3) direkt, Budget {BUDGET} Konflikte je Instanz"]
    for n in range(3, 7):
        res = {}
        for M in range(6, q * q + 1):
            t = time.time()
            r = test(q, n, M)
            res[M] = r
            lines.append(f"n={n} M={M}: {r} ({time.time() - t:.1f} s)")
            print(lines[-1], flush=True)
            if not r.startswith("lösbar"):
                break
    open(out, "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
