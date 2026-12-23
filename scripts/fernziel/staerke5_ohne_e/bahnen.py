#!/usr/bin/env python3
"""Kollineationen und Lagenbahnen fuer STAERKE5-OHNE-E (nur Standardbibliothek).

Eine Lage ist (V, {A, B}): Punkt V, zwei Geraden A, B durch V.  Bahnen werden unter der von
gepruefften Kollineationen erzeugten Gruppe gebildet (Vereinigungssuche ueber alle Lagen).  Die
Gruppe ist eine Untergruppe der vollen Kollineationsgruppe; ihre Bahnen sind hoechstens feiner.
Das kostet nur Rechenzeit, die Abdeckung aller Lagen bleibt vollstaendig.
"""
import itertools
import ebenen


def als_kollineation(geraden, punktperm):
    """Prueft, dass punktperm Geraden auf Geraden abbildet; liefert die Geradenpermutation."""
    idx = {tuple(g): i for i, g in enumerate(geraden)}
    lp = []
    for g in geraden:
        b = tuple(sorted(punktperm[p] for p in g))
        if b not in idx:
            return None
        lp.append(idx[b])
    assert sorted(lp) == list(range(len(geraden)))
    return lp


def affin_fortsetzen(geraden, Q, aff):
    """aff: Bild der affinen Punkte 0..Q^2-1 (Translationsebene).  Setzt auf Fernpunkte fort oder None."""
    n = Q * Q + Q + 1
    perm = list(aff) + [None] * (Q + 1)
    lin = {}
    for L, g in enumerate(geraden):
        a = [p for p in g if p < Q * Q]
        if len(a) >= 2:
            lin[(a[0], a[1])] = L
    paar = {}
    for L, g in enumerate(geraden):
        for i in range(len(g)):
            for j in range(i + 1, len(g)):
                paar[(g[i], g[j])] = L
    for L, g in enumerate(geraden):
        a = [p for p in g if p < Q * Q]
        f = [p for p in g if p >= Q * Q]
        if len(a) < 2:
            continue
        x, y = sorted((aff[a[0]], aff[a[1]]))
        M = paar.get((x, y))
        if M is None:
            return None
        fm = [p for p in geraden[M] if p >= Q * Q]
        if len(fm) != 1:
            return None
        if perm[f[0]] is None:
            perm[f[0]] = fm[0]
        elif perm[f[0]] != fm[0]:
            return None
    if sorted(perm) != list(range(n)):
        return None
    return perm


def erzeuger(name):
    """Liefert (Geraden, q, Liste von (Punktperm, Geradenperm)) fuer die nicht dualisierte Ebene."""
    if name == 'hughes25' or name == 'hughes9':
        q = 5 if name == 'hughes25' else 3
        geraden, info = ebenen.hughes(q)
        ebenen.axiome(geraden, q * q)
        N, pts, rep, apply = info['N'], info['pts'], info['rep'], info['apply']
        kern = N.kern
        mats = [info['S']]
        # Erzeuger von GL(3,q): Elementarmatrizen und Diagonale
        g = next(k for k in kern if k not in (0, 1) and len({N.F.pw(k, e) for e in range(1, q)}) == q - 1)
        mats.append([[g, 0, 0], [0, 1, 0], [0, 0, 1]])
        mats.append([[1, 1, 0], [0, 1, 0], [0, 0, 1]])
        mats.append([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
        mats.append([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
        perms = [[rep[apply(X, v)] for v in pts] for X in mats]
        perms.append([rep[tuple(N.frob[c] for c in v)] for v in pts])
        Q = q * q
    else:
        if name in ('nf25', 'hall9'):
            q = 5 if name == 'nf25' else 3
            Q = q * q
            N = ebenen.Fastkoerper(q)
            F, mul = N.F, N.mul
            geraden = ebenen.translationsebene(Q, F.add, mul)
            kand = []
            prim = next(a for a in range(2, Q) if len({F.pw(a, e) for e in range(1, Q)}) == Q - 1)
            for k in (prim, F.mul[prim][prim]):
                kand.append([mul[p % Q][k] + Q * mul[p // Q][k] for p in range(Q * Q)])
                kand.append([p % Q + Q * mul[p // Q][k] for p in range(Q * Q)])
                kand.append([mul[p % Q][k] + Q * (p // Q) for p in range(Q * Q)])
            kand.append([p // Q + Q * (p % Q) for p in range(Q * Q)])
            kand.append([N.frob[p % Q] + Q * N.frob[p // Q] for p in range(Q * Q)])
        elif name == 'tw27':
            (geraden, F, mul) = ebenen.twist27()
            Q = 27
            kand = []
            for a in (1, 3, 9):                      # Scherungen (x, y) -> (x, y + x*a)
                kand.append([p % Q + Q * F.add[p // Q][mul[p % Q][a]] for p in range(Q * Q)])
            for u in range(1, Q):                    # Autotopismen (u x, w y)
                for w in range(1, Q):
                    if F.pw(w, 8) == F.pw(u, 6):
                        kand.append([F.mul[u][p % Q] + Q * F.mul[w][p // Q] for p in range(Q * Q)])
            kand.append([F.pw(p % Q, 3) + Q * F.pw(p // Q, 3) for p in range(Q * Q)])
        else:
            raise ValueError(name)
        ebenen.axiome(geraden, Q)
        A = (N.F if name != 'tw27' else F).add
        p = (N.F if name != 'tw27' else F).p
        for a, b in [(p ** i, 0) for i in range(len(str(Q)) and 9) if p ** i < Q] + \
                    [(0, p ** i) for i in range(9) if p ** i < Q]:
            kand.append([A[x % Q][a] + Q * A[x // Q][b] for x in range(Q * Q)])
        perms = []
        for aff in kand:
            pm = affin_fortsetzen(geraden, Q, aff)
            if pm is not None:
                perms.append(pm)
    gens = []
    for pm in perms:
        lp = als_kollineation(geraden, pm)
        if lp is not None:
            gens.append((pm, lp))
    return geraden, Q, gens


def lagenbahnen(geraden, gens):
    """Bahnen der Lagen (V, {A, B}).  Liefert Liste (Vertreter, Bahnlaenge), sortiert."""
    n = len(geraden)
    durch = [[] for _ in range(n)]
    for L, g in enumerate(geraden):
        for p in g:
            durch[p].append(L)
    lagen = [(V, A, B) for V in range(n) for A, B in itertools.combinations(durch[V], 2)]
    nr = {l: i for i, l in enumerate(lagen)}
    par = list(range(len(lagen)))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for pm, lp in gens:
        for i, (V, A, B) in enumerate(lagen):
            a, b = lp[A], lp[B]
            if a > b:
                a, b = b, a
            j = nr[(pm[V], a, b)]
            ri, rj = find(i), find(j)
            if ri != rj:
                if ri < rj:
                    par[rj] = ri
                else:
                    par[ri] = rj
    groesse = {}
    for i in range(len(lagen)):
        r = find(i)
        groesse[r] = groesse.get(r, 0) + 1
    return [(lagen[r], c) for r, c in sorted(groesse.items())]


def dual_gens(gens):
    return [(lp, pm) for pm, lp in gens]


def bahnen(name):
    """(Geraden der Ebene name, q, Lagenbahnen)."""
    if name.endswith('d'):
        g, Q, gens = erzeuger(name[:-1])
        gd = ebenen.dual(g)
        ebenen.axiome(gd, Q)
        return gd, Q, lagenbahnen(gd, dual_gens(gens)), len(gens)
    g, Q, gens = erzeuger(name)
    return g, Q, lagenbahnen(g, gens), len(gens)


if __name__ == '__main__':
    import sys
    for name in sys.argv[1:]:
        g, Q, b, ng = bahnen(name)
        print('%-9s q=%d Erzeuger %d, Lagenbahnen %d, Summe %d (soll %d)' %
              (name, Q, ng, len(b), sum(c for _, c in b), (Q * Q + Q + 1) * (Q + 1) * Q // 2))
        print('   Bahnlaengen:', sorted(c for _, c in b))
