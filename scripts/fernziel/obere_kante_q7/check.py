#!/usr/bin/env python3
"""Unabhaengige Pruefung eines Zeugen aus encode.py (importiert encode.py nicht).

Eingabe: Datei mit einem Codewort je Zeile (Ziffern 0..q-1), Kopfzeile
'# q=.. n=.. t=.. R=.. rule=..'.  Geprueft wird direkt an den Woertern (rohe
Abstaende, ohne die Variablen der Kodierung):
  1. c0 = 0^n enthalten, alle Woerter verschieden, Traegergroessen 5..R+4,
     Anzahl je Traeger = Gewichtsverteilung des MDS-Codes (Schalen vollstaendig).
  2. Paarweise Uebereinstimmung <= t-1 = n-5 (Abstand >= 5), Vollvergleich.
  3. Fuer jedes Wort x mit 2 <= d(x, c0) <= R+1: Abstand zu C (<= 3, Ueberdeckungs-
     radius), Tripelsystem T(x) packend, Restgraph Lambda(x) = disjunkte Kreise
     (Grad 0 oder 2 an jedem Punkt), Zyklentypen und l(x).
  4. (R >= 2) Huellen: fuer jedes x in X_2(c0) und jedes Paar {a,b} in Lambda(x) ist
     x^(ab) ein Loch von C^(ab); um das Loch liegen genau C(q,2) Codewoerter im
     Abstand 2, eines je Spaltenpaar, und im q x q-Feld (Werte in a, b) ist jede
     Zeile und jede Spalte ein Matching mit (q-1)/2 Kanten (Folgerung T1, Raum-Gestalt).
Ausgabe: eine Zeile je Pruefpunkt und Statistik; Rueckgabewert 0 nur, wenn alles gilt.
"""
import sys
from collections import Counter
from itertools import combinations, product
from math import comb

import numpy as np


def read(path):
    hdr, words = {}, []
    for line in open(path):
        line = line.strip()
        if line.startswith('#'):
            for tok in line[1:].split():
                k, v = tok.split('=')
                hdr[k] = v
        elif line:
            words.append(tuple(int(ch) for ch in line))
    return hdr, words


def mds_shell(q, n, t, k):
    d = n - t + 1
    return sum((-1) ** j * comb(k, j) * (q ** (k - d + 1 - j) - 1) for j in range(k - d + 1)) if k >= d else 0


def cycles(edges, verts):
    adj = {v: [] for v in verts}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    seen, out = set(), []
    for v in verts:
        if v in seen or not adj[v]:
            continue
        comp, stack = [], [v]
        seen.add(v)
        while stack:
            u = stack.pop()
            comp.append(u)
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        out.append(len(comp))
    return tuple(sorted(out))


def main(path):
    hdr, W = read(path)
    q, n, t, R = int(hdr['q']), int(hdr['n']), int(hdr['t']), int(hdr['R'])
    rule = hdr.get('rule', 'True') == 'True'   # Lemma-T-Regel nur fuer n = q+2
    ok = True

    def fail(msg):
        nonlocal ok
        ok = False
        print('FEHLER', msg)

    C = np.array(W, dtype=np.int16)
    N = len(W)
    print(f"Zeuge {path.split('/')[-1]}: q={q} n={n} t={t} R={R}, {N} Woerter")
    # 1
    if tuple([0] * n) not in set(W):
        fail('c0 fehlt')
    if len(set(W)) != N:
        fail('doppelte Woerter')
    maxk = min(n, R + 4)
    cnt = Counter(frozenset(i for i in range(n) if w[i]) for w in W)
    for S, c in cnt.items():
        k = len(S)
        if k == 0:
            continue
        if not 5 <= k <= maxk or c != mds_shell(q, n, t, k):
            fail(f'Traeger {sorted(S)}: {c} Woerter')
    for k in range(5, maxk + 1):
        exp = comb(n, k) if mds_shell(q, n, t, k) > 0 else 0
        got = sum(1 for S in cnt if len(S) == k)
        if got != exp:
            fail(f'Schale {k}: {got} Traeger statt {exp}')
    print(f"  1. Schalen: " + ', '.join(f"k={k}: {sum(c for S, c in cnt.items() if len(S) == k)}"
                                        for k in range(5, maxk + 1)) + (' ok' if ok else ''))
    # 2
    maxag = 0
    for i0 in range(0, N, 512):
        blk = C[i0:i0 + 512]
        ag = (blk[:, None, :] == C[None, :, :]).sum(-1)
        for ii in range(len(blk)):
            ag[ii, i0 + ii] = 0
        maxag = max(maxag, int(ag.max()))
    if maxag > t - 1:
        fail(f'Uebereinstimmung {maxag} > {t-1}')
    print(f"  2. max. Uebereinstimmung zweier Woerter: {maxag} (zulaessig <= {t-1})")
    # 3
    SYM = list(range(1, q))
    stat = Counter()
    ells = {}
    ctypes = {}
    x2c0 = {}
    for h in range(2, R + 2):
        for D0 in combinations(range(n), h):
            vs = list(product(SYM, repeat=h))
            X = np.zeros((len(vs), n), dtype=np.int16)
            X[:, list(D0)] = np.array(vs)
            dist = (X[:, None, :] != C[None, :, :]).sum(-1)
            for wi in range(len(vs)):
                row = dist[wi]
                dm = int(row.min())
                if dm > 3:
                    if rule:
                        fail(f'Wort {X[wi]} im Abstand {dm} > 3')
                    stat[(h, dm)] += 1
                    continue
                stat[(h, dm)] += 1
                if dm <= 1:
                    continue
                x = X[wi]
                T = [frozenset(np.nonzero(C[ci] != x)[0].tolist()) for ci in np.nonzero(row == 3)[0]]
                if dm == 2:
                    ci = np.nonzero(row == 2)[0]
                    if len(ci) != 1:
                        fail('zwei Codewoerter im Abstand 2')
                    pair = frozenset(np.nonzero(C[ci[0]] != x)[0].tolist())
                    P = [p for p in range(n) if p not in pair]
                    if any(tr & pair for tr in T):
                        fail('Tripel trifft das Paar')
                else:
                    P = list(range(n))
                for a, b in combinations(T, 2):
                    if len(a & b) > 1:
                        fail('Tripel nicht packend')
                cov = {frozenset(e) for tr in T for e in combinations(sorted(tr), 2)}
                lam = [e for e in combinations(P, 2) if frozenset(e) not in cov]
                deg = Counter(v for e in lam for v in e)
                if rule and any(dg not in (0, 2) for dg in deg.values()):
                    fail(f'Restgrad nicht 0/2 bei x={x.tolist()}')
                ct = cycles(lam, P)
                ell = sum(ct)
                key = (h, dm)
                ells.setdefault(key, Counter())[ell] += 1
                ctypes.setdefault(key, Counter())[ct] += 1
                if h == 2:
                    x2c0[tuple(x.tolist())] = (P, lam)
    for key in sorted(stat):
        h, dm = key
        line = f"  3. d(x,c0)={h}, d(x,C)={dm}: {stat[key]} Woerter"
        if key in ells:
            tot = sum(ells[key].values())
            mean = sum(l * c for l, c in ells[key].items()) / tot
            line += f"; l-Verteilung {dict(sorted(ells[key].items()))}, Mittel {mean:.4f}"
            line += f"; Kreistypen {dict(sorted(ctypes[key].items()))}"
        print(line)
    # 4
    if R >= 2 and rule:
        nh = 0
        for xt, (P, lam) in x2c0.items():
            x = np.array(xt)
            for a, b in lam:
                rest = [p for p in range(n) if p not in (a, b)]
                Dr = (C[:, rest] != x[rest]).sum(-1)
                if (Dr <= 1).any():
                    fail('kein Loch')
                around = np.nonzero(Dr == 2)[0]
                pairs = [tuple(np.array(rest)[np.nonzero(C[ci, rest] != x[rest])[0]].tolist()) for ci in around]
                if len(around) != comb(q, 2) or len(set(pairs)) != comb(q, 2):
                    fail(f'Loch: {len(around)} Codewoerter im Abstand 2')
                rows, cols = {}, {}
                cells = Counter()
                for ci, pr in zip(around, pairs):
                    rows.setdefault(int(C[ci, a]), []).append(pr)
                    cols.setdefault(int(C[ci, b]), []).append(pr)
                    cells[(int(C[ci, a]), int(C[ci, b]))] += 1
                if max(cells.values()) > 1:
                    fail('Zelle doppelt')
                for grp in list(rows.values()) + list(cols.values()):
                    pts = [p for pr in grp for p in pr]
                    if len(grp) != (q - 1) // 2 or len(set(pts)) != len(pts):
                        fail('Zeile/Spalte kein Matching der Groesse (q-1)/2')
                if len(rows) != q or len(cols) != q:
                    fail('Feld nicht voll belegt in Zeilen/Spalten')
                nh += 1
        print(f"  4. Huellen: {nh} Loecher x^(ab) um X_2(c0) geprueft (Raum-Gestalt)")
    print('  GESAMT:', 'ok' if ok else 'FEHLER')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(max(main(p) for p in sys.argv[1:]))
