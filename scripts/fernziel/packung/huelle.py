#!/usr/bin/env python3
"""Pruefer in der vollen linearen Huelle L = {x in F_q^r : sum x_i = 0}.

Unabhaengig von der Ebenen-Rechnung (ebene.py): arbeitet nur mit der
Punktmenge S ⊆ L als Liste von r-Tupeln.

  ueberdeckung(K, r, S)  -> trifft S jede 2-Flaeche?  (u_F-Histogramm)
  konflikte(K, r, S)     -> Konfliktgraph (Hamming-Abstand 2 in L)
  cliquen_schranke(...)  -> disjunkte Cliquen B(a) ⊆ S, gierig; untere
                            Schranke vc >= sum (|Clique| - 1), ohne Loeser
  alpha_exakt(...)       -> groesste Packung in S mit CP-SAT
  kugel(...)             -> N_k, N_{>=2}, sigma_r nach dem Kugelbild
  sigma_direkt(...)      -> sigma_r nach der Definition (Kollisionen)
"""
from collections import Counter
from itertools import combinations


def ueberdeckung(K, r, S):
    q = K.q
    S = set(S)
    assert all(len(x) == r and K.summe(x) == 0 for x in S)
    hist = Counter()
    ok = True
    for i, j in combinations(range(r), 2):
        u = Counter(tuple(c for t, c in enumerate(x) if t not in (i, j))
                    for x in S)
        if len(u) != q ** (r - 2):
            ok = False
        hist[0] += q ** (r - 2) - len(u)
        for v in u.values():
            hist[v] += 1
    return ok, dict(sorted(hist.items()))


def konflikte(K, r, S):
    """Kanten {x, y} mit x - y = d (e_i - e_j), d != 0."""
    q = K.q
    S = sorted(set(S))
    pos = {x: n for n, x in enumerate(S)}
    kanten = []
    for n, x in enumerate(S):
        for i, j in combinations(range(r), 2):
            for d in range(1, q):
                y = list(x)
                y[i] = K.add[x[i]][d]
                y[j] = K.sub(x[j], d)
                m = pos.get(tuple(y))
                if m is not None and m > n:
                    kanten.append((n, m))
    return S, kanten


def nachbarn_aussen(K, r, x):
    """Die r(q-1) Punkte a ausserhalb L im Abstand 1 von x."""
    for i in range(r):
        for c in range(K.q):
            if c != x[i]:
                yield x[:i] + (c,) + x[i + 1:]


def ball(K, r, a):
    """B(a): die r Punkte von L im Abstand 1 von a (a nicht in L)."""
    t = K.summe(a)
    assert t != 0
    return [a[:i] + (K.sub(a[i], t),) + a[i + 1:] for i in range(r)]


def kugel(K, r, S):
    S = set(S)
    k = Counter()
    for x in S:
        for a in nachbarn_aussen(K, r, x):
            k[a] += 1
    N = Counter(k.values())
    n2 = sum(v for kk, v in N.items() if kk >= 2)
    # sigma: (p, m) mit p in L\S, auf der m-Achse durch p ein a mit k >= 2
    bedient = set()
    for a, v in k.items():
        if v >= 2:
            for m, y in enumerate(ball(K, r, a)):
                if y not in S:
                    bedient.add((y, m))
    return dict(sorted(N.items())), n2, len(bedient), k


def sigma_direkt(K, r, S):
    """sigma_r nach Definition: (p, m), p in L\\S, mit x in S ∩ F_mj(p),
    y in S ∩ F_mj'(p), j != j', x_m = y_m.  Nur ueber Punkte p, die
    ueberhaupt Abstand 2 zu zwei S-Punkten haben (sonst nicht bedient)."""
    q = K.q
    S = set(S)
    kand = Counter()
    for x in S:
        for i, j in combinations(range(r), 2):
            for d in range(1, q):
                y = list(x)
                y[i] = K.add[x[i]][d]
                y[j] = K.sub(x[j], d)
                y = tuple(y)
                if y not in S:
                    kand[y] += 1
    sig = 0
    for p, anz in kand.items():
        if anz < 2:
            continue
        for m in range(r):
            werte = set()
            treffer = False
            for j in range(r):
                if j == m:
                    continue
                hier = set()
                for d in range(1, q):
                    y = list(p)
                    y[m] = K.add[p[m]][d]
                    y[j] = K.sub(p[j], d)
                    if tuple(y) in S:
                        hier.add(y[m])
                if werte & hier:
                    treffer = True
                    break
                werte |= hier
            sig += treffer
    return sig


def cliquen_schranke(K, r, S, k=None):
    """Gierig disjunkte volle Cliquen B(a) ⊆ S, dann gierig ein Matching auf
    dem Rest.  Liefert (Anzahl Cliquen, Matchingkanten, Schranke)."""
    S = set(S)
    if k is None:
        k = kugel(K, r, S)[3]
    frei = set(S)
    cl = 0
    for a in sorted(a for a, v in k.items() if v == r):
        B = ball(K, r, a)
        if all(y in frei for y in B):
            frei.difference_update(B)
            cl += 1
    rest, kanten = konflikte(K, r, frei)
    benutzt = set()
    mt = 0
    for n, m in kanten:
        if n not in benutzt and m not in benutzt:
            benutzt.update((n, m))
            mt += 1
    return cl, mt, cl * (r - 1) + mt


def alpha_exakt(K, r, S, zeit=120.0, arbeiter=4):
    from ortools.sat.python import cp_model
    q = K.q
    S = sorted(set(S))
    pos = {x: n for n, x in enumerate(S)}
    M = cp_model.CpModel()
    v = [M.NewBoolVar(f"x{n}") for n in range(len(S))]
    # Flaechen-Cliquen
    for i, j in combinations(range(r), 2):
        fl = {}
        for n, x in enumerate(S):
            fl.setdefault(tuple(c for t, c in enumerate(x) if t not in (i, j)),
                          []).append(v[n])
        for vs in fl.values():
            if len(vs) >= 2:
                M.AddAtMostOne(vs)
    # Kugel-Cliquen (redundant, staerken die Relaxierung)
    k = Counter()
    for x in S:
        for a in nachbarn_aussen(K, r, x):
            k[a] += 1
    for a, anz in k.items():
        if anz >= 3:
            M.AddAtMostOne([v[pos[y]] for y in ball(K, r, a) if y in pos])
    M.Maximize(sum(v))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_search_workers = arbeiter
    sol.parameters.random_seed = 1
    st = sol.StatusName(sol.Solve(M))
    return round(sol.ObjectiveValue()), round(sol.BestObjectiveBound()), st


def bericht(K, r, S, name="", zeit=120.0, mit_sigma=True):
    q = K.q
    S = sorted(set(S))
    ok, hist = ueberdeckung(K, r, S)
    e = len(S) - q ** (r - 2)
    N, n2, sig, k = kugel(K, r, S)
    cl, mt, lb = cliquen_schranke(K, r, S, k)
    al, ob, st = alpha_exakt(K, r, S, zeit)
    vc, vc_lb = len(S) - al, len(S) - ob
    out = dict(name=name, q=q, r=r, S=len(S), ueberdeckung=ok, u_hist=hist,
               e=e, cliquen=cl, matching=mt, vc_cliquenschranke=lb,
               alpha=al, alpha_ob=ob, status=st, vc=vc, vc_unten=vc_lb,
               N=N, N_ge2=n2, sigma=sig)
    if mit_sigma:
        sd = sigma_direkt(K, r, S)
        assert sd == sig, (sd, sig)
        out["sigma_direkt"] = sd
    g = r * (r - 2) * (q + r - 2) / 2
    out["g_r"] = g
    if e > 0:
        out["vc/e"] = round(vc / e, 4)
        out["vc_unten/e"] = round(max(vc_lb, lb) / e, 4)
        out["sigma/e"] = round(sig / e, 3)
        out["sigma/(vc g_r)"] = round(sig / (vc * g), 4)
    # Zusicherungen: Lemma 5 und Satz 5 (Stufe 4)
    assert ok
    assert lb <= vc
    if st == "OPTIMAL":
        assert e <= vc <= r * (r - 1) // 2 * e
        assert 2 * n2 <= vc * r * (q + r - 2)
        assert 2 * sig <= vc * r * (r - 2) * (q + r - 2)
    return out
