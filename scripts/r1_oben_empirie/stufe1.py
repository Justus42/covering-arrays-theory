#!/usr/bin/env python3
"""R1-OBEN-EMPIRIE, Stufe 1: Bestandsaufnahme Delta(3, q+2, q) fuer ungerades 7 <= q <= 31.

Auftrag: docs/fernziel/AUFTRAG_R1_OBEN_EMPIRIE.md.  Nur Python-Standardbibliothek.

Delta = N - q^3 mit N = kleinstes N in ca-tools table/ca_frame.csv (t = 3, v = q,
k >= q + 2; CAN ist monoton in k).  derived.csv und EXTERNAL.csv werden ebenfalls
durchsucht (Kontrolle, dort nur grosse k).  Fuer q = 27, 29, 31 hat ca-tools keinen
Eintrag (t = 3 endet bei v = 25); dort stehen Werte bekannter Fusionsbauten
(CKRS 2010, Lemma 3.1), als Zeilenzahl ausgezaehlt, nicht als Array verifiziert,
ausser q = 31 (R1_OBEN, N = 32767).

Aufruf:  python3 scripts/r1_oben_empirie/stufe1.py <ca-tools/table> [--write]
Ausgabe: Protokoll auf stdout; mit --write data/r1_oben_empirie_stufe1.csv.
"""
import csv
import math
import os
import sys

QS = list(range(7, 32, 2))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def is_prime(n):
    return n >= 2 and all(n % p for p in range(2, math.isqrt(n) + 1))


def prime_power(n):
    for p in range(2, n + 1):
        if n % p == 0:
            m = n
            while m % p == 0:
                m //= p
            return m == 1
    return False


# ---------------------------------------------------------------- Tabelle
def table_best(tdir):
    out = {}
    fr = list(csv.DictReader(open(os.path.join(tdir, 'ca_frame.csv'))))
    der = list(csv.DictReader(open(os.path.join(tdir, 'derived.csv'))))
    ext = list(csv.DictReader(open(os.path.join(tdir, 'EXTERNAL.csv'))))
    for q in QS:
        best = None
        for src, rows, ckey in (('ca_frame', fr, 'construction'),
                                ('derived', der, 'arithmetic'),
                                ('EXTERNAL', ext, 'source_detail')):
            for r in rows:
                if r['t'] != '3' or r['v'] != str(q) or int(r['k']) < q + 2:
                    continue
                N = int(r['N'])
                if best is None or N < best[0]:
                    best = (N, int(r['k']), src, r.get('id', ''), r[ckey])
        out[q] = best
    return out


def bauart(constr):
    c = constr.lower()
    if 'coset-lift' in c and 'baer' in c:
        return 'Coset-Lift Baer (LIN-2D)'
    if 'coset-lift' in c:
        return 'Coset-Lift Primzahl (Phase 8)'
    if 'fuse fuse' in c:
        return 'Fusion Q=q+2 + postop'
    if 'fuse' in c:
        return 'Fusion Q=q+1 + postop'
    if 'erasure' in c:
        return 'Symbol-Erasure (Zutat)'
    if 'tabu' in c:
        return 'Tabu-Zeilenstreichung'
    return constr[:40]


# ------------------------------------------------- Fusion ueber Primkoerper
def fusion_prime(q, Q):
    """Bush-OA(Q^3; 3, Q+1, Q) ueber GF(Q), Q prim, Q > q; behalte q+2 Spalten,
    fusioniere Q-q Symbolpaare, streiche Duplikate.  Gibt min. Zeilenzahl ueber
    einige Spalten-/Paarwahlen zurueck (Ueberdeckung nach CKRS Lemma 3.1; hier nicht
    als Array geprueft)."""
    assert is_prime(Q) and Q - q >= 1
    xs = list(range(Q))
    best = None
    # Paarwahlen: merge q+i -> i (i < Q-q) bzw. q+i -> q-1-i
    maps = []
    for variant in range(2):
        pi = list(range(Q))
        for i in range(Q - q):
            pi[q + i] = i if variant == 0 else q - 1 - i
        maps.append(pi)
    for pi in maps:
        for drop in range(Q + 1):  # Spalten 0..Q-1 = Auswertung, Q = Leitkoeffizient
            keep = [c for c in range(Q + 1) if c != drop][: q + 2]
            seen = set()
            for a in range(Q):
                for b in range(Q):
                    for c in range(Q):
                        row = tuple(pi[(a * x * x + b * x + c) % Q] if col < Q else pi[a]
                                    for col in keep for x in (col,))
                        seen.add(row)
            n = len(seen)
            if best is None or n < best[0]:
                best = (n, drop, pi[q:])
    return best


# ------------------------------------------------------------- Anpassung
def fit(points):
    """log Delta = log C + alpha log q, kleinste Quadrate."""
    xs = [math.log(q) for q, _ in points]
    ys = [math.log(d) for _, d in points]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    a = sxy / sxx
    c = math.exp(my - a * mx)
    res = [y - (math.log(c) + a * x) for x, y in zip(xs, ys)]
    rss = sum(r * r for r in res)
    se = math.sqrt(rss / (n - 2) / sxx) if n > 2 else float('nan')
    return a, c, se, rss


def fixed(points, alpha):
    """Bester Vorfaktor bei festem Exponenten (log-Raum) und RSS."""
    lc = sum(math.log(d) - alpha * math.log(q) for q, d in points) / len(points)
    rss = sum((math.log(d) - alpha * math.log(q) - lc) ** 2 for q, d in points)
    return math.exp(lc), rss


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    tdir = sys.argv[1]
    write = '--write' in sys.argv
    tb = table_best(tdir)

    lower = {}
    with open(os.path.join(ROOT, 'data', 'r1_untergrenzen.csv')) as f:
        for r in csv.DictReader(f):
            lower[int(r['q'])] = int(r['max'])
    lower_note = {7: 'd=14 nach Manuskript-Bemerkung (Hall+BBFT, 1985305); CSV 11'}
    lower[7] = 14

    # eigene Bauten des Repos (Delta, Quelle)
    own = {
        7: [(595 - 343, 'ansatzA CA_595_3_9_7 (results)'), (511 - 343, 'Fusion Q=8 (R1_OBEN)')],
        9: [(945 - 729, 'LIN-2D Baer m=105 (ca-tools #91-Nachfolger)'), (1017 - 729, 'Phase 8 m=113')],
        11: [(1870 - 1331, 'Phase 8 m=170')],
        13: [(3094 - 2197, 'Phase 8 m=238')],
        17: [(412 * 17 - 4913, 'Phase 8 m=412 (Liste data/phase8)')],
        19: [(9747 - 6859, 'Phase 8 m=513')],
        23: [(746 * 23 - 12167, 'Phase 8 m=746')],
        25: [(18625 - 15625, 'LIN-2D Baer m=745')],
        29: [(1190 * 29 - 24389, 'Phase 8 m=1190 (Liste, k=q+2)')],
        31: [(32767 - 29791, 'Fusion Q=32 Hyperoval (R1_OBEN)'), (1356 * 31 - 29791, 'Phase 8 m=1356')],
    }

    # Fusionsbauten fuer q ohne Tabellenwert (Q = q + 2 prim)
    fus = {}
    for q, Q in ((27, 29), (29, 31)):
        n, drop, merged = fusion_prime(q, Q)
        fus[q] = (n, Q, drop)
        print(f'Fusion q={q} aus Q={Q}: N={n} (Q^3={Q**3}), gestrichene Spalte {drop}, '
              f'Symbole {merged} fusioniert; Delta={n - q**3}')
    fus[31] = (32767, 32, None)

    rows = []
    print()
    hdr = ('q', 'N', 'k', 'Delta', 'Quelle', 'Bauart', 'Delta/q^2', 'Delta/q^1.5', 'd(q)', 'Delta/d')
    print(' | '.join(hdr))
    for q in QS:
        t = tb[q]
        if t is not None:
            N, k, src, rid, constr = t
            ba = bauart(constr)
            quelle = f'ca-tools {src} {rid}'
        else:
            N, Q, drop = fus[q]
            k = q + 2
            ba = f'Fusion Q={Q}' + (' (Hyperoval)' if Q == 32 else ' (ausgezaehlt, C)')
            quelle = 'eigen R1_OBEN' if q == 31 else 'diese Auswertung'
        D = N - q ** 3
        d = lower[q]
        rows.append(dict(q=q, N=N, k=k, Delta=D, quelle=quelle, bauart=ba,
                         r2=D / q ** 2, r15=D / q ** 1.5, d=d, ratio=D / d,
                         eigen='; '.join(f'{x} {s}' for x, s in own.get(q, []))))
        print(f'{q} | {N} | {k} | {D} | {quelle} | {ba} | {D / q**2:.3f} | {D / q**1.5:.3f} | {d} | {D / d:.1f}')

    print('\nEigene Bauten (Delta):')
    for q in QS:
        if q in own:
            print(f'  q={q}: ' + '; '.join(f'{x} [{s}]' for x, s in own[q]))

    # Anpassungen
    P_tab = [(r['q'], r['Delta']) for r in rows if r['q'] <= 25]
    P_all = [(r['q'], r['Delta']) for r in rows]
    fusion_q = {r['q'] for r in rows if 'Fusion' in r['bauart'] or 'Erasure' in r['bauart']}
    P_nofus = [(q, d) for q, d in P_all if q not in fusion_q]
    P_fus = [(q, d) for q, d in P_all if q in fusion_q]
    P_low = [(q, lower[q]) for q in QS]
    print('\nAnpassung log Delta = log C + alpha log q (kleinste Quadrate):')
    sets = [('Tabelle q=7..25', P_tab), ('alle q=7..31', P_all),
            ('ohne Fusion/Erasure', P_nofus), ('nur Fusion/Erasure', P_fus),
            ('Untergrenzen d(q)', P_low)]
    fits = []
    for name, P in sets:
        a, c, se, rss = fit(P)
        c2, rss2 = fixed(P, 2.0)
        c15, rss15 = fixed(P, 1.5)
        c3, rss3 = fixed(P, 3.0)
        fits.append((name, len(P), a, se, c, rss, c15, rss15, c2, rss2, rss3))
        print(f'  {name:22s} n={len(P):2d} alpha={a:.3f} (+-{se:.3f})  C={c:.3f}  RSS={rss:.3f} | '
              f'fest 3/2: C={c15:.2f} RSS={rss15:.3f} | fest 2: C={c2:.2f} RSS={rss2:.3f} | fest 3: RSS={rss3:.3f}')
        print(f'    Punkte: {[q for q, _ in P]}')

    # Familien einzeln (Werte aus Tabelle bzw. eigenen Bauten, siehe oben)
    print('\nFamilien:')
    fam = {
        'Fusion Q=q+1 (q=2^h-1), Tabelle/postop': [(7, 127), (15, 712), (31, 2976)],
        'Fusion Q=q+1 ohne postop (Q^3-1-q^3)': [(7, 168), (15, 720), (31, 2976)],
        'Fusion Q=q+2 (+postop bei 17,21; Erasure 23)': [(17, 1865), (21, 2856), (23, 3417), (27, 4704), (29, 5400)],
        'Coset-Lift Baer (q Quadrat)': [(9, 216), (25, 3000)],
        'Coset-Lift Primzahl (Phase 8)': [(11, 539), (13, 897), (17, 2091), (19, 2888), (23, 4991), (29, 10121), (31, 12245)],
    }
    for name, P in fam.items():
        a, c, se, rss = fit(P)
        print(f'  {name}: alpha={a:.3f}' + (f' (+-{se:.3f})' if len(P) > 2 else '') +
              '  ' + ', '.join(f'q={q}: D/q^2={d / q**2:.3f}, D/q^2.5={d / q**2.5:.3f}, D/q^3={d / q**3:.3f}'
                               for q, d in P))
    print('\nPostop-Gewinn gegen reine Fusion (Q^3 - Tabelle) / (Q^3 - q^3):')
    for q, Q in ((7, 8), (15, 16), (17, 19), (21, 23), (23, 25)):
        N = tb[q][0]
        raw = Q ** 3 - (1 if Q in (8, 16) else 2)  # Duplikate nach Fusion (gezaehlt q=27,29: 2)
        print(f'  q={q} Q={Q}: Fusion {raw}, Tabelle {N}, Gewinn {raw - N} '
              f'= {(raw - N) / (raw - q**3):.3f} von Delta_Fusion {raw - q**3}')

    # untere Huelle: Delta/q^2 und Delta/q^1.5 Minimum
    print('\nMinimum Delta/q^2 ueber q:', min((r['r2'], r['q']) for r in rows))
    print('Minimum Delta/q^1.5 ueber q:', min((r['r15'], r['q']) for r in rows))

    if write:
        out = os.path.join(ROOT, 'data', 'r1_oben_empirie_stufe1.csv')
        with open(out, 'w', newline='') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['q', 'N', 'k', 'Delta', 'quelle', 'bauart', 'Delta_q2', 'Delta_q15',
                        'd_unten', 'Delta_d', 'eigene_bauten'])
            for r in rows:
                w.writerow([r['q'], r['N'], r['k'], r['Delta'], r['quelle'], r['bauart'],
                            f"{r['r2']:.4f}", f"{r['r15']:.4f}", r['d'], f"{r['ratio']:.2f}", r['eigen']])
        print('geschrieben:', out)
    print('Hinweis d(7):', lower_note[7])


if __name__ == '__main__':
    main()
