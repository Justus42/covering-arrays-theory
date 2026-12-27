"""Paragraph 6 an Baer-Phantomen (h = 2) nachzaehlen: Frobenius-Spalten Graph(x^s), q = s^2.

  python3 abschnitt6.py q [q ...]

Ein reines Phantom wird mit phantom1.solve gesucht (CP-SAT) und ohne Loeser geprueft. Dann:
 (a) die zwei Punkte auf l_d sind F_s-proportional: a_d und t_d a_d, t_d in F_s ohne {0, 1};
 (b) beta_1: d -> d x_d^(1-s) ist eine Bijektion der Richtungsmenge H_s;
 (P) kappa_i E_i(beta_i(d)) = -t_d d^2 x_d^2 fuer i = 0, 1 und alle d;
 (M) Summe_W x^e = 0 fuer jedes e in [1, q-2], das zur Basis s eine Ziffer 0 hat."""
import sys
from ff import GF
from phantom1 import solve, richtungen

def run(q):
    F = GF(q); mul, inv, add, neg = F.mul, F.inv, F.add, F.neg
    p, hp = F.p, F.h
    s = p ** (hp // 2); assert s * s == q
    typ = f"frob{hp // 2}"
    r = solve(q, typ, 120.0, True); W = r["W"]; assert W
    D = richtungen(F, typ); Ds = set(D)
    Fs = {x for x in range(q) if F.pw(x, s) == x}
    auf = {d: [(a, b) for (a, b) in W if a and mul[b][inv[a]] == d] for d in D}
    O = [(a, b) for (a, b) in W if a == 0 or mul[b][inv[a]] not in Ds]
    xd, td = {}, {}
    for d in D:
        assert len(auf[d]) == 2
        (a1, _), (a2, _) = auf[d]
        t = mul[a2][inv[a1]]
        assert t in Fs and t not in (0, 1)                       # (a)
        xd[d], td[d] = a1, t
    for i in (0, 1):
        beta = {d: mul[d][F.pw(inv[xd[d]], s ** i - 1)] for d in D}
        assert sorted(beta.values()) == D                         # (b)
        kappa = 1
        for d in D: kappa = mul[kappa][mul[td[d]][F.pw(xd[d], 2 * s ** i)]]
        for d in D:
            E = 1
            for (x, y) in O: E = mul[E][F.sub[y][mul[beta[d]][F.pw(x, s ** i)]]]
            links = mul[kappa][E]
            rechts = neg[mul[td[d]][mul[mul[d][d]][mul[xd[d]][xd[d]]]]]
            assert links == rechts                                # (P)
    nullziffer = [e for e in range(1, q - 1) if 0 in (e % s, e // s)]
    for e in nullziffer:
        tot = 0
        for (x, _) in W: tot = add[tot][F.pw(x, e)]
        assert tot == 0                                           # (M)
    print(f"q={q} s={s}: reines Phantom zu Graph(x^{s}), |D|={len(D)}, |O|={len(O)}; (a), (b), (P) fuer i = 0, 1 "
          f"und (M) fuer {len(nullziffer)} Exponenten ok")

if __name__ == "__main__":
    for q in map(int, sys.argv[1:]): run(q)
