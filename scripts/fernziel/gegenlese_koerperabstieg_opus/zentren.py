#!/usr/bin/env python3
"""Gegenlese Koerperabstieg (Opus): Zentrenlemma C und Baer-Teilgeraden.

Eigene Kreispaare: zufaellige (Seed fest) Geradenpaare l1, l2 in PG(2,p^2)
mit zufaelligen K-Basen u_i, v_i; P_i = {s u_i + t v_i : (s,t) in F_p^2}.
Alle Zentren X ausserhalb beider Geraden werden durch echte
Zentralprojektion bestimmt und gegen die Vorhersage (Gerade durch
tau_1(O), tau_2(O)) geprueft.  Zusaetzlich Sekantenmomente an
expliziten Boegen und paarweise Schnitte aller Baer-Teilgeraden.
"""
import random
from itertools import combinations
from math import comb
from gfq import Fq2


def points_pg2(F):
    pts = []
    for a in F.elems:
        for b in F.elems:
            pts.append((F.one, a, b))
    for b in F.elems:
        pts.append((F.zero, F.one, b))
    pts.append((F.zero, F.zero, F.one))
    return pts


def rand_K(F, rng, nonzero=False):
    while True:
        x = (rng.randrange(F.p), rng.randrange(F.p))
        if not nonzero or x != F.zero:
            return x


def rand_vec(F, rng):
    while True:
        v = tuple(rand_K(F, rng) for _ in range(3))
        if any(c != F.zero for c in v):
            return v


def baer(F, u, v):
    p = F.p
    out = set()
    for s in range(p):
        for t in range(p):
            if s or t:
                out.add(F.normalize(F.lin((s, 0), u, (t, 0), v)))
    return out


def coords_on_line(F, z, u, v):
    """z = lam u + mu v (projektiv) -> (lam, mu)."""
    # loese per 2x2 Minor mit nichtverschwindender Determinante
    for i, j in ((0, 1), (0, 2), (1, 2)):
        det = F.sub(F.mul(u[i], v[j]), F.mul(u[j], v[i]))
        if det != F.zero:
            di = F.inv(det)
            lam = F.mul(di, F.sub(F.mul(z[i], v[j]), F.mul(z[j], v[i])))
            mu = F.mul(di, F.sub(F.mul(u[i], z[j]), F.mul(u[j], z[i])))
            return lam, mu
    raise ValueError


def tau(F, z, u, v):
    lam, mu = coords_on_line(F, z, u, v)
    return F.normalize(F.lin(F.frob(lam), u, F.frob(mu), v))


def on_line(F, z, line):
    return F.dot(z, line) == F.zero


def lemma_c(p, trials, seed):
    F = Fq2(p)
    rng = random.Random(seed)
    pts = points_pg2(F)
    done = 0
    stats = {"zentren": [], "auf_gerade": 0, "nicht": 0}
    while done < trials:
        u1, v1, u2, v2 = (rand_vec(F, rng) for _ in range(4))
        l1 = F.cross(u1, v1)
        l2 = F.cross(u2, v2)
        if all(c == F.zero for c in l1) or all(c == F.zero for c in l2):
            continue
        l1, l2 = F.normalize(l1), F.normalize(l2)
        if l1 == l2:
            continue
        O = F.normalize(F.cross(l1, l2))
        P1, P2 = baer(F, u1, v1), baer(F, u2, v2)
        if O in P1 or O in P2:
            continue
        t1, t2 = tau(F, O, u1, v1), tau(F, O, u2, v2)
        pred = F.normalize(F.cross(t1, t2))
        centers = []
        for X in pts:
            if on_line(F, X, l1) or on_line(F, X, l2):
                continue
            img = set()
            for z in P1:
                img.add(F.normalize(F.cross(F.cross(X, z), l2)))
            if img == P2:
                centers.append(X)
        on = sum(on_line(F, X, pred) for X in centers)
        stats["zentren"].append(len(centers))
        stats["auf_gerade"] += on
        stats["nicht"] += len(centers) - on
        done += 1
    cnt = sorted(set(stats["zentren"]))
    print(f"Zentrenlemma C p={p}: {trials} eigene Kreispaare, Zentrenzahlen {cnt} "
          f"(p+1={p + 1}), auf vorhergesagter Gerade {stats['auf_gerade']}, "
          f"daneben {stats['nicht']}")


def lemma_c_negative(p, seed):
    """Negativkontrolle: falsche Involution (tau_1 von l1 mit vertauschter
    Basis fuer P2) - Vorhersage muss dann scheitern koennen."""
    F = Fq2(p)
    rng = random.Random(seed)
    pts = points_pg2(F)
    while True:
        u1, v1, u2, v2 = (rand_vec(F, rng) for _ in range(4))
        l1, l2 = F.cross(u1, v1), F.cross(u2, v2)
        if all(c == F.zero for c in l1) or all(c == F.zero for c in l2):
            continue
        l1, l2 = F.normalize(l1), F.normalize(l2)
        if l1 == l2:
            continue
        O = F.normalize(F.cross(l1, l2))
        P1, P2 = baer(F, u1, v1), baer(F, u2, v2)
        if O in P1 or O in P2:
            continue
        # verschobene Basis: andere Baer-Teilgerade P2' auf l2
        w = rand_K(F, rng, nonzero=True)
        if F.is_real(w):
            continue
        u2b = F.lin(F.one, u2, w, v2)
        P2b = baer(F, u2b, v2)
        if O in P2b or P2b == P2:
            continue
        t1 = tau(F, O, u1, v1)
        t2wrong = tau(F, O, u2, v2)
        t2right = tau(F, O, u2b, v2)
        predw = F.normalize(F.cross(t1, t2wrong))
        predr = F.normalize(F.cross(t1, t2right))
        centers = []
        for X in pts:
            if on_line(F, X, l1) or on_line(F, X, l2):
                continue
            img = {F.normalize(F.cross(F.cross(X, z), l2)) for z in P1}
            if img == P2b:
                centers.append(X)
        onw = sum(on_line(F, X, predw) for X in centers)
        onr = sum(on_line(F, X, predr) for X in centers)
        print(f"Negativkontrolle p={p}: Zentren nach P2' {len(centers)}, auf Gerade "
              f"mit richtigem tau {onr}, mit falschem tau {onw}")
        return


def baer_sublines(p):
    F = Fq2(p)
    # Punkte von PG(1,K) als normierte Paare
    pts = [(F.one, a) for a in F.elems] + [(F.zero, F.one)]

    def norm2(v):
        return F.normalize(v)
    subs = set()
    for a, b, c in combinations(pts, 3):
        # Teilgerade durch a, b, c: Basis u = a, v = b skaliert so, dass u+v ~ c
        # c = x a + y b  -> u = x a, v = y b
        x, y = coords_on_line_2(F, c, a, b)
        u = tuple(F.mul(x, t) for t in a)
        v = tuple(F.mul(y, t) for t in b)
        S = set()
        for s in range(p):
            for t in range(p):
                if s or t:
                    S.add(norm2(F.lin((s, 0), u, (t, 0), v)))
        subs.add(frozenset(S))
    subs = list(subs)
    mx = 0
    hist = {}
    for A, B in combinations(subs, 2):
        k = len(A & B)
        hist[k] = hist.get(k, 0) + 1
        mx = max(mx, k)
    print(f"Baer-Teilgeraden PG(1,{p * p}): {len(subs)} (p(p^2+1)={p * (p * p + 1)}), "
          f"Paarschnitte {dict(sorted(hist.items()))}, Maximum {mx}")


def coords_on_line_2(F, z, a, b):
    det = F.sub(F.mul(a[0], b[1]), F.mul(a[1], b[0]))
    di = F.inv(det)
    x = F.mul(di, F.sub(F.mul(z[0], b[1]), F.mul(z[1], b[0])))
    y = F.mul(di, F.sub(F.mul(a[0], z[1]), F.mul(a[1], z[0])))
    return x, y


def moments_on_arcs(p, seed, sizes):
    """Sum mu und Sum mu^2 an zufaellig gierig gebauten Boegen."""
    F = Fq2(p)
    q = p * p
    rng = random.Random(seed)
    pts = points_pg2(F)
    for b in sizes:
        # gieriger Zufallsbogen der Groesse b
        while True:
            order = pts[:]
            rng.shuffle(order)
            arc = []
            for X in order:
                ok = True
                for Y, Z in combinations(arc, 2):
                    if F.dot(F.cross(Y, Z), X) == F.zero:
                        ok = False
                        break
                if ok:
                    arc.append(X)
                    if len(arc) == b:
                        break
            if len(arc) == b:
                break
        secs = [F.normalize(F.cross(Y, Z)) for Y, Z in combinations(arc, 2)]
        arcset = set(arc)
        s1 = s2 = f = 0
        for z in pts:
            if z in arcset:
                continue
            mu = sum(F.dot(z, l) == F.zero for l in secs)
            s1 += mu
            s2 += mu * mu
            f += mu == 0
        S = comb(b, 2) * (q - 1)
        T = S + 6 * comb(b, 4)
        N = q * q + q + 1 - b
        print(f"Momente p={p} b={b}: Sum mu={s1} (S={S}), Sum mu^2={s2} (T={T}), "
              f"f={f} <= N-S^2/T={N - S * S / T:.2f}")


if __name__ == "__main__":
    lemma_c(5, 12, 20261231)
    lemma_c(7, 8, 20261231)
    lemma_c_negative(5, 7)
    lemma_c_negative(7, 7)
    baer_sublines(5)
    baer_sublines(7)
    moments_on_arcs(5, 1, [8, 12])
    moments_on_arcs(7, 1, [10, 16])
