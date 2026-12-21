"""Unabhängige Prüfung der Endschritte (ohne cand.c): Für einen Code X (Länge k, Stärke t-1, Index 1) werden
alle Wörter w in [q]^k gesucht, deren Projektion auf jede t-Menge S von Spalten NICHT in der Projektion von X liegt
(<=> Übereinstimmung <= t-1 mit jedem Wort von X). Vektorisierte Breitensuche über die Koordinaten mit
Bool-Tabellen je t-Menge (numpy). Zusätzlich (a) geometrische Kandidatenzahlen der Netzspezies (Defizienz m)."""
import sys, json, itertools, time
import numpy as np
from planes import all_planes

def bfs_count(X, q, t):
    X = np.array(X, dtype=np.int64); k = X.shape[1]
    subsets = list(itertools.combinations(range(k), t))
    tab = {}
    for S in subsets:
        idx = np.zeros(X.shape[0], dtype=np.int64)
        for i in S: idx = idx * q + X[:, i]
        T = np.zeros(q ** t, dtype=bool); T[idx] = True
        assert T.sum() == X.shape[0]          # Index 1 auf S? (Stärke t-1 genügt nicht; hier nur Eindeutigkeit der Zeilen auf S)
        tab[S] = T
    F = np.zeros((1, 0), dtype=np.uint8)
    for j in range(k):
        F = np.concatenate([np.repeat(F, q, axis=0), np.tile(np.arange(q, dtype=np.uint8), F.shape[0])[:, None]], axis=1)
        keep = np.ones(F.shape[0], dtype=bool)
        for S in subsets:
            if S[-1] != j: continue
            idx = np.zeros(F.shape[0], dtype=np.int64)
            for i in S: idx = idx * q + F[:, i].astype(np.int64)
            keep &= ~tab[S][idx]
        F = F[keep]
    return F.shape[0]

def geo_count(lines, M, linf):
    n = len(lines)
    on = [[] for _ in range(n)]
    for j, L in enumerate(lines):
        for p in L: on[p].append(j)
    Linf = set(lines[linf])
    pencils = [[j for j in on[d] if j != linf] for d in lines[linf] if d not in M]
    cnt, tot = [0] * n, 0
    def rec(i):
        nonlocal tot
        if i == len(pencils): tot += 1; return
        for j in pencils[i]:
            aff = [p for p in lines[j] if p not in Linf]
            if all(cnt[p] < 2 for p in aff):
                for p in aff: cnt[p] += 1
                rec(i + 1)
                for p in aff: cnt[p] -= 1
    rec(0)
    return tot

if __name__ == "__main__":
    q, m, suf = int(sys.argv[1]), int(sys.argv[2]), (sys.argv[3] if len(sys.argv) > 3 else "")
    R = json.load(open(f"chain_q{q}_m{m}{suf}.json"))
    planes = all_planes(q)
    print(f"(a) geometrische Kandidatenzahlen (Stufe 2 -> 3), q={q}, m={m}:")
    for name, X in R["levels"][0]["classes"]:
        if name.startswith("EW") or "/" in name:   # nicht einbettbar bzw. Spaltenstreichung: Breitensuche statt Geometrie
            print(f"    {name}: {bfs_count([tuple(w) for w in X], q, 3)}")
            continue
        pl, linf, M = name.split(":")
        print(f"    {name}: {geo_count(planes[pl], set(map(int, M.split('-'))), int(linf))}")
    last = [L for L in R["levels"] if L["classes"]][-1]
    # Positivprobe: vorletzte Stufe muss die Kandidatenzahl von cand.c liefern (dort > 0)
    pen = [L for L in R["levels"] if L["classes"]][-2]
    if pen["t"] >= 3:
        name, X = pen["classes"][0]
        print(f"(p) Positivprobe Stufe t={pen['t']} Klasse {name}: Kandidaten {bfs_count([tuple(w) for w in X], q, pen['t'] + 1)} (benötigt {q**(pen['t']+1) - q**pen['t']})", flush=True)
    for name, X in last["classes"]:
        t0 = time.time()
        n = bfs_count([tuple(w) for w in X], q, last["t"] + 1)
        print(f"(e) letzte Stufe t={last['t']} Klasse {name}: Wörter mit <= {last['t']} Übereinstimmungen zu allen Codewörtern: {n}  [{time.time()-t0:.0f} s]", flush=True)
