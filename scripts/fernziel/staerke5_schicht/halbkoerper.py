#!/usr/bin/env python3
"""Satz H an kommutativen Praehalbkoerpern ungerader Ordnung (STAERKE5-SCHICHT), nur Standardbibliothek.

Fuer jeden gebauten Praehalbkoerper (S, +, o) wird geprueft:
  1. Axiome: o ist in beiden Argumenten additiv (auf einer F_p-Basis und allen Elementen),
     kommutativ, nullteilerfrei.
  2. Satz H: fuer jedes m nimmt x -> x o x - m o x jeden Wert hoechstens zweimal an (x in S).
     Dann ist {(x, x o x)} mit (unendlich) ein Oval der Ebene mit den Geraden y = m o x + t, x = c,
     und x -> x o x + m o x + t (x != c) sind q^2 Boegen der Form der Lage ((unendlich), Ferngerade, x = c).
  3. Schicht: je zwei dieser q^2 Funktionen stimmen an hoechstens einer Stelle ueberein
     (gleichwertig: m o x + t hat fuer (m, t) != 0 hoechstens eine Nullstelle), und sie sind
     paarweise verschieden auf x != c.
  4. Nicht desarguessch: der Isotop mit Eins (x o e) * (e o y) = x o y ist nicht assoziativ (Zeuge).
  5. Kerne des Isotops mit Eins (links, mitte, rechts), exakt ueber eine F_p-Basis.
  6. Teilfamilie: fuer mu im Mittelkern ist g_mu(x) = (x * mu) * x wieder ein Oval-Graph wie in 2
     (im Isotop mit Eins; die Geraden y = m * x + t), und g_mu - g_mu' = g_(mu - mu').
     Das gibt |Mittelkern| - 1 paarweise vertraegliche Schichten.

Bauarten:
  albert(p, h, k):  x o y = x^(p^k) y + x y^(p^k) ueber GF(p^h), h / ggT(h, k) ungerade (Albert).
  dickson(p, k):    (a, b) o (c, d) = (a c + n b^p d^p, a d + b c) ueber GF(p^k)^2, n Nichtquadrat (Dickson).
  koerper(p, h):    x o y = x y (Kontrolle; Schritt 4 muss assoziativ melden).
"""
import sys
from collections import Counter
from math import gcd


class GF:
    """GF(p^h) mit Elementen 0..q-1 (Ziffern zur Basis p), Tabellen ueber Logarithmen."""

    def __init__(self, p, h):
        self.p, self.h, self.q = p, h, p ** h
        q = self.q
        dig = [[(a // p ** i) % p for i in range(h)] for a in range(q)]
        self.dig = dig
        self.addf = lambda a, b: sum(((dig[a][i] + dig[b][i]) % p) * p ** i for i in range(h))
        self.neg = [sum(((-dig[a][i]) % p) * p ** i for i in range(h)) for a in range(q)]
        assert h >= 2
        # primitives Polynom suchen: x^h = sum c_i x^i
        for cand in range(q):
            c = dig[cand]
            if c[0] == 0:
                continue
            exp = [1]
            a = 1
            ok = True
            for _ in range(q - 2):
                top = dig[a][h - 1]
                lo = [0] + dig[a][:h - 1]
                a = sum(((lo[i] + top * c[i]) % p) * p ** i for i in range(h))
                if a == 1 or a == 0:
                    ok = False
                    break
                exp.append(a)
            if ok and len(set(exp)) == q - 1:
                self.exp = exp
                break
        else:
            raise ValueError('kein primitives Polynom')
        self.log = [None] * q
        for i, a in enumerate(self.exp):
            self.log[a] = i

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[(self.log[a] + self.log[b]) % (self.q - 1)]

    def pw(self, a, e):
        if a == 0:
            return 0
        return self.exp[(self.log[a] * e) % (self.q - 1)]

    def addtab(self):
        q = self.q
        return [[self.addf(a, b) for b in range(q)] for a in range(q)]


def albert(p, h, k):
    assert (h // gcd(h, k)) % 2 == 1
    F = GF(p, h)
    q = F.q
    e = p ** k
    fr = [F.pw(a, e) for a in range(q)]
    add = F.addtab()
    mul = [[add[F.mul(fr[x], y)][F.mul(x, fr[y])] for y in range(q)] for x in range(q)]
    return 'Albert p=%d h=%d k=%d' % (p, h, k), p, h, add, F.neg, mul


def dickson(p, k):
    F = GF(p, k)
    r = F.q
    q = r * r
    n = next(a for a in range(1, r) if F.log[a] % 2 == 1)
    fr = [F.pw(a, p) for a in range(r)]
    fa = F.addtab()
    add = [[fa[x % r][y % r] + r * fa[x // r][y // r] for y in range(q)] for x in range(q)]
    neg = [F.neg[x % r] + r * F.neg[x // r] for x in range(q)]
    mul = [[0] * q for _ in range(q)]
    for x in range(q):
        a, b = x % r, x // r
        for y in range(q):
            c, d = y % r, y // r
            mul[x][y] = fa[F.mul(a, c)][F.mul(n, F.mul(fr[b], fr[d]))] + r * fa[F.mul(a, d)][F.mul(b, c)]
    return 'Dickson p=%d k=%d' % (p, k), p, 2 * k, add, neg, mul


def koerper(p, h):
    F = GF(p, h)
    q = F.q
    return 'Koerper p=%d h=%d (Kontrolle)' % (p, h), p, h, F.addtab(), F.neg, [[F.mul(x, y) for y in range(q)] for x in range(q)]


def pruefe(name, p, h, add, neg, mul, voll_schicht):
    q = p ** h
    R = range(q)
    basis = [p ** i for i in range(h)]
    fehler = 0
    # 1. Axiome
    for b in basis:
        for x in R:
            ax = add[b][x]
            for y in (basis if q > 200 else R):
                if mul[ax][y] != add[mul[b][y]][mul[x][y]] or mul[y][ax] != add[mul[y][b]][mul[y][x]]:
                    fehler += 1
    komm = all(mul[x][y] == mul[y][x] for x in R for y in R)
    nullt = all(mul[x][y] != 0 for x in range(1, q) for y in range(1, q))
    if not (komm and nullt):
        fehler += 1
    # 2. Satz H
    quad = [mul[x][x] for x in R]
    mx = 0
    for m in R:
        row = mul[m]
        c = Counter(add[quad[x]][neg[row[x]]] for x in R)
        mx = max(mx, max(c.values()))
    oval = (mx == 2)
    if not oval:
        fehler += 1
    # 3. Schicht: m o x + t hat hoechstens eine Nullstelle fuer (m, t) != (0, 0); folgt aus nullt.
    #    Direkt (nur kleine q): alle q^2 Woerter auf x != 0, paarweise hoechstens eine gemeinsame Stelle.
    schicht = 'aus Nullteilerfreiheit'
    if voll_schicht:
        paare = set()
        gut = True
        for m in R:
            for t in R:
                w = [add[add[quad[x]][mul[m][x]]][t] for x in range(1, q)]
                for i in range(q - 1):
                    for j in range(i + 1, q - 1):
                        key = ((i * q + w[i]) * q + j) * q + w[j]
                        if key in paare:
                            gut = False
                        paare.add(key)
        gut = gut and len(paare) == q * q * (q - 1) * (q - 2) // 2
        schicht = 'direkt: jedes Punktpaar genau einmal' if gut else 'FEHLER'
        if not gut:
            fehler += 1
    # 4./5. Isotop mit Eins: (x o e) * (e o y) = x o y, e = 1
    e = 1
    re = [mul[x][e] for x in R]          # x -> x o e
    inv = [None] * q
    for x in R:
        inv[re[x]] = x
    st = [[mul[inv[X]][inv[Y]] for Y in R] for X in R]      # kommutativ, also L_e = R_e
    eins = mul[e][e]
    assert all(st[eins][X] == X and st[X][eins] == X for X in R)
    zeuge = None
    for a in R:
        for b in R:
            ab = st[a][b]
            for c in basis:
                if st[ab][c] != st[a][st[b][c]]:
                    zeuge = (a, b, c)
                    break
            if zeuge:
                break
        if zeuge:
            break
    links = [u for u in R if all(st[st[u][a]][b] == st[u][st[a][b]] for a in basis for b in basis)]
    mitte = [u for u in R if all(st[st[a][u]][b] == st[a][st[u][b]] for a in basis for b in basis)]
    rechts = [u for u in R if all(st[st[a][b]][u] == st[a][st[b][u]] for a in basis for b in basis)]
    # 6. Teilfamilie ueber den Mittelkern (im Isotop mit Eins)
    teil = 0
    for mu in mitte:
        if mu == 0:
            continue
        g = [st[st[x][mu]][x] for x in R]
        ok = True
        for m in R:
            row = st[m]
            c = Counter(add[g[x]][neg[row[x]]] for x in R)
            if max(c.values()) > 2:
                ok = False
                break
        if ok:
            teil += 1
        else:
            fehler += 1
    # g_mu - g_mu' = g_(mu - mu'): Additivitaet in mu
    for mu in mitte[:9]:
        for nu in mitte[:9]:
            d = add[mu][neg[nu]]
            if any(add[st[st[x][mu]][x]][neg[st[st[x][nu]][x]]] != st[st[x][d]][x] for x in R):
                fehler += 1
    print('%-28s q=%4d kommutativ %s, nullteilerfrei %s | x o x Oval: %s (max %d) | Schicht %s' %
          (name, q, komm, nullt, oval, mx, schicht))
    print('%-28s        Isotop mit Eins: %s | Kerne links/mitte/rechts %d/%d/%d | Ovale g_mu, mu im Mittelkern: %d | Fehler %d' %
          ('', 'nicht assoziativ, Zeuge %s' % (zeuge,) if zeuge else 'assoziativ', len(links), len(mitte),
           len(rechts), teil, fehler))
    return fehler, zeuge is not None


def main():
    gross = len(sys.argv) > 1 and sys.argv[1] == 'gross'
    liste = [(koerper, (3, 3), True, False), (albert, (3, 3, 1), True, True), (koerper, (3, 4), False, False),
             (dickson, (3, 2), False, True), (albert, (5, 3, 1), False, True), (albert, (3, 5, 1), False, True),
             (albert, (3, 5, 2), False, True), (albert, (7, 3, 1), False, True), (dickson, (5, 2), False, True)]
    if gross:
        liste += [(albert, (3, 6, 2), False, True), (dickson, (3, 3), False, True)]
    ges = 0
    for bau, arg, voll, soll_nichtass in liste:
        f, nichtass = pruefe(*bau(*arg), voll)
        if nichtass != soll_nichtass:
            f += 1
            print('   FEHLER: Assoziativitaet anders als erwartet')
        ges += f
    print('Fehler gesamt %d' % ges)
    return 1 if ges else 0


if __name__ == '__main__':
    sys.exit(main())
