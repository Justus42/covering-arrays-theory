"""Gegenlese Astra (MDS obere Kante p=11), Rang-4-Stichproben.

Eigene Umsetzung von Breitenlemma (alle 55 Normierungen, alle Auswertungen),
Differenzregel, gewichteten Summen und Summenregel (S) als gemeinsamer
Fixpunkt.  Eingabe: Ueberlebendenlisten von Astras rank.cpp (stderr).
Nur Standardbibliothek.
"""
import sys
from itertools import combinations, product
from collections import Counter

p = 11
INV = [0] + [pow(i, -1, p) for i in range(1, p)]


def unpack(x):
    return tuple((int(x) >> (5 * i)) & 31 for i in range(p))


def rank_basis(vecs):
    rows, piv = [], []
    for v in vecs:
        v = list(v)
        for r, c in zip(rows, piv):
            if v[c]:
                f = v[c]
                v = [(a - f * b) % p for a, b in zip(v, r)]
        nz = [i for i in range(p) if v[i]]
        if nz:
            c = nz[0]
            s = INV[v[c]]
            v = [a * s % p for a in v]
            for k in range(len(rows)):
                if rows[k][c]:
                    f = rows[k][c]
                    rows[k] = [(a - f * b) % p for a, b in zip(rows[k], v)]
            rows.append(v)
            piv.append(c)
    return rows, piv


def perms_in_span(basis):
    """Alle Permutationsrichtungen im Spann, normiert auf v(0)=0, v(1)=1."""
    out = set()
    for co in product(range(p), repeat=len(basis)):
        v = [sum(c * b[i] for c, b in zip(co, basis)) % p for i in range(p)]
        if len(set(v)) == p:
            c0 = v[0]
            v = [(a - c0) % p for a in v]
            s = INV[v[1]]
            out.add(tuple(a * s % p for a in v))
    return out


def coords(basis, piv, v):
    """Koordinaten von v (mit v(0)=0 normiert) in der reduzierten Basis."""
    c0 = v[0]
    v = [(a - c0) % p for a in v]
    co = [v[c] for c in piv]
    w = [sum(a * b[i] for a, b in zip(co, basis)) % p for i in range(p)]
    assert w == v
    return co


def breadth(P, basis, piv):
    """Breitenlemma auf P: nichtkonstante Auswertung mit < 7 Werten -> Widerspruch."""
    r = len(basis)
    C = {x: coords(basis, piv, x) for x in P}
    for a, b in combinations(range(p), 2):
        delta = [(bb[b] - bb[a]) % p for bb in basis]   # Auswertung an D=e_b-e_a
        m = next(i for i in range(r) if delta[i])
        norm = {x: [c * INV[(x[b] - x[a]) % p] % p for c in C[x]] for x in P}
        for phi in product(range(p), repeat=r):
            if phi[m] or not any(phi):
                continue
            if phi[next(i for i in range(r) if phi[i])] != 1:
                continue
            vals = {sum(f * c for f, c in zip(phi, norm[x])) % p for x in P}
            if 1 < len(vals) < (p + 3) // 2:
                return (a, b, phi, len(vals))
    return None


def prune(P, D_list, rules, log=None):
    """Gemeinsamer Fixpunkt der Paarregeln. Liefert ueberlebende Paare."""
    P = sorted(P)
    idx = {x: i for i, x in enumerate(P)}
    alive = set(combinations(range(len(P)), 2))
    projP = set()
    for x in P:  # projektive Klassen von P (fuer (S))
        for s in range(1, p):
            projP.add(tuple(a * s % p for a in x))
    changed = True
    rounds = 0
    while changed and alive:
        changed = False
        rounds += 1
        before = len(alive)
        for (a, b) in D_list:
            Z = [tuple(c * INV[(x[b] - x[a]) % p] % p for c in x) for x in P]
            # Konstante so waehlen, dass Z(a)=0: Formen mod Konstanten
            Z = [tuple((c - z[a]) % p for c in z) for z in Z]
            Zset = set(Z)
            if 'diff' in rules:
                cnt = Counter()
                for i, j in alive:
                    w = tuple((u - v) % p for u, v in zip(Z[i], Z[j]))
                    cnt[w] += 1
                    cnt[tuple((-c) % p for c in w)] += 1
                for i, j in list(alive):
                    w = tuple((u - v) % p for u, v in zip(Z[i], Z[j]))
                    if cnt[w] < 2:
                        alive.discard((i, j)); changed = True
            if 'mix' in rules:
                for t in range(2, p):
                    cnt = Counter()
                    imgs = {}
                    for i, j in alive:
                        u = tuple(((1 - t) * x + t * y) % p for x, y in zip(Z[i], Z[j]))
                        v = tuple(((1 - t) * y + t * x) % p for x, y in zip(Z[i], Z[j]))
                        imgs[(i, j)] = (u, v)
                        cnt[u] += 1; cnt[v] += 1
                    need = 3 if (2 * t) % p == 1 else 2
                    for e, (u, v) in imgs.items():
                        bad = any(w not in Zset and cnt[w] < need for w in (u, v))
                        if bad:
                            alive.discard(e); changed = True
        if 'S' in rules:
            while True:
                cov = Counter()
                lines = {}
                for i, j in alive:
                    pts = []
                    for t in range(1, p):
                        w = [(x + t * y) % p for x, y in zip(P[i], P[j])]
                        c0 = w[0]
                        w = [(c - c0) % p for c in w]
                        nz = next(k for k in range(p) if w[k])
                        s = INV[w[nz]]
                        w = tuple(c * s % p for c in w)
                        pts.append(w)
                    lines[(i, j)] = pts
                    for w in pts:
                        cov[w] += 1
                kill = [e for e, pts in lines.items()
                        if any(w not in projP and cov[w] == 1 for w in pts)]
                if not kill:
                    break
                for e in kill:
                    alive.discard(e)
                changed = True
        if log is not None:
            log.append(len(alive))
    return alive


ALLD = list(combinations(range(p), 2))


def analyse(name, P, basis, piv, out):
    n = len(P)
    br = breadth(P, basis, piv)
    res = {'n': n, 'breite': 'faellt' if br else 'besteht'}
    for rules in (('diff',), ('mix',), ('S',), ('diff', 'mix', 'S')):
        log = []
        alive = prune(P, ALLD, rules, log)
        res['+'.join(rules)] = len(alive)
    out.append((name, res))
    return res


def survivors(paths):
    res = []
    for path in paths:
        with open(path, encoding='ascii') as fh:
            for line in fh:
                tag, *packed = line.split()
                assert tag == 'survivor'
                res.append([unpack(x) for x in packed])
    return res


def main():
    out = []
    # (1) Astras zwei Ueberlebende, vollstaendig unabhaengig
    surv = survivors(sys.argv[1:])
    print('Ueberlebende aus rank.cpp:', len(surv))
    for k, S in enumerate(surv):
        basis, piv = rank_basis(S)
        P = perms_in_span(basis)
        assert P == set(S), 'Liste ist nicht die volle Permutationsmenge'
        fp = 0
        for v in P:
            e = 0
            for c in v:
                e = e * p + c
            fp ^= (e * 0x9E3779B97F4A7C15) % (1 << 64)
        print(f'Ueberlebender {k}: Rang {len(basis)}, |P|={len(P)} (Liste vollstaendig),'
              f' Anker y={S[1]}, Fingerabdruck {fp:016x}')
        # Vergleich mit Astras slice.py: nur D=e1-e0, nur gewichtete Summen
        log = []
        prune(P, [(0, 1)], ('mix',), log)
        print('  nur D=e1-e0, gewichtete Summen, Paare je Runde:', log)
        r = analyse(f'Ueberlebender {k}', P, basis, piv, out)
        print('  ', r)
    # (2) Monomraeume span{x^a: a in T}, |T|=4, 1<=a<=9
    big = low = 0
    for T in combinations(range(1, 10), 4):
        basis0 = [[pow(i, a, p) for i in range(p)] for a in T]
        basis, piv = rank_basis(basis0)
        P = perms_in_span(basis)
        if len(P) < 10:
            continue
        basis, piv = rank_basis(sorted(P))   # U = Spann von P selbst
        if len(basis) != 4:
            low += 1
            continue
        big += 1
        r = analyse('x^' + ','.join(map(str, T)), P, basis, piv, out)
        print('Monomraum', T, r)
    print('Monomraeume mit >= 10 Permutationsrichtungen und Rang 4:', big,
          '(Rang < 4 uebersprungen:', low, ')')
    tot = [r for _, r in out if r['diff+mix+S'] > 0 or r['breite'] == 'besteht']
    print('Faelle mit bestandenem Breitentest:', sum(r['breite'] == 'besteht' for _, r in out),
          '; Faelle mit Restpaaren nach Fixpunkt:', sum(r['diff+mix+S'] > 0 for _, r in out))
    # (3) Positivkontrolle der Paarregeln: P = alle normierten Punkte eines
    #     vollen Teilraums (keine Punkte ausserhalb), es darf nichts fallen.
    basis = [[0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]]
    full = set()
    for a in range(p):
        full.add(tuple([0, 1, a] + [0] * 8))
    alive = prune(full, [(0, 1)], ('diff', 'mix'))
    print('Positivkontrolle (affine Gerade, alles erlaubt): Paare',
          len(alive), 'von', p * (p - 1) // 2)


if __name__ == '__main__':
    main()
