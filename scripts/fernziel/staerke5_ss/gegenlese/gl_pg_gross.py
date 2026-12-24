#!/usr/bin/env python3
"""Gegenlese STAERKE5-SS: "Befund regulaer" fuer PG(2,q), q = 17,19,23,25,27 (Erweiterung von Aufgabe 2 (c)).

Je Schicht direkt geprueft: Schicht, Boegen, Ergaenzungspunkte (Probieren), (R2), Parabelnetz, Lemma M, (T||).
Paarvergleiche nutzen, dass jede der Mengen genau eine Bahn der Gruppe y -> y+nx+s ist (direkt geprueft):
max Uebereinstimmung(S1,S2) = max ueber g in S2 von Uebereinstimmung(w0,g) fuer einen festen Bogen w0 in S1;
(TT) genuegt an den Fahnen mit Steigung 0 (die Gruppe ist auf den Steigungen transitiv).
"""
import sys
from gl_netze import GF, pruefe_ebene, schicht_bericht, ist_netz, tangententafel, t_parallel


def ist_bahn(F, S, pos):
    """S == {w0 + n*x + s}?  pos: Liste der x-Werte der Stellen."""
    q = F.q
    w0 = S[0]
    orb = {tuple(F.add[w0[i]][F.add[F.mul[n][x]][s]] for i, x in enumerate(pos)) for n in range(q) for s in range(q)}
    return orb == set(S)


def max_ueb_fest(w0, S2):
    mx = 0
    for g in S2:
        c = 0
        for u, v in zip(w0, g):
            if u == v:
                c += 1
        if c > mx:
            mx = c
    return mx


def lauf(q):
    F = GF(q)
    LIN = F.mul
    X = list(range(1, q))
    allx = list(range(q))
    assert pruefe_ebene(F, LIN)
    cs = list(range(1, q))
    par, hyp, fullpar, fullhyp = {}, {}, {}, {}
    ok_s = ok_b = par_ok = hyp_ok = bahn = True
    for c in cs:
        par[c] = [tuple(F.add[F.add[F.mul[c][F.mul[x][x]]][F.mul[m][x]]][t] for x in X) for m in range(q) for t in range(q)]
        hyp[c] = [tuple(F.add[F.add[F.mul[c][F.inv[x]]][F.mul[m][x]]][t] for x in X) for m in range(q) for t in range(q)]
        rp = schicht_bericht(F, LIN, par[c], X)
        rh = schicht_bericht(F, LIN, hyp[c], X)
        ok_s &= rp["schicht"] and rh["schicht"]
        ok_b &= rp["boegen"] and rh["boegen"]
        k = 0
        for m in range(q):
            for t in range(q):
                par_ok &= rp["Ea"][k] == [t] and rp["Eb"][k] == []
                hyp_ok &= rh["Eb"][k] == [m] and rh["Ea"][k] == []
                k += 1
        par_ok &= rp["a_reg"] and not rp["b_reg"]
        hyp_ok &= rh["b_reg"] and not rh["a_reg"]
        fullpar[c] = [(rp["Ea"][i][0],) + w for i, w in enumerate(par[c])]
        fh = []
        for i, w in enumerate(hyp[c]):
            f = dict(zip(X, w))
            fh.append((rh["Eb"][i][0],) + tuple(F.mul[xx][f[F.inv[xx]]] for xx in X))
        fullhyp[c] = fh
        bahn &= ist_bahn(F, par[c], X) and ist_bahn(F, hyp[c], X) and ist_bahn(F, fullpar[c], allx) and ist_bahn(F, fullhyp[c], allx)
    allw = set()
    for c in cs:
        allw.update(par[c])
        allw.update(hyp[c])
    disj = len(allw) == 2 * (q - 1) * q * q
    same = [max_ueb_fest(S[i][0], S[j]) for S in (par, hyp) for i in cs for j in cs if i < j]
    cross = [max_ueb_fest(par[i][0], hyp[j]) for i in cs for j in cs]
    netz_ok = lemM = tpar = True
    tt = ttp = 0
    for fam in (fullpar, fullhyp):
        tabs = {}
        for c in cs:
            netz_ok &= ist_netz(fam[c], q)
            tabs[c], okM = tangententafel(F, LIN, fam[c])
            lemM &= okM
            tpar &= t_parallel(F, LIN, fam[c])
        for i in cs:
            for j in cs:
                if i < j:
                    ttp += 1
                    bad = 0
                    for x0 in range(q):
                        for y0 in range(q):
                            P1 = fam[i][tabs[i][(x0, y0, 0)]]
                            P2 = fam[j][tabs[j][(x0, y0, 0)]]
                            if sum(1 for s, t in zip(P1, P2) if s == t) > 1:
                                bad += 1
                    tt += 1 if bad else 0
    print(f"PG(2,{q}): {2*(q-1)} Mengen; Schichten: {ok_s}; Boegen: {ok_b}; alle Boegen verschieden: {disj}; jede Menge eine Bahn von y->y+nx+s: {bahn}")
    print(f"  cx^2+mx+t: Ergaenzungspunkt genau (0,t), a-regulaer, nicht b-regulaer: {par_ok}; c/x+mx+t: genau (m), b-regulaer, nicht a-regulaer: {hyp_ok}")
    print(f"  gleicher Typ, {len(same)} Paare: groesste Uebereinstimmung min {min(same)} max {max(same)}; verschiedener Typ, {len(cross)} Paare: min {min(cross)} max {max(cross)}")
    print(f"  Parabelnetze: {netz_ok}; Lemma M: {lemM}; (T||): {tpar}; (TT) verletzt in {tt} von {ttp} Paaren gleichen Typs")


if __name__ == "__main__":
    for q in [int(a) for a in sys.argv[1:]]:
        lauf(q)
