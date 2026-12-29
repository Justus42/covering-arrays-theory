#!/usr/bin/env python3
r"""Lemma Z, Zwei-Blatt-Klasse: kleine Rechnungen zur Orientierung (Opus, 29.12.2026).

Modell. C = {x in F_p^n : sum x_i = 0, sum t_i x_i = 0}, t_i = 0..n-1 (MDS [n,n-2,3];
fuer n < p ein Schnitt mit n freien Achsen). y_I = (e_i - e_j)/(t_i - t_j), Syndrom (0,1).
Die Punkte von y+C werden als y* + w, w in C, y* = y_{01}, gespeichert; dann ist
x ~ w genau dann, wenn w = x + delta_I, delta_I = y_I - y* in C.
B ist Teilmenge von C, A = B + Delta (minimal; groesseres A aendert tau - c nicht nach oben,
siehe Dokument §2). Konflikte (Abstand 1 oder 2) laufen nur zwischen A und C \ B.

Gerechnet wird je Instanz:
  c       = |A| - |B|
  tau     = exakte minimale Knotenueberdeckung (Hopcroft-Karp, Koenig)
  blatt   = min(|A|, |C\B|)                     (Methode von Satz 1 in einem Schnitt)
  kern    = min_s |{w in A: u(w) < s}| + |{x notin B: max_I u(x+delta_I) >= s}|
            (Potentialform Satz M mit h = 1[u >= s], ganzzahlig)
  phi_u   = c + sum_{x notin B} max_I u(x+delta_I)   (Satz M mit h = u, gebrochen)
  Identitaeten (M1) Kanten = d c, (M2) sum_{x notin B} mean_I u(x+delta_I) = sum_w u(1-u).
"""
import itertools
import random
import sys
from collections import deque
from fractions import Fraction

import numpy as np


class Code:
    def __init__(self, p, n):
        self.p, self.n = p, n
        t = list(range(n))
        k = n - 2
        self.k = k
        N = p ** k
        self.N = N
        dig = np.zeros((N, k), dtype=np.int64)
        tmp = np.arange(N, dtype=np.int64)
        for c in range(k):
            dig[:, c] = tmp % p
            tmp //= p
        self.dig = dig
        self.pw = (p ** np.arange(k)).astype(np.int64)
        s0 = dig.sum(1) % p
        s1 = (dig * np.array(t[:k], dtype=np.int64)).sum(1) % p
        ta, tb = t[k], t[k + 1]
        inv = pow((ta - tb) % p, p - 2, p)
        xa = ((-s1 + tb * s0) * inv) % p
        xb = (-s0 - xa) % p
        self.full = np.concatenate([dig, xa[:, None], xb[:, None]], axis=1)
        assert np.all(self.full.sum(1) % p == 0)
        assert np.all((self.full * np.array(t)).sum(1) % p == 0)
        ys = []
        for i, j in itertools.combinations(range(n), 2):
            v = np.zeros(n, dtype=np.int64)
            w = pow((t[i] - t[j]) % p, p - 2, p)
            v[i] = w
            v[j] = (-w) % p
            ys.append(v)
        ystar = ys[0]
        self.ystar = ystar
        self.d = len(ys)
        nb = np.empty((N, self.d), dtype=np.int64)
        nbm = np.empty((N, self.d), dtype=np.int64)
        for I, v in enumerate(ys):
            dl = (v - ystar) % p
            assert dl.sum() % p == 0 and (dl * np.array(t)).sum() % p == 0
            nb[:, I] = (((dig + dl[:k]) % p) * self.pw).sum(1)
            nbm[:, I] = (((dig - dl[:k]) % p) * self.pw).sum(1)
        self.nb = nb      # x -> w = x + delta_I
        self.nbm = nbm    # w -> x = w - delta_I
        self.fullA = (self.full + ystar) % p   # volle Vektoren der Punkte y* + w


def hopcroft_karp(adj, nl, nr):
    INF = 1 << 30
    ml = [-1] * nl
    mr = [-1] * nr
    # gierige Startpaarung
    for u in range(nl):
        for v in adj[u]:
            if mr[v] < 0:
                ml[u] = v
                mr[v] = u
                break
    while True:
        dist = [INF] * nl
        q = deque()
        for u in range(nl):
            if ml[u] < 0:
                dist[u] = 0
                q.append(u)
        found = False
        while q:
            u = q.popleft()
            for v in adj[u]:
                w = mr[v]
                if w < 0:
                    found = True
                elif dist[w] == INF:
                    dist[w] = dist[u] + 1
                    q.append(w)
        if not found:
            break
        it = [0] * nl

        def dfs(u0):
            stack = [u0]
            path = []
            while stack:
                u = stack[-1]
                if it[u] < len(adj[u]):
                    v = adj[u][it[u]]
                    it[u] += 1
                    w = mr[v]
                    if w < 0:
                        # Pfad umlegen
                        path.append((u, v))
                        for (a, b) in path:
                            ml[a] = b
                            mr[b] = a
                        return True
                    if dist[w] == dist[u] + 1:
                        path.append((u, v))
                        stack.append(w)
                else:
                    dist[u] = INF
                    stack.pop()
                    if path:
                        path.pop()
            return False

        for u in range(nl):
            if ml[u] < 0:
                dfs(u)
    return sum(1 for u in range(nl) if ml[u] >= 0)


def analyse(code, B):
    d = code.d
    B = np.asarray(B, dtype=bool)
    A = np.zeros(code.N, dtype=bool)
    A[code.nb[B].ravel()] = True
    nB, nA = int(B.sum()), int(A.sum())
    c = nA - nB
    # u-Zaehler: cntB[w] = #{I : w - delta_I in B}
    cntB = B[code.nbm].sum(1)
    cntB = np.where(A, cntB, 0)
    # (M1) Kanten A -- C\B
    edges = int(((~B[code.nbm]) & A[:, None]).sum())
    # (M2) in ganzen Zahlen mal d^2
    notB = ~B
    lhs = int(cntB[code.nb[notB]].sum()) * d           # sum_x sum_I cntB(x+d_I) * d
    rhs = int((cntB * (d - cntB)).sum()) * d            # sum_w cntB (d - cntB) * d
    m2 = (lhs == rhs)
    m2_le_c = Fraction(rhs, d ** 3) <= c
    # tau exakt
    left = np.flatnonzero(A)
    right = np.flatnonzero(notB)
    rpos = -np.ones(code.N, dtype=np.int64)
    rpos[right] = np.arange(len(right))
    adj = []
    for w in left:
        xs = code.nbm[w]
        xs = xs[notB[xs]]
        adj.append([int(rpos[x]) for x in np.unique(xs)])
    tau = hopcroft_karp(adj, len(left), len(right)) if len(left) and len(right) else 0
    blatt = min(nA, int(notB.sum()))
    # Potential h = u
    maxu = cntB[code.nb].max(1)            # fuer jedes x: max_I cntB(x+delta_I)
    conf = notB & (maxu > 0)
    phi_u = Fraction(c) + Fraction(int(maxu[conf].sum()), d)
    # Potential h = 1[u >= s], ganzzahlig
    kern = None
    kern_s = None
    for s in sorted(set(int(v) for v in cntB[A])) + [d + 1]:
        cost = int((A & (cntB < s)).sum()) + int((notB & (maxu >= s)).sum())
        if kern is None or cost < kern:
            kern, kern_s = cost, s
    # Harnack-Quotient max/mean auf C\B (nur Konfliktpunkte)
    meanu = cntB[code.nb].sum(1)
    harn = 0.0
    if conf.any():
        harn = float((maxu[conf] * d / meanu[conf]).max())
    # scharfe Kanten: u(w) >= 3/4 und v(x) <= 1/4
    v = A[code.nb].sum(1)                  # d * v(x)
    sharp = 0
    for w in left:
        if 4 * cntB[w] >= 3 * d:
            xs = code.nbm[w]
            xs = xs[notB[xs]]
            sharp += int((4 * v[xs] <= d).sum())
    nconf = int((notB & A[code.nb].any(1)).sum())
    triv = min(nA, nconf)            # triviale Ueberdeckungen: ganz A oder alle Konfliktpunkte in C\B
    return dict(nB=nB, nA=nA, c=c, tau=tau, triv=triv, blatt=blatt, kern=kern, kern_s=kern_s,
                phi_u=phi_u, edges_ok=(edges == d * c), m2=m2, m2_le_c=m2_le_c,
                harn=harn, sharp=sharp)


def fmt(r):
    if r["c"] == 0:
        return f"|B|={r['nB']} c=0 tau={r['tau']}"
    c = r["c"]
    return (f"|B|={r['nB']:>6} c={c:>6} tau={r['tau']:>6} tau/c={r['tau']/c:6.3f} "
            f"blatt/c={r['blatt']/c:7.3f} kern/c={r['kern']/c:6.3f} phi_u/c={float(r['phi_u'])/c:6.3f} "
            f"harnack={r['harn']:6.2f} scharf={r['sharp']} trivial={'ja' if r['tau'] == r['triv'] else 'nein'} M1={'ok' if r['edges_ok'] else 'F'} "
            f"M2={'ok' if (r['m2'] and r['m2_le_c']) else 'F'}")


def schwelle(code, ones, coords):
    phi = np.zeros(code.p, dtype=np.int64)
    phi[list(ones)] = 1
    return phi[code.full[:, coords]].sum(1)


def nullen(full):
    return (full == 0).sum(1)


def familie_schwelle(code, label):
    p, n = code.p, code.n
    ones = range(1, (p - 1) // 2 + 1)
    S = schwelle(code, ones, list(range(n - 2)))
    ok = True
    print(f"[{label}] Schwelle S = sum_(i<n-2) phi(x_i), |phi^-1(1)| = {(p-1)//2}")
    for t in range(0, n - 2):
        r = analyse(code, S <= t)
        ok &= r["edges_ok"] and r["m2"] and r["m2_le_c"] and r["tau"] <= r["kern"] and r["c"] <= r["tau"]
        print(f"  t={t}: " + fmt(r))
    return ok


def familie_nullen(code, label):
    p, n = code.p, code.n
    z = nullen(code.full)
    zA = nullen(code.fullA)
    ok = True
    print(f"[{label}] Nullstellen-Schwelle B = {{z(x) <= t}}")
    for t in range(1, n - 2):
        B = z <= t
        A = np.zeros(code.N, dtype=bool)
        A[code.nb[B].ravel()] = True
        a_ok = np.array_equal(A, zA <= t + 2)
        r = analyse(code, B)
        ok &= a_ok and r["edges_ok"] and r["m2"] and r["m2_le_c"] and r["tau"] <= r["kern"] and r["c"] <= r["tau"]
        print(f"  t={t}: A=B+Y = {{z<=t+2}}: {'ja' if a_ok else 'NEIN'}; " + fmt(r))
    return ok


def suche(code, label, schritte, starts, seed):
    """Bergsteigen auf tau/c (Einzelpunkt-Flips), Quotient kern/tau wird mitgefuehrt."""
    rng = random.Random(seed)
    best = (0.0, None)
    worst_kern = 0.0
    worst_phi = 0.0
    n_eval = 0
    for st in range(starts):
        rho = rng.choice([0.02, 0.05, 0.1, 0.3, 0.5, 0.7])
        B = np.array([rng.random() < rho for _ in range(code.N)], dtype=bool)
        r = analyse(code, B)
        n_eval += 1
        cur = r["tau"] / r["c"] if r["c"] else 0.0
        for _ in range(schritte):
            i = rng.randrange(code.N)
            B[i] = not B[i]
            r2 = analyse(code, B)
            n_eval += 1
            if r2["c"]:
                worst_kern = max(worst_kern, r2["kern"] / r2["tau"])
                worst_phi = max(worst_phi, float(r2["phi_u"]) / r2["tau"])
            val = r2["tau"] / r2["c"] if r2["c"] else 0.0
            if val >= cur:
                cur = val
                if val > best[0]:
                    best = (val, (r2["c"], r2["tau"], r2["nB"]))
            else:
                B[i] = not B[i]
    print(f"[{label}] Suche: {starts} Starts x {schritte} Schritte ({n_eval} Auswertungen), seed {seed}")
    print(f"  groesstes tau/c = {best[0]:.3f} bei (c, tau, |B|) = {best[1]}")
    print(f"  groesstes kern/tau = {worst_kern:.3f}, groesstes phi_u/tau = {worst_phi:.3f} ueber alle Zustaende")
    return True


def psi_suche(code, label, schritte, starts, seed):
    """Bergsteigen auf Psi/c, Psi = sum_{x notin B} max_I u(x+delta_I) (zweiter Term von phi_u)."""
    rng = random.Random(seed)
    d = code.d

    def psi(B):
        A = np.zeros(code.N, dtype=bool)
        A[code.nb[B].ravel()] = True
        c = int(A.sum() - B.sum())
        cntB = np.where(A, B[code.nbm].sum(1), 0)
        return c, Fraction(int(cntB[code.nb].max(1)[~B].sum()), d)

    best, info = Fraction(0), None
    for st in range(starts):
        rho = rng.choice([0.01, 0.05, 0.2, 0.5, 0.8, 0.95])
        B = np.array([rng.random() < rho for _ in range(code.N)], dtype=bool)
        c, s = psi(B)
        cur = s / c if c else Fraction(0)
        for _ in range(schritte):
            i = rng.randrange(code.N)
            B[i] = not B[i]
            c, s = psi(B)
            val = s / c if c else Fraction(0)
            if val >= cur:
                cur = val
                if val > best:
                    best, info = val, (c, str(s), int(B.sum()))
            else:
                B[i] = not B[i]
    print(f"[{label}] Psi-Suche: {starts} x {schritte}, seed {seed}: groesstes Psi/c = {float(best):.4f} "
          f"bei (c, Psi, |B|) = {info}")
    return True


def u_suche(code, label, schritte, starts, seed):
    """Bergsteigen auf kern/tau (Versuch, Beobachtung U zu brechen)."""
    rng = random.Random(seed)
    best, info, n_eval, gleich, nontriv = 0.0, None, 0, 0, 0
    for st in range(starts):
        rho = rng.choice([0.05, 0.2, 0.5, 0.8])
        B = np.array([rng.random() < rho for _ in range(code.N)], dtype=bool)
        r = analyse(code, B)
        cur = r["kern"] / r["tau"] if r["tau"] else 1.0
        for _ in range(schritte):
            i = rng.randrange(code.N)
            B[i] = not B[i]
            r = analyse(code, B)
            n_eval += 1
            gleich += (r["kern"] == r["tau"])
            nontriv += (r["tau"] < r["triv"])
            val = r["kern"] / r["tau"] if r["tau"] else 1.0
            if val >= cur:
                cur = val
                if val > best:
                    best, info = val, (r["c"], r["tau"], r["kern"], r["nB"])
            else:
                B[i] = not B[i]
    print(f"[{label}] U-Suche: {starts} x {schritte}, seed {seed}: kern = tau in {gleich}/{n_eval} Zustaenden, "
          f"Optimum nichttrivial in {nontriv}; groesstes kern/tau = {best:.4f} bei (c, tau, kern, |B|) = {info}")
    return True


def strukturiert(code, label, versuche, seed):
    """Zufaellige gewichtete Schwellen, aufgeraeuhte Raender, Vereinigungen, duenne Zufallsmengen."""
    rng = np.random.default_rng(seed)
    n = code.n
    gleich, worst, worst_r, nontriv = 0, 1.0, 0.0, 0
    for trial in range(versuche):
        W = rng.integers(0, 3, size=(n, code.p))
        coords = rng.choice(n, size=int(rng.integers(2, n + 1)), replace=False)
        S = sum(W[i][code.full[:, i]] for i in coords)
        t = int(rng.integers(S.min(), S.max() + 1))
        B = S <= t
        mode = trial % 4
        if mode == 1:
            layer = (S >= t - 1) & (S <= t + 1)
            B = B ^ (layer & (rng.random(code.N) < 0.3))
        elif mode == 2:
            B = B | ((code.full == 0).sum(1) >= 3)
        elif mode == 3:
            B = rng.random(code.N) < [0.001, 0.01, 0.05][trial % 3]
        r = analyse(code, B)
        if r["tau"]:
            gleich += (r["kern"] == r["tau"])
            nontriv += (r["tau"] < r["triv"])
            worst = max(worst, r["kern"] / r["tau"])
            worst_r = max(worst_r, r["tau"] / r["c"])
        else:
            gleich += 1
    print(f"[{label}] strukturiert: {versuche} Mengen, seed {seed}: kern = tau in {gleich}/{versuche}, "
          f"Optimum nichttrivial in {nontriv}, groesstes kern/tau = {worst:.4f}, groesstes tau/c = {worst_r:.4f}")
    return True


def main():
    ok = True
    for (p, n) in [(5, 5), (7, 7), (11, 6), (11, 7)]:
        code = Code(p, n)
        label = f"p={p} n={n} |C|={code.N} d={code.d}"
        ok &= familie_schwelle(code, label)
        ok &= familie_nullen(code, label)
    for (p, n, schritte, starts, seed) in [(5, 5, 400, 6, 1), (7, 5, 300, 4, 2), (7, 6, 120, 3, 3)]:
        code = Code(p, n)
        ok &= suche(code, f"p={p} n={n} |C|={code.N} d={code.d}", schritte, starts, seed)
    for (p, n, schritte, starts, seed) in [(7, 4, 1500, 10, 3), (7, 5, 1500, 10, 4), (11, 4, 1500, 10, 5)]:
        code = Code(p, n)
        ok &= psi_suche(code, f"p={p} n={n} |C|={code.N} d={code.d}", schritte, starts, seed)
    for (p, n, schritte, starts, seed) in [(5, 4, 300, 8, 13), (7, 4, 300, 8, 14), (5, 5, 300, 8, 11),
                                           (7, 5, 300, 8, 12), (11, 5, 300, 8, 15)]:
        code = Code(p, n)
        ok &= u_suche(code, f"p={p} n={n} |C|={code.N} d={code.d}", schritte, starts, seed)
    for (p, n, versuche, seed) in [(11, 6, 40, 5), (7, 7, 40, 6), (13, 6, 40, 7)]:
        code = Code(p, n)
        ok &= strukturiert(code, f"p={p} n={n} |C|={code.N} d={code.d}", versuche, seed)
    print("klein:", "ok" if ok else "FEHLER")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
