"""Kombinierter Schichtschritt: exakte Überdeckung direkt für den Code C der Länge k+1 (statt U, dann Färbung).
Zeilen = (Kandidat w, Schicht s in 1..q-1), Spalten = t-Muster auf k+1 Spalten, die X x {0} nicht trifft.
Farbsymmetrie gebrochen: für das (t-1)-Muster p0 = Projektion des ersten X-Worts auf die Spalten 0..t-2 haben
die q-1 Kandidaten mit diesem Muster paarweise verschiedene Werte in Spalte t-1; der mit dem r-kleinsten Wert
bekommt Schicht r. Jede ungeordnete Zerlegung entspricht genau einer Lösung.
Liefert Codes wie step.layer_step2."""
import itertools, subprocess
from step import run_cand2

def joint_rows(X, C, q, k, t):
    K = k + 1
    subs = list(itertools.combinations(range(K), t))
    qt = q ** t
    p0 = tuple(X[0][:t - 1]); x0 = X[0][t - 1]
    vals = sorted(v for v in range(q) if v != x0)
    covered = set()
    for w in X:
        ww = tuple(w) + (0,)
        for si, S in enumerate(subs):
            v = 0
            for i in S: v = v * q + ww[i]
            covered.add(si * qt + v)
    rows, meta, cmap = [], [], {}
    for ci, w in enumerate(C):
        if tuple(w[:t - 1]) == p0:
            layers = [vals.index(w[t - 1]) + 1]
        else:
            layers = range(1, q)
        for s in layers:
            ww = tuple(w) + (s,); r = []
            for si, S in enumerate(subs):
                v = 0
                for i in S: v = v * q + ww[i]
                col = si * qt + v
                if col in covered: r = None; break
                r.append(cmap.setdefault(col, len(cmap)))
            if r is not None:
                rows.append(r); meta.append((ci, s))
    nopen = len(subs) * qt - len(covered)
    return rows, meta, len(cmap), nopen

def joint_step(X, q, k, t, maxnodes=0, log=print):
    C, st = run_cand2(X, q, k, t - 1)
    rows, meta, ncols, nopen = joint_rows(X, C, q, k, t)
    if ncols < nopen:
        log(f"  joint: {nopen - ncols} offene Muster ohne Zeile"); return [], {"cands": len(C), "sols": 0}
    inp = f"R {ncols} {len(rows)}\n" + "\n".join(f"{len(r)} " + " ".join(map(str, r)) for r in rows) + "\n"
    r = subprocess.run(["./dlx2", "0", str(maxnodes)], input=inp, capture_output=True, text=True, check=True)
    sols = [list(map(int, l.split())) for l in r.stdout.splitlines()]
    codes = []
    for S in sols:
        code = [tuple(w) + (0,) for w in X] + [tuple(C[meta[i][0]]) + (meta[i][1],) for i in S]
        codes.append(code)
    return codes, {"cands": len(C), "sols": len(sols), "dlx": r.stderr.strip()}

if __name__ == "__main__":
    import json, sys, time
    sp = json.load(open("species4.json"))
    for si in map(int, sys.argv[2:]):
        X = [tuple(w) for w in sp[si][1]]
        t0 = time.time(); codes, info = joint_step(X, 9, 6, 3, maxnodes=int(sys.argv[1]))
        print(sp[si][0], info, round(time.time() - t0, 1), "s", flush=True)
