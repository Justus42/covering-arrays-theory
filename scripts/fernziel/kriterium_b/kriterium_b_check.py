#!/usr/bin/env python3
"""Kontrollrechnung zu docs/fernziel/claude/R3_TQ_KRITERIUM_B_FABLE.md.

Nur Standardbibliothek, ganzzahlig, kein Zufall. Liest ein Covering Array
CA(N; q, q+2, q) und prueft fuer jede fixierte Spalte die im Bericht
bewiesenen Ungleichungen (Satz 2, 3, 4, 5) exakt per assert.

Aufruf:  python3 kriterium_b_check.py <array> <q>
"""
import sys
from collections import Counter, defaultdict, deque
from itertools import combinations


def load(path, q):
    S = {tuple(map(int, l.split())) for l in open(path) if l.strip()}
    assert all(len(r) == q + 2 and all(0 <= v < q for v in r) for r in S)
    return S


def is_ca(S, q):
    n = q + 2
    return all(len({tuple(r[c] for c in J) for r in S}) == q ** q
               for J in combinations(range(n), q))


def drop(x, j):
    return x[:j] + x[j + 1:]


def drop2(x, i, j):
    return x[:i] + x[i + 1:j] + x[j + 1:]


def gamma(T, k1, O):
    """Kollisionszellen: Summe ueber Flaechen von rho*gamma - u."""
    tot = 0
    for (i, j) in O:
        rows, cols, cnt = defaultdict(set), defaultdict(set), Counter()
        for x in T:
            key = drop2(x, i, j)
            rows[key].add(x[i]); cols[key].add(x[j]); cnt[key] += 1
        tot += sum(len(rows[f]) * len(cols[f]) - cnt[f] for f in cnt)
    return tot


def analyse(S, q, col):
    k1 = q + 1
    b, B = q ** (q - 1), q ** q
    O = list(combinations(range(k1), 2))
    kp = len(O)
    T = [set() for _ in range(q)]
    for r in S:
        T[r[col]].add(drop(r, col))
    s = [len(t) - b for t in T]
    d = sum(s)
    assert d == len(S) - B and min(s) >= 0
    A = set().union(*T)
    mult = Counter(x for t in T for x in t)
    # Linienbelegung von A je Richtung
    lineA = [Counter(drop(x, j) for x in A) for j in range(k1)]
    assert all(len(lineA[j]) == B for j in range(k1))        # A trifft jede Gerade
    P = {x for x in A if mult[x] == 1 and all(lineA[j][drop(x, j)] == 1 for j in range(k1))}
    assert len(P) >= B - (2 * q + 1) * d                     # Kern, #379 (2)
    X = [t & P for t in T]
    r_ = [len(t) - len(x) for t, x in zip(T, X)]
    # --- Satz 4: schichtweise Kollisionsbilanz, Kern- und Nabenanteil
    G_T, G_X = [], []
    for c in range(q):
        g = gamma(T[c], k1, O)
        eps = sum(sum(v - 1 for v in Counter(drop(x, j) for x in T[c]).values()) for j in range(k1))
        holes_in_P = len(P) - len(X[c])
        assert g >= holes_in_P + q * q * s[c] - q * eps
        assert g >= (q - 1) * b - (2 * q + 1) * d - (q + 1) * s[c]
        assert g <= q * kp * s[c]
        gx = gamma(X[c], k1, O)
        assert gx <= g
        G_T.append(g); G_X.append(gx)
    # --- Satz 2: Leiter fuer G = {0..g-1}
    W_not_A = q ** k1 - len(A)
    ladder = []
    for g in range(1, q + 1):
        AG = set().union(*T[:g])
        hit = [{drop(x, j) for x in AG} for j in range(k1)]
        lhsA = lhsG = 0
        # nur Punkte auf getroffenen Geraden haben o > 0
        deg = Counter()
        for j in range(k1):
            for key in hit[j]:
                for v in range(q):
                    deg[key[:j] + (v,) + key[j:]] += 1
        for y, o in deg.items():
            if o > g and y not in AG:
                lhsG += o - g
                if y not in A:
                    lhsA += o - g
        GG = sum(G_T[:g]); sG = sum(s[:g])
        low = g * (q - 1) * b - q * (q + 1) * d
        assert low <= lhsA <= lhsG <= GG <= q * kp * sG
        ladder.append((g, low, lhsA, GG, q * kp * sG))
    # --- Satz 3 und 5: Zweifarbkerne
    stats = []
    for c, e in combinations(range(q), 2):
        R = X[c] | X[e]
        col_ = {x: 0 for x in X[c]}; col_.update({x: 1 for x in X[e]})
        adj = defaultdict(list)
        tau_max = mono = 0
        for (i, j) in O:
            faces = defaultdict(list)
            for x in R:
                faces[drop2(x, i, j)].append(x)
            tau = 0
            for pts in faces.values():
                assert len({p[i] for p in pts}) == len(pts) == len({p[j] for p in pts})  # unabhaengig
                if len(pts) >= 3:
                    tau += 1
                for a, bb in combinations(pts, 2):
                    if col_[a] != col_[bb]:
                        adj[a].append(bb); adj[bb].append(a)
                    else:
                        mono += 1
            tau_max = max(tau_max, tau)
        assert tau_max <= s[c] + s[e]                      # Satz 3 gegen #383 (4)
        # Komponenten des zweifarbigen Graphen
        comp, nc = {}, 0
        for x in R:
            if x in comp:
                continue
            comp[x] = nc; dq = deque([x])
            while dq:
                u = dq.popleft()
                for v in adj[u]:
                    if v not in comp:
                        comp[v] = nc; dq.append(v)
            nc += 1
        odd = 0
        for (i, j) in O:
            faces = defaultdict(list)
            for x in R:
                faces[drop2(x, i, j)].append(x)
            for pts in faces.values():
                odd += sum(1 for a, bb in combinations(pts, 2)
                           if col_[a] == col_[bb] and comp[a] == comp[bb])
        stats.append((len(R), nc, mono, odd, tau_max, s[c] + s[e]))
    # --- Satz 5: Code aus dem Kern
    mu_pts = set()
    for c in range(q):
        for (i, j) in O:
            faces = defaultdict(list)
            for x in X[c]:
                faces[drop2(x, i, j)].append(x)
            for pts in faces.values():
                if len(pts) >= 2:
                    mu_pts.update((c,) + p for p in pts)
    code = {(c,) + x for c in range(q) for x in X[c]} - mu_pts
    n = q + 2
    for (i, j) in combinations(range(n), 2):             # Mindestabstand 3 in [q]^(q+2)
        assert len({drop2(x, i, j) for x in code}) == len(code)
    sphere = q ** n // (q * q + q - 1)                 # Kugelpackung
    bound = q ** (q + 1) // (q + 1)                    # Lemma 5a im Bericht
    assert len(code) <= bound <= sphere
    assert len(mu_pts) + (2 * q + 1) * d >= B - bound
    return dict(col=col, d=d, s=s, r=r_, P=len(P), GT=G_T, GX=G_X, ladder=ladder,
                stats=stats, mu=len(mu_pts), code=len(code), sphere=sphere, bound=bound, kp=kp, b=b, B=B)


def main():
    path, q = sys.argv[1], int(sys.argv[2])
    S = load(path, q)
    print(f"Datei {path}  q={q}  N={len(S)}  CA(Staerke q)={is_ca(S, q)}")
    assert is_ca(S, q)
    for col in range(q + 2):
        R = analyse(S, q, col)
        b = R['b']
        print(f"Spalte {col}: d={R['d']} s={R['s']} r={R['r']} |P|={R['P']}")
        print(f"  Satz4 Gamma(T_c)={R['GT']} Gamma(X_c)={R['GX']} "
              f"Schwelle (q-1)b={(q - 1) * b}")
        print("  Satz2 (g, untere Schranke, Summe(o-g)+ ausserhalb A, Gamma_G, q*k'*s_G): "
              + " ".join(map(str, R['ladder'])))
        st = R['stats']
        agg = [(min(c), max(c)) for c in zip(*st)]
        print(f"  Satz3 Paare={len(st)} Spannweiten (|R|, Komponenten, gleichfarbige Kanten, "
              f"davon auf ungeradem Kreis, max tau_o, s_c+s_c'): {agg}")
        print(f"  Satz5 mu={R['mu']} Code={R['code']} Kugelschranke={R['sphere']} "
              f"Lemma5a={R['bound']} B-Lemma5a={R['B'] - R['bound']} mu+(2q+1)d={R['mu'] + (2 * q + 1) * R['d']}")
    print("ALLE PRUEFUNGEN BESTANDEN")


if __name__ == '__main__':
    main()
