"""Gegenlese Dot §1.1 (Regulus-Gegenprobe) und §4 (Andre-Maskenklassen).

Unabhaengig von Dots Programmen: Matrixkodierung a p^3+b p^2+c p+d fuer Zeilen
(a b),(c d) wie im Bericht.  Nur Standardbibliothek.
"""
from itertools import combinations, product

p = 7


def M(a, b, c, d):
    return (a % p, b % p, c % p, d % p)


I = M(1, 0, 0, 1)
O = M(0, 0, 0, 0)


def add(x, y): return tuple((u + v) % p for u, v in zip(x, y))
def sc(x, s): return tuple(u * s % p for u in x)
def sub(x, y): return add(x, sc(y, -1))
def mul(x, y):
    a, b, c, d = x; e, f, g, h = y
    return M(a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
def det(x): return (x[0]*x[3]-x[1]*x[2]) % p
def tr(x): return (x[0]+x[3]) % p
def inv(x):
    k = pow(det(x), -1, p); a, b, c, d = x
    return M(k*d, -k*b, -k*c, k*a)
def dec(e): return ((e // p**3) % p, (e // p**2) % p, (e // p) % p, e % p)
def enc(x): return sum(x[j] * p**(3-j) for j in range(4))


def rank(rows):
    rows = [list(r) for r in rows]
    rk = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = pow(rows[rk][c], -1, p)
        rows[rk] = [v * iv % p for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(v - f * w) % p for v, w in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def dd6(D, B):
    """x D_i + y - u B_i = 0 fuer i=1..3 nur trivial loesbar."""
    m = [[0]*6 for _ in range(6)]
    for i in range(3):
        for r, blk in enumerate((D[i], I, sc(B[i], -1))):
            a, b, c, d = blk
            m[2*r][2*i], m[2*r][2*i+1] = a, b
            m[2*r+1][2*i], m[2*r+1][2*i+1] = c, d
    return rank(m) == 6


def line_of(x):
    """Komponente als Zeilenraum in F_7^4; None = Achse x=0."""
    if x is None:
        return [(0, 0, 1, 0), (0, 0, 0, 1)]
    a, b, c, d = x
    return [(1, 0, a, b), (0, 1, c, d)]


def meets(l1, l2):
    return rank(l1 + l2) < 4


def regulus(a, b, c):
    """Alle Komponenten (Graphen und x=0), die jede Transversale von a,b,c treffen."""
    La, Lb, Lc = map(line_of, (a, b, c))
    # Transversalen: durch jeden Punkt P von a die Gerade P + (Ebene P+b) cap c
    trans = []
    for co in [(1, t) for t in range(p)] + [(0, 1)]:   # projektive Punkte von a
        P = [(co[0]*u + co[1]*v) % p for u, v in zip(*La)]
        # Punkt Q auf c mit P, Q, und einem Punkt von b kollinear:
        for cq in product(range(p), repeat=2):
            if not any(cq):
                continue
            Q = [(cq[0]*u + cq[1]*v) % p for u, v in zip(*Lc)]
            T = [P, Q]
            if rank(T) == 2 and meets(T, Lb):
                trans.append(T)
                break
        if len(trans) == 3:
            break
    out = []
    assert len(trans) == 3 and all(meets(T, L) for T in trans for L in (La, Lb, Lc))
    cands = [None] + [dec(e) for e in range(p**4)]
    for x in cands:
        L = line_of(x)
        if all(meets(L, T) for T in trans):
            out.append(x)
    return out


def fields():
    """Alle in M_2(F_7) eingebetteten Koerper F_49 als Mengen (ohne 0)."""
    seen = set()
    res = []
    for e in range(p**4):
        x = dec(e)
        disc = (tr(x)**2 - 4*det(x)) % p
        if disc == 0 or pow(disc, (p-1)//2, p) == 1:
            continue
        K = frozenset(add(sc(I, a), sc(x, b)) for a in range(p) for b in range(p))
        if K not in seen:
            seen.add(K)
            res.append(K)
    return res


def andre_sets(K):
    """Andre-Graphmengen (ohne 0) zu K mit Achsen 0, inf; Schluessel = Wechselmaske."""
    Ks = [k for k in K if k != O]
    # Anti-Raum: C mit T C + C T = 0, T spurfreier Erzeuger
    x = next(k for k in Ks if k[1] or k[2])
    T = sub(sc(x, 2), sc(I, tr(x)))
    anti = [dec(e) for e in range(1, p**4) if add(mul(T, dec(e)), mul(dec(e), T)) == O]
    out = {}
    for mask in range(1 << (p-1)):
        S = {k for k in Ks if not (mask >> (det(k)-1)) & 1}
        S |= {c for c in anti if (mask >> ((-det(c)) % p - 1)) & 1}
        out[mask] = S
    return out


def main():
    mu = pow(3, -1, p); rho = (-mu) % p
    rows = [(114, 525, 817), (2114, 290, 2248), (916, 2174, 84), (679, 2252, 461),
            (2055, 2284, 252), (1884, 1045, 2339), (1403, 1827, 1271), (966, 2353, 175),
            (531, 2316, 426)]
    A = [dec(r[0]) for r in rows]; B = [dec(r[1]) for r in rows]; D = [dec(r[2]) for r in rows]
    ok = all(mul(a, d) == b for a, b, d in zip(A, B, D))
    ok &= all(tr(d) == 0 and det(d) == rho for d in D) and len(set(D)) == 9
    pair = all(det(sub(x[i], x[j])) for x in (A, B) for i, j in combinations(range(9), 2))
    print('Neunermodell: B=AD, D in Klasse, verschieden:', ok, '| A,B paarweise komplementaer:', pair)
    trip = [dd6([D[i], D[j], D[k]], [B[i], B[j], B[k]]) for i, j, k in combinations(range(9), 3)]
    print('DD per 6x6-Rang:', sum(trip), 'von', len(trip), 'Dreiern positiv')
    R = regulus(A[0], A[1], A[2])
    codes = sorted(enc(x) for x in R if x is not None) + ['inf'] * sum(x is None for x in R)
    print('Regulus durch A1,A2,A3 (eigene Transversalenrechnung):', len(R), 'Linien:', codes)
    # Andre-Spreizungen (beliebiger Koerper K, Achsen 0/inf), die alle neun A enthalten
    hits = []
    for K in fields():
        for mask, S in andre_sets(K).items():
            if all(a in S for a in A):
                hits.append((K, mask, S))
    print('Andre-Spreizungen mit allen neun A:', len(hits),
          '; Masken:', sorted({h[1] for h in hits}))
    for K, mask, S in hits:
        missing = [enc(x) for x in R if x is not None and x != O and x not in S] + (['0'] if O in R else [])
        print('  Maske', mask, 'Normen', [j+1 for j in range(6) if mask >> j & 1],
              '| Reguluslinien ausserhalb der Spreizung:', missing,
              '| Neunermodell: alle A drin', all(a in S for a in A))
    # §3.1: projektive Elemente g mit g d0 g^-1 = +-d0 (Dot: 2(p+1) = 16)
    Dcls = [dec(e) for e in range(p**4) if tr(dec(e)) == 0 and det(dec(e)) == rho]
    d0 = min(Dcls, key=enc)
    proj = set()
    for e in range(1, p**4):
        g = dec(e)
        if not det(g):
            continue
        c = mul(mul(g, d0), inv(g))
        if c == d0 or c == sc(d0, -1):
            proj.add(min(enc(sc(g, s)) for s in range(1, p)))
    print('|D| =', len(Dcls), '; projektive g mit g d0 g^-1 = +-d0:', len(proj))
    # §4: Klassen der 64 Masken unter Normrotation und Komplement
    def orbit(C):
        res = set()
        for s in range(1, p):
            D_ = frozenset(c * s % p for c in C)
            res.add(D_); res.add(frozenset(range(1, p)) - D_)
        return min(tuple(sorted(x)) for x in res)
    classes = {}
    for mask in range(64):
        C = frozenset(j+1 for j in range(6) if mask >> j & 1)
        classes.setdefault(orbit(C), []).append(mask)
    print('Maskenklassen (Normrotation, Komplement):', len(classes))
    for rep, ms in sorted(classes.items()):
        print('  Klasse', rep, 'Groesse', len(ms))
    for lab in [(3, 4), (4, 6), (3, 5), (3, 5, 6), (1, 3, 5), (1, 3, 6)]:
        print('  Dover', set(lab), '-> Klasse', orbit(frozenset(lab)))


if __name__ == '__main__':
    main()
