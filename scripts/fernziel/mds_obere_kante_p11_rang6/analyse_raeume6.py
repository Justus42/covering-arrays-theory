"""Unabhaengige Nachpruefung der Kandidatenraeume aus rang6.c (Zeilen "RAUM k Rahmen [u v] |P| n Ecken m U <hex> ...: Ergebnis").

Getrennt geschrieben, nur Standardbibliothek.  Fuer jede Zeile:
  1. Die Basis von U aus den gepackten Vektoren (5 Bit je Stelle, Stelle 0 bis 10).
  2. Rang von U (5 bei der Rang-5-Kontrolle, 6 bei Rang 6).
  3. Enthaelt U den ungeraden Raum U_odd(c) = {lam : lam(i) + lam(2c - i) = 2 lam(c)} fuer ein c?
     (Fuer Anker 3 ist c = 3, also die Spiegelung i -> 6 - i.)
  4. Fuer die ersten N Raeume: Permutationsrichtungen von U ueber alle 11^r Koeffizienten
     gezaehlt und mit |P| verglichen; Rahmenpunkte u, v (Permutationscodes) liegen in U.
  5. Optional (Argument --fixpunkt-g): fuer den ersten Rang-6-Raum ein eigener Fixpunkt allein mit
     der Regel der gewichteten Summen (G), alle 55 Normierungen, Kandidaten und zulaessige Paare
     relativ zum Anker k ueber eine eigene Bahnformel.
"""
import sys
from itertools import permutations, combinations, product
from collections import Counter

p = 11
INV = [0] + [pow(i, -1, p) for i in range(1, p)]


def unpack(h):
    x = int(h, 16)
    return [(x >> (5 * i)) & 31 for i in range(p)]


def rref(vecs):
    rows, piv = [], []
    for v in vecs:
        v = [a % p for a in v]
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


def odd_space(c):
    """Basis (Formen mit lam(0) = 0 modulo Konstanten) von {lam : lam(i) + lam(2c-i) = 2 lam(c)}."""
    vecs = []
    for i in range(p):
        j = (2 * c - i) % p
        if i == j:
            continue
        v = [0] * p
        v[i] = 1
        v[j] = -1
        vecs.append(v)
    # modulo Konstanten: Stelle 0 auf 0 bringen
    out = []
    for v in vecs:
        out.append([(a - v[0]) % p for a in v])
    rows, _ = rref(out)
    return rows


def contains(rows_u, rows_s):
    r1, _ = rref(rows_u)
    r2, _ = rref(rows_u + rows_s)
    return len(r1) == len(r2)


PERMS = [(0, 1) + t for t in permutations(range(2, p))]


def span_perm_count(rows):
    rows, piv = rref(rows)
    r = len(rows)
    n = 0
    for co in product(range(p), repeat=r):
        if not any(co):
            continue
        # projektiv: erste Nichtnull-Koordinate = 1
        f = next(i for i in range(r) if co[i])
        if co[f] != 1:
            continue
        v = [sum(c * b[i] for c, b in zip(co, rows)) % p for i in range(p)]
        if len(set(v)) == p:
            n += 1
    return n


def in_span(rows, v):
    return contains(rows, [list(v)])


# ---------- eigener Fixpunkt allein mit G ----------
def normperm(v):
    c0 = v[0]
    v = [(a - c0) % p for a in v]
    s = INV[v[1]]
    return tuple(a * s % p for a in v)


CODE = None


def orbit_min(y):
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


def span_perms(rows):
    rows, piv = rref(rows)
    r = len(rows)
    out = []
    for co in product(range(p), repeat=r):
        if not any(co):
            continue
        f = next(i for i in range(r) if co[i])
        if co[f] != 1:
            continue
        v = [sum(c * b[i] for c, b in zip(co, rows)) % p for i in range(p)]
        if len(set(v)) == p:
            out.append(normperm(v))
    return out


def fixpoint_g(rows, ycode):
    """Fixpunkt allein mit gewichteten Summen; True, wenn das Ankerpaar faellt."""
    global CODE
    if CODE is None:
        CODE = {v: i for i, v in enumerate(PERMS)}
    full = span_perms(rows)
    X = PERMS[0]
    y = PERMS[ycode]
    assert y in full, 'Anker nicht in U'
    kmin = orbit_min(y)
    assert kmin == ycode, 'Anker ist nicht Bahnvertreter'

    def ok(u, v):
        return dot(u, v) == 0 or rel_min(u, v) >= kmin
    Vx = [z for z in full if z in (X, y) or (ok(X, z) and ok(y, z))]
    n = len(Vx)
    iX, iY = Vx.index(X), Vx.index(y)
    alive = {(i, j) for i, j in combinations(range(n), 2) if ok(Vx[i], Vx[j])}
    key = (min(iX, iY), max(iX, iY))
    changed = True
    rounds = 0
    while changed:
        changed = False
        rounds += 1
        for a, b in combinations(range(p), 2):
            def dn(x):
                s = INV[(x[b] - x[a]) % p]
                return tuple((c - x[a]) * s % p for c in x)
            Z = [dn(z) for z in Vx]
            PZ = {dn(z) for z in full}
            for t in range(2, p):
                cnt = Counter()
                imgs = {}
                for (i, j) in alive:
                    w1 = tuple(((1 - t) * x + t * w) % p for x, w in zip(Z[i], Z[j]))
                    w2 = tuple(((1 - t) * w + t * x) % p for x, w in zip(Z[i], Z[j]))
                    imgs[(i, j)] = (w1, w2)
                    cnt[w1] += 1
                    cnt[w2] += 1
                need = 3 if (2 * t) % p == 1 else 2
                dead = set()
                for e, (w1, w2) in imgs.items():
                    for w in (w1, w2):
                        if w not in PZ and cnt[w] < need:
                            dead.add(e)
                if dead:
                    alive -= dead
                    changed = True
                if key not in alive:
                    return True, n, len(full), rounds
    return False, n, len(full), rounds


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    nperm = 3
    do_fix = '--fixpunkt-g' in sys.argv
    lines = []
    for fn in args:
        for line in open(fn):
            if line.startswith('  RAUM '):
                lines.append(line)
    stats = Counter()
    checked = 0
    fix_done = False
    for idx, line in enumerate(lines):
        head, res = line.rsplit(':', 1)
        parts = head.split()
        k = int(parts[1])
        u, v = int(parts[3].strip('[')), int(parts[4].strip(']'))
        nP = int(parts[6])
        ycode = int(parts[parts.index('Y') + 1])
        hx = parts[parts.index('U') + 1:]
        rows = [unpack(h) for h in hx]
        r = len(rref(rows)[0])
        odd = [c for c in range(p) if contains(rows, odd_space(c))]
        stats[(k, r, tuple(odd), res.strip())] += 1
        if checked < nperm:
            npc = span_perm_count(rows)
            fr = in_span(rows, PERMS[u]) and in_span(rows, PERMS[v])
            print(f'Raum {idx + 1} (Anker {k}, Rang {r}): Permutationsrichtungen {npc} (Programm {nP}), Rahmen in U: {fr}')
            checked += 1
        if do_fix and r == 6 and not fix_done:
            fell, n, nfull, rounds = fixpoint_g(rows, ycode)
            print(f'Raum {idx + 1} (Anker {k}): eigener Fixpunkt nur G: {nfull} Permutationen, {n} Ecken, '
                  f'{"Anker faellt" if fell else "Anker bleibt"} (Runde {rounds})')
            fix_done = True
    for (k, r, odd, res), c in sorted(stats.items()):
        print(f'Anker {k}, Rang {r}: {c} Raeume, enthalten ungeraden Raum zum Zentrum {list(odd) if odd else "keinem"}, Ergebnis {res}')
    print(f'Analysierte Raeume: {len(lines)}')


if __name__ == '__main__':
    main()
