"""Teil B, Programm 1 (Treiber für mu.c): mu(X) für jede Klasse X der (10, 9^(t-1), 12-t)_9-Codes, t = 4..7
(Vertreter aus classes.json, d. h. aus den Ketten). Anker = Bahnvertreter der Codewörter unter Aut(X)
(Erzeuger von nauty/Traces, Bahnen per Union-Find). Zusätzlich: Kandidatenzahl (Wörter mit <= t-1
Übereinstimmungen mit allen Codewörtern) mit cand2 = 0, also m(w) >= 1 für alle w (sonst wäre mu = 0)."""
import json, subprocess, time, re
from math import comb
from species import code_graph
from nautyutil import run, orbits_under
from step import run_cand2

q = 9

def aut_gens_traces(words, n):
    N = len(words)
    nv, adj, cells = code_graph(words, n, q)
    out = run(nv, adj, cells, "x", traces=True)
    gens = []
    buf, lines = None, []
    for line in out.splitlines():           # Traces: "Gen(A) #i: (..)(..)" mit eingerückten Fortsetzungszeilen
        if line.startswith("Gen"):
            if buf: lines.append(buf)
            buf = line.split(":", 1)[1]
        elif line.startswith(" ") and not re.search("[A-Za-z]", line) and buf is not None: buf += " " + line
        else:
            if buf: lines.append(buf)
            buf = None
    if buf: lines.append(buf)
    for g in lines:
        p = list(range(nv))
        for cyc in re.findall(r"\(([0-9 ]+)\)", g):
            c = list(map(int, cyc.split()))
            for i in range(len(c)): p[c[i]] = c[(i + 1) % len(c)]
        gens.append(p)
    return gens

def word_perm(p, words, n, index):
    """Bild jedes Codeworts unter dem Graphautomorphismus p (Prüfung, dass es wieder ein Codewort ist)."""
    N = len(words); cm = [None] * n; sm = [[None] * q for _ in range(n)]
    for i in range(n):
        for s in range(q):
            v = p[N + i * q + s] - N; i2, s2 = divmod(v, q); cm[i] = i2; sm[i][s] = s2
    img = []
    for w in words:
        out = [0] * n
        for i, s in enumerate(w): out[cm[i]] = sm[i][s]
        img.append(index[tuple(out)])
    return img

def main():
    C = json.load(open("classes.json"))
    res = {}
    T0 = time.time()
    for e in C:
        if e["n"] != 10 or e["k"] < 3: continue
        t = e["k"] + 1; X = [tuple(w) for w in e["words"]]; n = 10
        cands, st = run_cand2(X, q, n, t - 1)
        index = {w: i for i, w in enumerate(X)}
        gens = aut_gens_traces(X, n)
        perms = [word_perm(p, X, n, index) for p in gens]
        orbs = orbits_under(perms, range(len(X)), lambda g, x: g[x])
        anchors = sorted(min(o) for o in orbs)
        inp = f"{n} {t} {len(X)}\n" + "\n".join(" ".join(map(str, w)) for w in X) + f"\n{len(anchors)} " + " ".join(map(str, anchors)) + "\n"
        s = time.time()
        out = subprocess.run(["./mu"], input=inp, capture_output=True, text=True, check=True).stdout
        mu = int(re.search(r"mu=(\d+)", out).group(1))
        hist = re.findall(r"m=(\d+): (\d+)", out)
        print(f"t={t} X={e['name']} : Kandidaten (<= {t-1} Übereinst.) {len(cands)}; "
              f"Aut-Erzeuger {len(gens)}, Codewort-Bahnen {len(orbs)}; Wörter {out.split('Woerter=')[1].split()[0]}; "
              f"mu = {mu}; kleinste m: {', '.join(f'{a} ({b})' for a, b in hist[:4])}  [{time.time()-s:.0f} s]", flush=True)
        assert len(cands) == 0
        res[e["name"]] = {"t": t, "mu": mu, "orbits": len(orbs), "hist": hist[:6]}
    json.dump(res, open("mu1.json", "w"), indent=1)
    print(f"[mu_run {time.time()-T0:.0f} s]")

if __name__ == "__main__":
    main()
