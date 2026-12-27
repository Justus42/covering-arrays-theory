"""Treiber fuer ebene_dfs: alle Richtungsmengen D (bis PGL(2,p)) mit
(p+3)/2 <= |D| <= (p-1)/2 + d, je mit Realisierbarkeit als D_K.
Modus 'alle' rechnet jede Bahn, 'real' nur die als D_K realisierbaren.
- Klasse von x^((p+1)/2) (projektives Dreieck): Normalform D = {0, inf} u
  Nichtquadrate; (x,y) -> (x, l*y) mit Quadrat l erhaelt D und die Normierung,
  also genuegen FORCE = 1 und FORCE = kleinstes Nichtquadrat (Existenztest).
- Sonst: Aufteilung nach der kleinsten Zeile y1 > 0 in Spalte 0 (exakte Zahl).
Aufruf: ebene_lauf.py BIN p d alle|real [Prozesse]"""
import subprocess
import sys
from multiprocessing import Pool
import ebene as e


def run(args):
    binary, p, d, Dm, key, val = args
    out = subprocess.run([binary, str(p), str(d)] + [str(s) for s in Dm if s not in (0, p)],
                         capture_output=True, text=True, check=True,
                         env={key: str(val)}).stdout.strip().splitlines()
    nsol = int(out[-1].split()[0].split("=")[1])
    nodes = int(out[-1].split()[1].split("=")[1])
    sols = [[tuple(map(int, t.strip("()").split(","))) for t in line.split()[1:]]
            for line in out[:-1]]
    return nsol, nodes, sols


def main():
    binary, p, d, mode = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    procs = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    perms = e.pgl_perms(p)
    nonsq = [z for z in range(1, p) if pow(z, (p - 1) // 2, p) == p - 1]
    tri = sorted([0, p] + nonsq)
    tri_canon = e.canon(p, tri, perms)
    total = 0
    with Pool(procs) as pool:
        for m in range((p + 3) // 2, (p - 1) // 2 + d + 1):
            for D in e.orbit_reps(p, m, perms):
                real = e.realizable(p, D, perms) is not None
                if mode == "real" and not real:
                    print(f"p={p} d={d} |D|={m} D={list(D)}: nicht als D_K realisierbar, uebersprungen")
                    continue
                if e.canon(p, D, perms) == tri_canon:
                    Dm, key, vals, art = tri, "FORCE", [1, nonsq[0]], "Existenztest"
                    tag = "realisierbar, Klasse x^((p+1)/2)"
                else:
                    g = next(g for g in perms if g[D[0]] == 0 and g[D[1]] == p)
                    Dm, key, vals, art = sorted(g[z] for z in D), "SPLIT", range(1, p), "exakte Zahl"
                    tag = "realisierbar" if real else "nicht realisierbar"
                res = pool.map(run, [(binary, p, d, Dm, key, v) for v in vals])
                nsol = sum(r[0] for r in res)
                nodes = sum(r[1] for r in res)
                total += nsol * real
                print(f"p={p} d={d} |D|={m} D={Dm} {tag}: reine Schichten={nsol} "
                      f"({art}, Knoten {nodes})", flush=True)
                shown = 0
                for r in res:
                    for W in r[2]:
                        if shown < 2:
                            t = e.tau(p, Dm, [x * p + y for x, y in W])
                            assert t > d
                            print(f"    W={W}  tau_W={t}")
                            shown += 1
    print(f"p={p} d={d}: reine Schichten zu realisierbaren D_K: {'keine' if total == 0 else 'JA'}")


if __name__ == "__main__":
    main()
