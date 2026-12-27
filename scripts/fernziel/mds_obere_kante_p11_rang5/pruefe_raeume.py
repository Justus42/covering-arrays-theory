"""Unabhaengige Nachpruefung der Kandidatenraeume aus rang5.c (Zeilen "RAUM k i1 i2 ...").

Getrennt geschrieben, nur Standardbibliothek.  Fuer jeden Raum:
  1. Permutationen aus ihren lexikographischen Codes, Rang des Spanns.
  2. Alle Permutationsrichtungen des Spanns ueber 11^r Koeffizienten; Vergleich mit der Liste.
  3. Bahnen ueber die Formel i -> (g(si+t)-g(t))/(g(s+t)-g(t)), g in {y, y^-1} (kleinster Code);
     Kandidaten und zulaessige Paare relativ zum Anker k.
  4. Fixpunkt: Differenzregel, gewichtete Summen (alle 55 Normierungen, t = 2..10),
     Summenregel (S), Grad >= 9.  Danach Rang und volle Breite der Ueberlebenden.
"""
import sys
from itertools import combinations, permutations, product
from collections import Counter

p = 11
INV = [0] + [pow(i, -1, p) for i in range(1, p)]
PERMS = [(0, 1) + t for t in permutations(range(2, p))]
CODE = {v: i for i, v in enumerate(PERMS)}


def rref(vecs):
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


def normperm(v):
    c0 = v[0]
    v = [(a - c0) % p for a in v]
    s = INV[v[1]]
    return tuple(a * s % p for a in v)


def orbit_min(y):
    """kleinster Code in der Paarbahn von (id, y)."""
    yi = [0] * p
    for i, a in enumerate(y):
        yi[a] = i
    best = None
    for g in (y, yi):
        for s in range(1, p):
            for t in range(p):
                d = INV[(g[(s + t) % p] - g[t]) % p]
                z = tuple((g[(s * i + t) % p] - g[t]) * d % p for i in range(p))
                c = CODE[z]
                if best is None or c < best:
                    best = c
    return best


def rel_min(u, v):
    w = [0] * p
    for i in range(p):
        w[u[i]] = v[i]
    return orbit_min(normperm(w))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v)) % p


def span_perms(basis):
    out = set()
    for co in product(range(p), repeat=len(basis)):
        if not any(co):
            continue
        v = [sum(c * b[i] for c, b in zip(co, basis)) % p for i in range(p)]
        if len(set(v)) == p:
            out.add(normperm(v))
    return out


def dn(x, a, b):
    s = INV[(x[b] - x[a]) % p]
    return tuple((c - x[a]) * s % p for c in x)


def projn(v):
    c0 = v[0]
    v = [(a - c0) % p for a in v]
    nz = next(i for i in range(p) if v[i])
    s = INV[v[nz]]
    return tuple(a * s % p for a in v)


def full_breadth(S, basis, piv):
    r = len(basis)
    co = {x: [((x[c] - x[0]) % p) for c in piv] for x in S}
    for a, b in combinations(range(p), 2):
        dv = [(bb[b] - bb[a]) % p for bb in basis]
        m = next(i for i in range(r) if dv[i])
        nz = {x: [c * INV[(x[b] - x[a]) % p] % p for c in co[x]] for x in S}
        for phi in product(range(p), repeat=r):
            if phi[m] or not any(phi):
                continue
            if phi[next(i for i in range(r) if phi[i])] != 1:
                continue
            vals = {sum(f * c for f, c in zip(phi, nz[x])) % p for x in S}
            if len(vals) < 7:
                return False
    return True


def check(k, idx):
    L = [PERMS[i] for i in idx]
    basis, piv = rref(L)
    r = len(basis)
    full = span_perms(basis)
    same = full == set(L)
    X, y = PERMS[0], PERMS[CODE[PERMS[idx[1]]]]
    kmin = orbit_min(y)
    assert kmin == idx[1], 'Anker ist nicht Bahnvertreter'

    def ok(u, v):
        return dot(u, v) == 0 or rel_min(u, v) >= kmin
    Vx = [z for z in sorted(full) if z in (X, y) or (ok(X, z) and ok(y, z))]
    n = len(Vx)
    alive = {(i, j) for i, j in combinations(range(n), 2) if ok(Vx[i], Vx[j])}
    projP = set(full)
    vivo = set(range(n))
    iX, iY = Vx.index(X), Vx.index(y)
    changed = True
    while changed:
        changed = False
        for a, b in combinations(range(p), 2):
            Z = [dn(z, a, b) for z in Vx]
            PZ = {dn(z, a, b) for z in full}
            for t in range(1, p):
                cnt = Counter()
                imgs = {}
                for (i, j) in alive:
                    if t == 1:
                        u = tuple((x - w) % p for x, w in zip(Z[i], Z[j]))
                        v = tuple((w - x) % p for x, w in zip(Z[i], Z[j]))
                    else:
                        u = tuple(((1 - t) * x + t * w) % p for x, w in zip(Z[i], Z[j]))
                        v = tuple(((1 - t) * w + t * x) % p for x, w in zip(Z[i], Z[j]))
                    imgs[(i, j)] = (u, v)
                    cnt[u] += 1
                    cnt[v] += 1
                need = 2 if t == 1 else (3 if (2 * t) % p == 1 else 2)
                for e, uv in imgs.items():
                    if any((t == 1 or w not in PZ) and cnt[w] < need for w in uv):
                        alive.discard(e)
                        changed = True
        while True:
            cov = Counter()
            lines = {}
            for (i, j) in alive:
                pts = [projn([(x + t * w) % p for x, w in zip(Vx[i], Vx[j])]) for t in range(1, p)]
                lines[(i, j)] = pts
                for w in pts:
                    cov[w] += 1
            kill = [e for e, pts in lines.items() if any(w not in projP and cov[w] == 1 for w in pts)]
            if not kill:
                break
            for e in kill:
                alive.discard(e)
            changed = True
        deg = Counter()
        for i, j in alive:
            deg[i] += 1
            deg[j] += 1
        low = [i for i in vivo if deg[i] < 9]
        if low:
            changed = True
            for i in low:
                vivo.discard(i)
            alive = {(i, j) for (i, j) in alive if i in vivo and j in vivo}
        if iX not in vivo or iY not in vivo or (min(iX, iY), max(iX, iY)) not in alive:
            return r, len(full), same, n, 'Anker faellt', len(alive)
    S = [Vx[i] for i in sorted(vivo)]
    if len(S) < 10 or len(rref(S)[0]) < r:
        return r, len(full), same, n, 'Kern zu klein', len(alive)
    b2, p2 = rref(S)
    if not full_breadth(S, b2, p2):
        return r, len(full), same, n, 'Breite faellt', len(alive)
    return r, len(full), same, n, 'UEBERLEBT', len(alive)


def main():
    m = 0
    for path in sys.argv[1:]:
        with open(path, encoding='ascii') as fh:
            for line in fh:
                parts = line.split()
                if not parts or parts[0] != 'RAUM':
                    continue
                k = int(parts[1])
                idx = [int(x) for x in parts[2:]]
                r, nfull, same, n, verdict, left = check(k, idx)
                m += 1
                print(f'Raum {m} (Anker {k}): Rang {r}, Permutationen {nfull}, Liste vollstaendig: {same},'
                      f' Kandidaten {n}, Ergebnis: {verdict} (Restpaare {left})')
    print(f'Nachgepruefte Raeume: {m}')


if __name__ == '__main__':
    main()
