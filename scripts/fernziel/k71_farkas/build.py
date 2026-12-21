"""K7.1: je Spezies X von 4-MOLS(9) die Matrix der exakten Überdeckung (Stufe (6,9^2,5) -> (7,9^3,5)) bauen.
Zeilen = offene 3-Muster (von X nicht getroffen), Spalten = Kandidaten (cand2 der bestehenden Kette, unverändert).
Ausgabe: work/A_{i}.npz mit rows, cols (Indizes), npat, ncand, Kandidatenwörter; stdout: Größen.
Aufruf aus diesem Verzeichnis: python3 build.py [Index ...]."""
import json, itertools, os, sys
import numpy as np
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mds_q9_t7")
sys.path.insert(0, SRC)
q, k, t = 9, 6, 3
SUBS = list(itertools.combinations(range(k), t))

def pats(w):
    return [si * 729 + w[S[0]] * 81 + w[S[1]] * 9 + w[S[2]] for si, S in enumerate(SUBS)]

def build(X):
    import subprocess
    inp = f"{q} {k} {len(X)} {t-1}\n" + "\n".join(" ".join(map(str, w)) for w in X) + "\n"
    r = subprocess.run([os.path.join(SRC, "cand2")], input=inp, capture_output=True, text=True, check=True)
    C = [tuple(map(int, l.split())) for l in r.stdout.splitlines()]
    hit = {p for w in X for p in pats(w)}
    need = [p for p in range(len(SUBS) * 729) if p not in hit]
    idx = {p: i for i, p in enumerate(need)}
    rows, cols = [], []
    for j, w in enumerate(C):
        for p in pats(w):
            rows.append(idx[p]); cols.append(j)   # KeyError, falls ein Kandidat ein getroffenes Muster trifft
    return np.array(rows, np.int32), np.array(cols, np.int32), len(need), np.array(C, np.int8), np.array(need, np.int32)

if __name__ == "__main__":
    sp = json.load(open(os.path.join(SRC, "species4.json")))
    os.makedirs("work", exist_ok=True)
    ids = list(map(int, sys.argv[1:])) or range(len(sp))
    for i in ids:
        name, X = sp[i]
        rows, cols, npat, C, need = build([tuple(w) for w in X])
        np.savez_compressed(f"work/A_{i}.npz", rows=rows, cols=cols, npat=npat, C=C, need=need, name=name)
        print(i, name, "Muster", npat, "Kandidaten", len(C), "Einträge", len(rows), flush=True)
