"""Teil B, Programm 2: mu(X) unabhängig von mu.c.
Lineare X (eigene Konstruktion, nicht die Kettenvertreter): doppelt erweiterte RS-Codes [10, t-1]_9 (t = 4..7) und
Glynns 10-Bogen-Code [10, 5, 6]_9. Für |S| = t ist X|_S die Hyperebene {y : h_S . y = 0}, h_S das (bis auf
Skalar eindeutige) Dualwort mit Träger S; also m(w) = #{S : h_S . w = 0}, konstant auf Nebenklassen. Vertreter:
alle w mit w = 0 auf den ersten t-1 Stellen (Informationsmenge), vollständig aufgezählt (numpy).
Nichtlineare Klasse (t = 6, dritte (10, 9^5, 6)-Klasse aus classes.json): Anker-Aufzählung wie mu.c, aber
m(w) über sortierte Tupellisten X|_S und searchsorted statt Projektionstabellen; Bahnen der Codewörter
neu aus den Traces-Erzeugern (eigene Union-Find), Erzeuger als Automorphismen geprüft.
Ausgabe: mu und die kleinsten Werte von m je Code."""
import sys, json, itertools, time
import numpy as np
from gf9lin import rs, nullspace, glynn, ADD, MUL

q = 9
A = np.array(ADD, dtype=np.int64); M = np.array(MUL, dtype=np.int64)

def gen_matrix(words, k):
    return [list(words[q ** (k - 1 - i)]) for i in range(k)]

def mu_linear(words, t, label):
    k = t - 1; n = 10
    G = gen_matrix(words, k)
    H = nullspace(G)                     # Basis des Dualcodes, (11-t) x 10
    # Dualwörter mit Träger genau S: Kern der Einschränkung von G auf S (eindimensional)
    hs = []
    for S in itertools.combinations(range(n), t):
        GS = [[row[i] for i in S] for row in G]
        ker = nullspace(GS)
        assert len(ker) == 1 and all(ker[0]), "kein eindeutiges Dualwort mit vollem Träger"
        hs.append((S, ker[0]))
    # Nebenklassenvertreter: Stellen 0..t-2 null (Informationsmenge, da MDS)
    free = list(range(t - 1, n)); nf = len(free)
    W = np.zeros((q ** nf, n), dtype=np.int64)
    idx = np.arange(q ** nf)
    for j, c in enumerate(reversed(free)):
        W[:, c] = idx % q; idx //= q
    m = np.zeros(len(W), dtype=np.int64)
    for S, h in hs:
        v = np.zeros(len(W), dtype=np.int64)
        for i, hi in zip(S, h):
            v = A[v, M[hi, W[:, i]]]
        m += (v == 0)
    vals, cnt = np.unique(m, return_counts=True)
    full = len(hs)
    assert vals[-1] == full and cnt[-1] == 1, "genau die Nullnebenklasse hat m = C(10,t)"
    mu = int(vals[0])
    print(f"t={t} {label}: Nebenklassen {len(W)}, C(10,t) = {full}, mu = {mu}; kleinste m: "
          + ", ".join(f"{a} ({b})" for a, b in list(zip(vals.tolist(), cnt.tolist()))[:4]), flush=True)
    return mu

def mu_nonlinear(words, t, label, anchors):
    n = 10; X = np.array(words, dtype=np.int64)
    subs = list(itertools.combinations(range(n), t))
    tabs = []
    for S in subs:
        code = np.zeros(len(X), dtype=np.int64)
        for i in S: code = code * q + X[:, i]
        tabs.append(np.sort(code))
    best = None; hist = {}
    for a in anchors:
        c0 = X[a]
        for sz in range(t, n):
            for Aset in itertools.combinations(range(n), sz):
                fr = [i for i in range(n) if i not in Aset]
                cnt = (q - 1) ** len(fr)
                W = np.tile(c0, (cnt, 1)); z = np.arange(cnt)
                for i in fr:
                    W[:, i] = (c0[i] + 1 + z % (q - 1)) % q; z //= (q - 1)
                m = np.zeros(cnt, dtype=np.int64)
                for S, tab in zip(subs, tabs):
                    code = np.zeros(cnt, dtype=np.int64)
                    for i in S: code = code * q + W[:, i]
                    pos = np.searchsorted(tab, code); pos[pos == len(tab)] = 0
                    m += (tab[pos] == code)
                assert m.max() < len(subs)
                for v, c in zip(*np.unique(m, return_counts=True)): hist[int(v)] = hist.get(int(v), 0) + int(c)
    mu = min(hist)
    print(f"t={t} {label}: Anker {len(anchors)}, mu = {mu}; kleinste m: "
          + ", ".join(f"{v} ({hist[v]})" for v in sorted(hist)[:4]), flush=True)
    return mu

if __name__ == "__main__":
    T0 = time.time(); res = {}
    for t in (7, 6, 5, 4):
        res[f"RS[10,{t-1}]"] = mu_linear(rs(t - 1), t, f"RS [10,{t-1},{12-t}]")
    gw, eta = glynn()
    res["Glynn"] = mu_linear(gw, 6, "Glynn [10,5,6]")
    # nichtlineare Klasse(n) der Zelle (10, 5)
    from mu_run import aut_gens_traces, word_perm
    from nautyutil import orbits_under
    C = json.load(open("classes.json")); tab = {e["name"]: e for e in json.load(open("table.json"))}
    for e in C:
        if e["n"] == 10 and e["k"] == 5 and not tab[e["name"]]["linear"]:
            X = [tuple(w) for w in e["words"]]; index = {w: i for i, w in enumerate(X)}
            perms = [word_perm(p, X, 10, index) for p in aut_gens_traces(X, 10)]
            for p in perms: assert sorted(p) == list(range(len(X)))
            orbs = orbits_under(perms, range(len(X)), lambda g, x: g[x])
            res[e["name"]] = mu_nonlinear(X, 6, f"{e['name']} (nichtlinear, Bahnen {len(orbs)})", sorted(min(o) for o in orbs))
    json.dump(res, open("mu2.json", "w"), indent=1)
    print(f"[mu2 {time.time()-T0:.0f} s]")
