#!/usr/bin/env python3
"""Kegel ueber Blockiermengen: explizite Ueberdeckungen im Quotientenrang c = 3.

Satz G1 (R3_TQ_GLOBAL_FABLE §2): Ist B eine Blockiermenge von PG(2, q) und P eine
Menge von q+1 Punkten in F_q^3, deren Differenzrichtungen D(P) alle ausserhalb B
liegen, so trifft der Kegel C = {0} + F_q^* B jede affine Gerade mit Richtung in
D(P).  |C| = 1 + (q-1)|B|,  m = |C| - q^2 = (q-1)(|B| - q - 1),
T = psi^{-1}(C) in L hat s = q^{q-3} m, sigma = m.

Arten:
  dreieck  q ungerade: projektives Dreieck, |B| = 3(q+1)/2,  m = (q^2-1)/2
  baer     q Quadrat:  Baer-Unterebene,     |B| = q+sqrt(q)+1, m = (q-1) sqrt(q)
  spur:s0  q = s0^h:   Redei-Typ zur Spur F_q -> F_s0, |B| = q + q/s0 + 1;
                       P durch Zufallssuche (Saat 1..), kein Existenzbeweis

Jeder Lauf prueft unabhaengig: B blockiert alle Geraden von PG(2, q); D(P) und B
disjunkt; C trifft jede D(P)-Gerade von AG(3, q); mit --hebe zusaetzlich direkt
in L: T trifft jede 2-Flaeche (nur kleine q).

Aufruf: kegel.py q art [--hebe]
"""
import sys, itertools, random, hashlib
sys.path.insert(0, __file__.rsplit('/', 3)[0] + '/fernziel/packung')
from koerper import Koerper


def main():
    q, art = int(sys.argv[1]), sys.argv[2]
    hebe = '--hebe' in sys.argv
    K = Koerper(q)
    add, mul, neg, inv = K.add, K.mul, K.neg, K.inv
    sub = lambda a, b: add[a][neg[b]]
    vsub = lambda a, b: tuple(sub(x, y) for x, y in zip(a, b))
    vadd = lambda a, b: tuple(add[x][y] for x, y in zip(a, b))
    vmul = lambda l, a: tuple(mul[l][x] for x in a)

    def norm(d):
        for x in d:
            if x:
                return vmul(inv[x], d)
        raise ValueError

    def hoch(t, e):
        r = 1
        for _ in range(e):
            r = mul[r][t]
        return r
    pts = [p for p in itertools.product(range(q), repeat=3) if any(p) and norm(p) == p]

    if art == 'dreieck':
        assert q % 2 == 1
        quad = {mul[t][t] for t in range(q)}                    # Quadrate samt 0
        nu = next(t for t in range(q) if t not in quad)         # Nichtquadrat
        B = set()
        for s in quad:
            B |= {norm((0, 1, neg[s])), norm((neg[s], 0, 1)), norm((1, neg[s], 0))}
        assert len(B) == 3 * (q + 1) // 2
        if q >= 5:
            # Koordinatenfunktionen mit je genau einer Kollision (Paare 01, 23, 45)
            def bau(gleich, paar_a, da, paar_b, db):
                for al, be, ga in itertools.product(range(q), repeat=3):
                    w = {gleich[0]: al, gleich[1]: al, paar_a[0]: add[be][da], paar_a[1]: be,
                         paar_b[0]: add[ga][db], paar_b[1]: ga}
                    if len(set(w.values())) == 5:
                        rest = [t for t in range(q) if t not in w.values()]
                        return [w[i] for i in range(6)] + rest
                raise ValueError
            X = bau((0, 1), (2, 3), neg[nu], (4, 5), 1)
            Y = bau((2, 3), (0, 1), 1, (4, 5), neg[nu])
            Z = bau((4, 5), (0, 1), neg[nu], (2, 3), 1)
            P = list(zip(X, Y, Z))
        else:
            P = None
            for cand in itertools.combinations(itertools.product(range(q), repeat=3), q + 1):
                if all(norm(vsub(a, b)) not in B for a, b in itertools.combinations(cand, 2)):
                    P = list(cand)
                    break
    elif art == 'baer':
        s0 = round(q ** 0.5)
        assert s0 * s0 == q
        sub0 = [t for t in range(q) if hoch(t, s0) == t]         # Unterkoerper F_s0
        assert len(sub0) == s0
        B = {p for p in pts if all(x in sub0 for x in p)}
        assert len(B) == q + s0 + 1
        theta = next(t for t in range(q) if t not in sub0)
        # irreduzible Kubik x^3 = a2 x^2 + a1 x + a0 ueber F_s0, Begleitmatrix M
        for a0, a1, a2 in itertools.product(sub0, repeat=3):
            if all(hoch(t, 3) != add[add[mul[a2][mul[t][t]]][mul[a1][t]]][a0] for t in sub0):
                break
        else:
            raise ValueError
        def M(a):                                                # x * (a_0 + a_1 x + a_2 x^2)
            return (mul[a0][a[2]], add[a[0]][mul[a1][a[2]]], add[a[1]][mul[a2][a[2]]])
        S = [vadd(a, vmul(theta, M(a))) for a in itertools.product(sub0, repeat=3)]
        assert len(set(S)) == s0 ** 3
        P = S[:q + 1]
    elif art.startswith('spur:'):
        s0 = int(art.split(':')[1])
        h = 0
        while s0 ** h < q:
            h += 1
        assert s0 ** h == q
        sub0 = [t for t in range(q) if hoch(t, s0) == t]
        def spur(t):
            r, u = 0, t
            for _ in range(h):
                r, u = add[r][u], hoch(u, s0)
            return r
        B = {norm((l, t, spur(t))) for l in sub0 for t in range(q) if (l, t) != (0, 0)}
        assert len(B) == q + q // s0 + 1, len(B)
        kegel = {vmul(l, p) for p in B for l in range(1, q)}
        alle = list(itertools.product(range(q), repeat=3))
        P = None
        for saat in range(1, 201):
            rnd = random.Random(saat)
            rnd.shuffle(alle)
            cand = []
            for v in alle:
                if all(vsub(v, w) not in kegel for w in cand):
                    cand.append(v)
                    if len(cand) == q + 1:
                        break
            if len(cand) == q + 1:
                P = cand
                print(f'Saat {saat}')
                break
    else:
        raise ValueError(art)
    if P is None:
        print(f'q={q} art={art} |B|={len(B)}: kein P gefunden')
        return

    # Pruefung 1: B blockiert jede Gerade von PG(2, q)
    for a in pts:                                               # Gerade a.x = 0
        assert any(add[add[mul[a[0]][p[0]]][mul[a[1]][p[1]]]][mul[a[2]][p[2]]] == 0 for p in B), a
    # Pruefung 2: D(P) trifft B nicht
    assert len(set(P)) == q + 1
    D = sorted({norm(vsub(a, b)) for a, b in itertools.combinations(P, 2)})
    assert not (set(D) & B)
    # Pruefung 3: der Kegel trifft jede D-Gerade von AG(3, q); u-Profil
    C = {(0, 0, 0)} | {vmul(l, p) for p in B for l in range(1, q)}
    E = Pi = 0
    hist = {}
    for d in D:
        gesehen = set()
        for p in itertools.product(range(q), repeat=3):
            if p in gesehen:
                continue
            linie = [vadd(p, vmul(t, d)) for t in range(q)]
            gesehen.update(linie)
            u = sum(x in C for x in linie)
            assert u >= 1, (d, p)
            hist[u] = hist.get(u, 0) + 1
    m = len(C) - q * q
    assert m == (q - 1) * (len(B) - q - 1)
    # Flaechenbilanz in L: Paar {i,j} hat Richtung norm(v_i - v_j); je Richtung zaehlen
    paare = {}
    for a, b in itertools.combinations(P, 2):
        paare[norm(vsub(a, b))] = paare.get(norm(vsub(a, b)), 0) + 1
    hd = hashlib.sha256(repr((sorted(P), sorted(C))).encode()).hexdigest()
    print(f'q={q} art={art} |B|={len(B)} |D(P)|={len(D)} |C|={len(C)} m={m} '
          f'sigma={m} s/b={m / q ** 2:.4f} geprueft=ja sha256(P,C)={hd[:16]}')
    print('  u-Profil der D-Geraden (u: Anzahl):', dict(sorted(hist.items())))
    print('P', P)
    print('B', sorted(B))

    if hebe:
        n = q + 1
        T = set()
        for kopf in itertools.product(range(q), repeat=q):
            last, psi = 0, (0, 0, 0)
            for i, y in enumerate(kopf):
                last = add[last][y]
                psi = vadd(psi, vmul(y, P[i]))
            y_n = neg[last]
            psi = vadd(psi, vmul(y_n, P[q]))
            if psi in C:
                T.add(kopf + (y_n,))
        b = q ** (q - 1)
        assert len(T) == b + q ** (q - 3) * m, (len(T), b)
        flaechen = 0
        for i, j in itertools.combinations(range(n), 2):
            for basis in itertools.product(range(q), repeat=q - 1):
                rest = iter(basis)
                y = [0 if k in (i, j) else next(rest) for k in range(n)]
                summe = 0
                for v in y:
                    summe = add[summe][v]
                ok = False
                for t in range(q):
                    y[i], y[j] = t, sub(neg[summe], t)
                    if tuple(y) in T:
                        ok = True
                        break
                assert ok, (i, j, basis)
                flaechen += 1
        print(f'  gehoben: |T|={len(T)} b={b} s={len(T) - b} 2-Flaechen={flaechen} alle getroffen')


if __name__ == '__main__':
    main()
