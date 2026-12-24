#!/usr/bin/env python3
"""do_beta.py -- DO-Parabeln am Translationspunkt ueber die symmetrischen Abbildungen beta (Satz A, STAERKE5-BUESCHEL).

Aufruf:  python3 do_beta.py <name> <P> ...      (Ebenen aus ebenen.QUASI, P = 'inf' oder Steigung)
Koordinaten wie koord.py (Tangente S0 = C_j, j = 0 bzw. inf fuer P = 0; P senkrecht), Spreizmenge Phi = {phi_k}.
Ist Phi nicht additiv abgeschlossen, gibt es nach Satz A (unter Satz W) keine DO-Parabel in T.  Sonst werden
alle additiven Bijektionen beta: S0 -> Phi mit beta(c)(x) = beta(x)(c) gezaehlt (Rueckverfolgung ueber eine
Basis b_1..b_n von S0 ueber GF(p): beta(b_i) in Phi mit beta(b_i)(b_l) = beta(b_l)(b_i) fuer l < i).
Jedes beta liefert Q(x) = beta(x)(x)/2; jedes Q wird direkt geprueft: Q(x) != 0 fuer x != 0, Q - phi_k
hoechstens 2-zu-1 fuer jede Komponente, Q planar, und ob die Abbildungen Q_beta paarweise nur in 0 gleich sind.
Mit Umgebungsvariable CMDATEI wird das erste Q (als Abbildung S0 -> S0) fuer cmenge.c geschrieben.
Ausgabe: Zahl der beta (= |T_DO| unter Satz W; ohne Satz W eine untere Schranke fuer |T|), |A| = Zahl + 1.
"""
import os
import sys
import koord


def main():
    name = sys.argv[1]
    for Ps in sys.argv[2:]:
        P = Ps if Ps == 'inf' else int(Ps)
        j = 0 if P != 0 else 'inf'
        Q, addS, addP, phis, keys = koord.koordinaten(name, P, j)
        p = next(d for d in range(2, Q + 1) if Q % d == 0)
        subP = [[next(c for c in range(Q) if addP[c][b] == a) for b in range(Q)] for a in range(Q)]
        Phi = {tuple(f) for f in phis}
        fadd = lambda f, g: tuple(addP[f[x]][g[x]] for x in range(Q))
        if not all(fadd(f, g) in Phi for f in Phi for g in Phi):
            print('%s P=%s: Phi nicht additiv -> |T_DO| = 0' % (name, Ps))
            continue
        # Basis von S0 und Koordinaten jedes Elements als Folge von Basisvielfachen
        bas, span = [], {0: ()}
        for e in range(Q):
            if e in span:
                continue
            neu = {}
            for v, c in span.items():
                w = v
                for t in range(1, p):
                    w = addS[w][e]
                    neu[w] = c + ((len(bas), t),)
            span.update(neu)
            bas.append(e)
        n = len(bas)
        null = tuple([0] * Q)
        Phil = sorted(Phi)
        def mult(f, t):
            g = null
            for _ in range(t):
                g = fadd(g, f)
            return g
        loesungen = []
        def bt(wahl):
            i = len(wahl)
            if i == n:
                loesungen.append(list(wahl))
                return
            for f in Phil:
                if all(f[bas[l]] == wahl[l][bas[i]] for l in range(i)):
                    wahl.append(f)
                    bt(wahl)
                    wahl.pop()
        bt([])
        anzahl, fehler, Qs = 0, 0, []
        for wahl in loesungen:
            beta = {}
            for v, c in span.items():
                f = null
                for (i, t) in c:
                    f = fadd(f, mult(wahl[i], t))
                beta[v] = f
            if sum(1 for f in beta.values() if f == null) != 1:
                continue
            anzahl += 1
            fQ = [0] * Q
            for x in range(Q):
                r = 0
                for _ in range((p + 1) // 2):
                    r = addP[r][beta[x][x]]
                fQ[x] = r
            ok = all(fQ[x] != 0 for x in range(1, Q))
            for ph in phis:
                cnt = {}
                for x in range(Q):
                    v = subP[fQ[x]][ph[x]]
                    cnt[v] = cnt.get(v, 0) + 1
                ok = ok and max(cnt.values()) <= 2
            for a in range(1, Q):
                ok = ok and len({subP[fQ[addS[x][a]]][fQ[x]] for x in range(Q)}) == Q
            fehler += not ok
            Qs.append(fQ)
        paare = sum(1 for i in range(len(Qs)) for l in range(i)
                    if any(Qs[i][x] == Qs[l][x] for x in range(1, Q)))
        print('%s P=%s: Phi additiv, |T_DO| = %d, |A| = %d, Paare mit gemeinsamem Punkt ausser 0: %d, Fehler %d'
              % (name, Ps, anzahl, anzahl + 1, paare, fehler))
        if os.environ.get('CMDATEI') and Qs:
            # erstes Q als Funktion S0 -> S0 (Gruppenisomorphismus psi: C_P -> S0 ueber Basen) fuer cmenge.c
            bP, spanP = [], {0: ()}
            for e in range(Q):
                if e in spanP:
                    continue
                neu = {}
                for v, c in spanP.items():
                    w = v
                    for t in range(1, p):
                        w = addP[w][e]
                        neu[w] = c + ((len(bP), t),)
                spanP.update(neu)
                bP.append(e)
            psi = {}
            for v, c in spanP.items():
                w = 0
                for (i, t) in c:
                    for _ in range(t):
                        w = addS[w][bas[i]]
                psi[v] = w
            with open(os.environ['CMDATEI'], 'w') as fh:
                fh.write('%d\n' % Q)
                for r in addS:
                    fh.write(' '.join(map(str, r)) + '\n')
                fh.write(' '.join(str(psi[Qs[0][x]]) for x in range(Q)) + '\n')


if __name__ == '__main__':
    main()
