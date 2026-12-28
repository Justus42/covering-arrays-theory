"""W-Schichten an den Extrembeispielen der Kernsuche.

Fuer jedes K (Halbkegelschnitt p = 11, 19; Bogenkern p = 13; sporadischer Fall
p = 17 mit R(Z) > p/4) wird mit wsuche (C, deterministische Seeds) nach
W-Schichten gesucht. Jede gefundene Schicht wird hier unabhaengig geprueft:
(B) fuer alle Sekanten, (G) fuer alle Paare. Dann exakt:
tau_W = |W| - alpha(Konfliktgraph), groesste Ebenenbelegung, Zahl der
verschiedenen Schichten. Heuristische Suche: kein Vollstaendigkeitsanspruch.
Aufruf: python3 wschicht.py <Pfad zu wsuche> [steps] [runs]
"""
import subprocess
import sys
from itertools import combinations
import kern


def ks():
    out = []
    for p in (11, 19):
        QR = {x * x % p for x in range(1, p)}
        f = [pow(x, (p + 1) // 4, p) if x in QR else 0 for x in range(p)]
        out.append((f"Halbkegelschnitt p={p}", p, f))
    out.append(("Bogenkern p=13", 13, [11, 10, 4, 7, 10, 6, 3, 11, 9, 1, 10, 5, 11]))
    out.append(("x^13+6x^5 p=17", 17, [(pow(x, 13, 17) + 6 * pow(x, 5, 17)) % 17 for x in range(17)]))
    return out


def check(W, K, p, d):
    assert len(W) == p + d and len(set(W)) == p + d
    for L in kern.secants(K, p):
        assert len({(L[0] * w[0] + L[1] * w[1] + L[2] * w[2]) % p for w in W}) == p, "(B)"
    Ks = set(K)
    for a, b in combinations(W, 2):
        assert kern.norm(tuple((x - y) % p for x, y in zip(a, b)), p) not in Ks, "(G)"


def tau(W, K, p):
    sec = kern.secants(K, p)
    n = len(W)
    adj = [0] * n
    for i, j in combinations(range(n), 2):
        D = kern.norm(tuple((x - y) % p for x, y in zip(W[i], W[j])), p)
        if any(kern.on(D, L, p) for L in sec):
            adj[i] |= 1 << j
            adj[j] |= 1 << i
    best = [0]

    def mis(cand, size):
        if cand == 0:
            best[0] = max(best[0], size)
            return
        if size + bin(cand).count("1") <= best[0]:
            return
        v = (cand & -cand).bit_length() - 1
        mis(cand & ~(1 << v) & ~adj[v], size + 1)
        mis(cand & ~(1 << v), size)

    mis((1 << n) - 1, 0)
    return n - best[0]


def max_plane(W, p):
    best = 0
    for u in kern.points(p):
        vals = {}
        for w in W:
            v = (u[0] * w[0] + u[1] * w[1] + u[2] * w[2]) % p
            vals[v] = vals.get(v, 0) + 1
        best = max(best, max(vals.values()))
    return best


def main():
    exe = sys.argv[1]
    steps = int(sys.argv[2]) if len(sys.argv) > 2 else 300000
    runs = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    for name, p, f in ks():
        K = kern.graph_K(f, p)
        for d in (2, 3):
            inp = f"{p} {d} {steps} {runs} {p * 10 + d}\n" + "".join(f"{a} {b} {c}\n" for a, b, c in K)
            res = subprocess.run([exe], input=inp, capture_output=True, text=True, check=True).stdout
            layers = set()
            for line in res.splitlines():
                v = list(map(int, line.split()[1:]))
                layers.add(tuple(sorted(tuple(v[i:i + 3]) for i in range(0, len(v), 3))))
            stats = []
            for W in sorted(layers):
                check(list(W), K, p, d)
                stats.append((tau(list(W), K, p), max_plane(W, p)))
            taus = sorted({t for t, _ in stats})
            planes = sorted({m for _, m in stats})
            print(f"{name} d={d}: {len(layers)} Schichten aus {runs} Laeufen; tau in {taus}; "
                  f"groesste Ebenenbelegung in {planes} (|W|={p + d})")


if __name__ == "__main__":
    main()
