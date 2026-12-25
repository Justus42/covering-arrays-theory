"""Gemischte q-Bueschel durch (1,0) in der Lage ((inf), {[x=0], l_inf}) von PG(2,q).

Boegen der Form durch (1,0) nach Segre (Neon §1):
  Typ a: f(x) = (x-1)(Ax+B),      A != 0
  Typ b: g(x) = (x-1)(Dx+C)/x,    C != 0
Ein Bogen ist das Tupel seiner Werte auf x in F_q^* \\ {1}. Zwei Boegen sind
vertraeglich, wenn sie dort keinen Wert teilen (direkt aus den Funktionswerten,
nicht aus (*)). Gezaehlt werden alle q-Cliquen des Vertraeglichkeitsgraphen:
reine (Positivkontrolle, nach Lemma 1 genau 2(q-1)) und gemischte."""
import sys
from gf import GF


def arcs_through_10(F):
    q = F.q
    X = [x for x in range(1, q) if x != 1]
    arcs = []
    for A in range(1, q):
        for B in range(q):
            arcs.append(('a', (A, B), tuple(F.mul[F.sub(x, 1)][F.add[F.mul[A][x]][B]] for x in X)))
    for C in range(1, q):
        for D in range(q):
            arcs.append(('b', (C, D), tuple(F.mul[F.mul[F.sub(x, 1)][F.add[F.mul[D][x]][C]]][F.inv[x]]
                                            for x in X)))
    return X, arcs


def is_arc(F, pts):
    """keine drei Punkte (x, y), x paarweise verschieden, auf einer Geraden"""
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[j]
            m = F.mul[F.sub(y2, y1)][F.inv[F.sub(x2, x1)]]
            for k in range(j + 1, len(pts)):
                x3, y3 = pts[k]
                if F.sub(y3, y1) == F.mul[m][F.sub(x3, x1)]:
                    return False
    return True


def compat(u, v):
    return all(a != b for a, b in zip(u, v))


def bundles(q):
    F = GF(q)
    X, arcs = arcs_through_10(F)
    n = len(arcs)
    assert len({a[2] for a in arcs}) == n
    assert all(is_arc(F, [(1, 0)] + list(zip(X, a[2]))) for a in arcs)
    nb = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and compat(arcs[i][2], arcs[j][2]):
                nb[i] |= 1 << j
    out = {'pure': [], 'mixed': []}

    def ext(cl, cand):
        if len(cl) == q:
            out['mixed' if len({arcs[i][0] for i in cl}) == 2 else 'pure'].append(cl[:])
            return
        if bin(cand).count('1') < q - len(cl):
            return
        while cand:
            v = cand.bit_length() - 1
            cand &= ~(1 << v)
            ext(cl + [v], cand & nb[v])

    ext([], (1 << n) - 1)
    return F, X, arcs, out


if __name__ == '__main__':
    q = int(sys.argv[1])
    F, X, arcs, out = bundles(q)
    print(f"q={q}: Boegen durch (1,0): {len(arcs)}; reine q-Bueschel: {len(out['pure'])} "
          f"(erwartet {2 * (q - 1)}); gemischte q-Bueschel: {len(out['mixed'])}")
    types = sorted({tuple(sorted(arcs[i][0] for i in cl)) for cl in out['mixed']})
    for t in types:
        print(f"  Typverteilung {''.join(t)}: {sum(1 for cl in out['mixed'] if tuple(sorted(arcs[i][0] for i in cl)) == t)}")
