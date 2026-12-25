#!/usr/bin/env python3
"""Naehe einer W-Schicht zu affinen Transversal-Ebenen und Redei-Pruefung.

Fuer W (Datei mit Punktindizes) in F_q^4 (Normkurve):
  * delta, M_W (Edmonds), tau_W (CP-SAT), alpha_W = |W| - tau_W (groesste partielle Transversale in W)
  * ov = max |W cap (a + L)| ueber alle linearen Transversalen L (2-dim, L cap U_st = 0) und alle a;
    dann gilt M_W <= tau_W <= |W| - ov.
  * Lemma R (Redei): e_j(xi.w : w in W) = 0 fuer delta < j <= q-2, fuer alle xi (geprueft an allen xi).
  * Lemma D (Dichotomie): fuer jede Richtung xi: Defizit D- = 0 oder Ueberschuss D+ >= q-1.
Aufruf: naehe.py q datei [datei ...]"""
import sys, itertools
from ortools.sat.python import cp_model
import wlift


def linear_transversals(G):
    q = G['q']; A, M = G['A'], G['M']; pts, idx = G['pts'], G['idx']; N = len(pts)
    zero = [cs[0] for cs in G['coset']]
    good = set(w for w in range(1, N) if all(G['coset'][k][w] != zero[k] for k in range(len(zero))))
    seen = set(); res = []
    for a in sorted(good):
        for b in sorted(good):
            if b <= a: continue
            span = frozenset(idx[tuple(A[M[x][u]][M[y][v]] for u, v in zip(pts[a], pts[b]))]
                             for x, y in itertools.product(range(q), repeat=2))
            if len(span) != q * q or span in seen: continue
            seen.add(span)
            if all(w == 0 or w in good for w in span): res.append(span)
    return res


def max_overlap(G, W, Ls):
    """max ueber L, a von |W cap (a+L)|: zaehle W modulo L ueber eine Komplementkoordinate."""
    q = G['q']; A, M, neg = G['A'], G['M'], G['neg']; pts, idx = G['pts'], G['idx']
    best = (0, None)
    for L in Ls:
        Ll = sorted(L)
        # Nebenklassenvertreter: kleinster Index in w + L
        cnt = {}
        for w in W:
            rep = min(idx[tuple(A[x][y] for x, y in zip(pts[w], pts[l]))] for l in Ll)
            cnt[rep] = cnt.get(rep, 0) + 1
        m = max(cnt.values())
        if m > best[0]: best = (m, Ll)
    return best


def schatten_check(G, W, d, Ls):
    """Satz S (Schattenzaehlung) fuer jede affine Transversal-Ebene T = a + L:
    rho = |T minus W| erfuellt rho = 0 oder (rho + d) * min(rho + q - 2, C(q,2)) >= rho * C(q,2).
    Gibt (ok, Liste der vorkommenden rho > 0 mit kleinstem Wert) zurueck."""
    q = G['q']; A = G['A']; pts, idx = G['pts'], G['idx']; C2 = q * (q - 1) // 2
    Wset = set(W); ok = True; rmin = None; full = 0
    for L in Ls:
        Ll = sorted(L); seen = set()
        for a in range(len(pts)):
            if a in seen: continue
            pl = [idx[tuple(A[x][y] for x, y in zip(pts[a], pts[l]))] for l in Ll]
            seen.update(pl)
            rho = sum(1 for x in pl if x not in Wset)
            if rho == 0: full += 1; continue
            if (rho + d) * min(rho + q - 2, C2) < rho * C2: ok = False
            rmin = rho if rmin is None else min(rmin, rho)
    return ok, rmin, full


def tau(G, W, Gr):
    md = cp_model.CpModel(); y = {w: md.NewBoolVar('') for w in W}
    for a, b in Gr.edges(): md.AddBoolOr([y[a], y[b]])
    md.Minimize(sum(y.values())); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 120
    s.parameters.num_workers = 1
    st = s.Solve(md)
    return int(s.ObjectiveValue()), s.StatusName(st)


def redei(G, W, d):
    """Prueft Lemma R und Lemma D an allen xi != 0."""
    q = G['q']; A, M = G['A'], G['M']; pts = G['pts']
    okR, okD, uneven = True, True, 0
    for xi in pts[1:]:
        vals = [0] * q
        for w in W:
            s = 0
            for x, y in zip(xi, pts[w]): s = A[s][M[x][y]]
            vals[s] += 1
        # e_j aus den Wertehaeufigkeiten: prod_a (1 + a z)^{n_a}, Koeffizienten bis z^{q-2}
        poly = [1] + [0] * (q - 2)
        for a in range(q):
            for _ in range(vals[a]):
                for j in range(q - 2, 0, -1): poly[j] = A[poly[j]][M[a][poly[j - 1]]]
        if any(poly[j] for j in range(d + 1, q - 1)): okR = False
        dev = [v - q for v in vals]
        Dp = sum(max(x, 0) for x in dev); Dm = sum(max(-x, 0) for x in dev)
        if Dm > 0:
            uneven += 1
            if Dp < q - 1: okD = False
    return okR, okD, uneven // (q - 1)


if __name__ == "__main__":
    q = int(sys.argv[1]); G = wlift.setup(q); Ls = linear_transversals(G)
    for fn in sys.argv[2:]:
        W = [int(z) for z in open(fn).read().split()]
        exc = wlift.check_layer(G, W); assert exc is not None and len(set(exc)) == 1
        d = exc[0]
        Mw, Gr = wlift.w_matching(G, W)
        t, st = tau(G, W, Gr)
        ov, _ = max_overlap(G, W, Ls)
        okR, okD, un = redei(G, W, d)
        okS, rmin, full = schatten_check(G, W, d, Ls)
        print(f"{fn}: q={q} delta={d} M_W={Mw} tau_W={t}({st}) alpha_W={len(W)-t} "
              f"max|W cap Ebene|={ov} (|W|-ov={len(W)-ov}) LemmaR={okR} LemmaD={okD} "
              f"ungleiche Richtungen={un} SatzS={okS} min_rho>0={rmin} Ebenen_in_W={full}")
