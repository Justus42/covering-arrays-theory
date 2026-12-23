#!/usr/bin/env python3
"""STAERKE5-BZ: Treiber (nur Standardbibliothek).

Aufruf: bz.py PROFIL-BINARY ARBEITSVERZEICHNIS TEIL
  TEIL = formel   Lemma G: Teilbogenzahlen M_m, universell bis m = 5, Formel fuer M_6
                  (PG(2,q), q = 5, 7, 8, 9, 11, 13; alle Lagenbahnen der Ordnung 9)
  TEIL = gerade   Lemma P: Boegen der Form in PG(2,4), PG(2,8), PG(2,16) (16: nur Formel und Stichprobe)
  TEIL = fahnen   PG(2,q), q = 7, 9, 11, 13, und Ordnung 9: Paare, Punkte, Fahnen, Beruehrbueschel je Lagenbahn
  TEIL = f2       Lemma T (c): Rang der Inzidenzmatrix ueber GF(2)
  TEIL = lokal    Netze, Familien und Lokalformen: PG(2,8) (Satz 8), PG(2,7), PG(2,9), Ordnung 9
                  (braucht BOEGEN-BINARY und UEBERDECKUNG-BINARY als 4. und 5. Argument)
Ebenen und Lagenbahnen der Ordnung 9 kommen unveraendert aus ../staerke5_ohne_e (ebenen.py, bahnen.py).
"""
import os
import subprocess
import sys
from math import comb

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'staerke5_ohne_e'))
import bahnen   # noqa: E402
import ebenen   # noqa: E402


def koerper(q):
    """GF(q) fuer die hier gebrauchten q (ebenen.GF prueft die Koerperaxiome)."""
    tab = {4: (2, 2, [1, 1]), 8: (2, 3, [1, 1, 0]), 16: (2, 4, [1, 1, 0, 0]),
           5: (5, 1, [0]), 7: (7, 1, [0]), 11: (11, 1, [0]), 13: (13, 1, [0]),
           9: (3, 2, [2, 0])}
    p, n, mod = tab[q]
    F = ebenen.GF(p, n, mod)
    assert all(F.inv[a] is not None for a in range(1, q))
    return F


def pg(q):
    F = koerper(q)
    pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    idx = {p: i for i, p in enumerate(pts)}
    A, M = F.add, F.mul
    g = [[idx[p] for p in pts if A[A[M[a][p[0]]][M[b][p[1]]]][M[c][p[2]]] == 0] for (a, b, c) in pts]
    g = ebenen.normalisiere(g)
    ebenen.axiome(g, q)
    return g


def lage0(g):
    """Eine Lage: Punkt 0 und die ersten beiden Geraden durch ihn."""
    d = [L for L, x in enumerate(g) if 0 in x]
    return (0, d[0], d[1])


def profil(binary, work, name, g, q, lagen, opts=()):
    pfad = os.path.join(work, name + '.txt')
    ebenen.schreibe(g, q, pfad)
    ein = ''.join('%d %d %d\n' % l for l in lagen)
    out = subprocess.run([binary, *opts, pfad], input=ein, capture_output=True, text=True, check=True).stdout
    res, cur = [], None
    for z in out.splitlines():
        t = z.split()
        if t[0] == 'LAGE':
            cur = {}
            res.append(cur)
        elif t[0] == 'FAHNE':
            i = t.index('|')
            cur['FAHNE'] = [int(x) for x in t[1:i]]
            cur['BUE'] = [int(x) for x in t[i + 1:]]
        else:
            cur[t[0]] = [int(x) for x in t[1:]]
    assert len(res) == len(lagen)
    return res


# ------------------------------------------------------------------ Lemma G

def universell(q):
    """M_0..M_5, der universelle Teil von 6 M_6 und der universelle Teil von F2 (Bericht, Lemma G), exakt."""
    c = comb
    M1 = (q - 1) * q
    M2 = c(q - 1, 2) * q * q
    M3 = c(q - 1, 3) * (q ** 3 - q ** 2)
    M4, r = divmod(M3 * (q - 4) * (q - 3), 4)
    assert r == 0
    E4 = 2 * q * c(q, 2) * c(q - 1, 2) * c(q - 3, 2)
    M5, r = divmod(M4 * ((q - 5) * (q - 6) + 3) - E4, 5)
    assert r == 0
    # 6 M_6 = U6x6 + 2 F2 - 2 G
    U6x6 = (M5 * ((q - 6) * (q - 10) + 15) - ((q - 5) * (q - 6) + 3) * E4 + E4
            - (q - 5) * (3 * M4 - E4))
    # F2 = F2u + H - 2 Psi + PhiA + PhiB
    F2u = (q * q * c(q - 1, 2) ** 2 - q * q * (q - 1) * c(q - 1, 2)
           + 2 * (c(q, 2) ** 2 * c(q - 2, 2) - (q - 1) * c(q, 2) ** 2 + c(q, 2) * q * (q - 1)))
    return [1, M1, M2, M3, M4, M5], U6x6, F2u


def teil_formel(binary, work):
    print('Lemma G: M_m = Zahl der Teilboegen der Form mit m Punkten.  M_1..M_5 universell,')
    print('         6 M_6 = U(q) + 2 F2 - 2 G,  F2 = F2u(q) + H - 2 Psi + PhiA + PhiB.')
    fehler = 0
    print('PG(2,q), eine Lage (alle Lagen gleichwertig):')
    print('    q |         M_4 |          M_5 |          M_6 |       F2        G |     H   Psi  PhiA  PhiB | q^2(q-1)^2/4 | M_1..M_5 | M_6    | F2')
    for q in (5, 7, 8, 9, 11, 13):
        g = pg(q)
        r = profil(binary, work, 'pg%d' % q, g, q, [lage0(g)], ['-m', '6'])[0]
        uni, U6, F2u = universell(q)
        M = r['M'] + [0] * 7
        ok5 = r['M'][:6] == uni[:len(r['M'][:6])]
        F2, G, H, Psi, PhA, PhB = r['INV']
        ok6 = q < 7 or 6 * M[6] == U6 + 2 * F2 - 2 * G
        okf = F2 == F2u + H - 2 * Psi + PhA + PhB
        hpg = q * q * (q - 1) ** 2 // 4 if q % 2 else 0
        okh = q % 2 == 0 or (H == hpg and Psi == 0 and PhA == 0 and PhB == 0)
        fehler += (not ok5) + (not ok6) + (not okf) + (not okh)
        print('  %3d | %11d | %12d | %12d | %8d %8d | %5d %5d %5d %5d | %12s | %-8s | %-6s | %s' %
              (q, M[4], M[5], M[6], F2, G, H, Psi, PhA, PhB, hpg if q % 2 else '-',
               'gleich' if ok5 else 'FEHLER', ('gleich' if ok6 else 'FEHLER') if q >= 7 else '-',
               'gleich' if okf and okh else 'FEHLER'))
    print('Ordnung 9, je Lagenbahn ein Vertreter (Bahnen aus staerke5_ohne_e/bahnen.py); PG(2,9): M_6 = 528768, M_7 = 46656, M_8 = 1296:')
    print('  Ebene    Lage (V A B)  Bahn |    M_6    M_7   M_8 |    F2     G |    H  Psi PhiA PhiB | M_6-M_6(PG) | M_1..M_5 | M_6    | F2')
    uni, U6, F2u = universell(9)
    g = pg(9)
    rpg = profil(binary, work, 'pg9', g, 9, [lage0(g)])[0]
    zeilen = [('pg9', lage0(g), 4095, rpg)]
    for name in ('hall9', 'hall9d', 'hughes9'):
        g, q, b, _ = bahnen.bahnen(name)
        rs = profil(binary, work, name, g, 9, [l for l, _ in b])
        zeilen += [(name, l, c, r) for (l, c), r in zip(b, rs)]
    mehr6 = mehr7 = lagen = 0
    for name, l, c, r in zeilen:
        F2, G, H, Psi, PhA, PhB = r['INV']
        ok5 = r['M'][:6] == uni
        ok6 = 6 * r['M'][6] == U6 + 2 * F2 - 2 * G
        okf = F2 == F2u + H - 2 * Psi + PhA + PhB
        d = r['M'][6] - rpg['M'][6]
        okd = 3 * d == (F2 - rpg['INV'][0]) - (G - rpg['INV'][1])
        fehler += (not ok5) + (not ok6) + (not okf) + (not okd)
        if name != 'pg9':
            lagen += c
            mehr6 += c * (r['M'][6] > rpg['M'][6])
            mehr7 += c * (r['M'][7] > rpg['M'][7])
            assert r['M'][8] < rpg['M'][8]
        print('  %-8s %3d %3d %3d %5d | %6d %6d %5d | %5d %5d | %4d %4d %4d %4d | %6d | %-8s | %-6s | %s' %
              (name, l[0], l[1], l[2], c, r['M'][6], r['M'][7], r['M'][8], F2, G, H, Psi, PhA, PhB, d,
               'gleich' if ok5 else 'FEHLER', 'gleich' if ok6 and okd else 'FEHLER', 'gleich' if okf else 'FEHLER'))
    print('  nicht desarguessche Lagen (von %d) mit M_6 > M_6(PG): %d; mit M_7 > M_7(PG): %d; mit M_8 >= M_8(PG): 0' % (lagen, mehr6, mehr7))
    print('Lemma G: Fehler %d' % fehler)
    return fehler


# ------------------------------------------------------------------ Lemma P

def teil_gerade(binary, work):
    print('Lemma P: Boegen der Form in PG(2,q), q gerade.  Regulaere Hyperovale durch V: q^2 (q-1) (q+2) (q >= 8).')
    print('    q | N_Form | q^2(q-1)(q+2) | 3 q^2 (q-1) | 2 q^2 (q-1) | Paare: min max, mit >= 3(q-1), alle | 3(q-1)')
    fehler = 0
    for q in (4, 8):
        g = pg(q)
        r = profil(binary, work, 'pg%d' % q, g, q, [lage0(g)])[0]
        N = r['M'][q - 1]
        soll = q * q * (q - 1) * (q + 2)
        if q == 8:
            fehler += N != soll or r['PAAR'][0] < 3 * (q - 1)
        print('  %3d | %6d | %13d | %11d | %11d | %d %d, %d, %d | %d' %
              (q, N, soll, 3 * q * q * (q - 1), 2 * q * q * (q - 1), *r['PAAR'], 3 * (q - 1)))
    # q = 16: je regulaerer Familie nachrechnen, dass y = a + b x + c g(x) (x != 0) ein Bogen der Form ist
    q = 16
    F = koerper(q)
    A, M = F.add, F.mul

    def ist_bogen(w):     # w[x-1] = y-Wert bei x = 1..q-1; keine drei Punkte auf y = m x + t
        for m in range(q):
            z = {}
            for x in range(1, q):
                t = A[w[x - 1]][M[m][x]]           # Charakteristik 2: y - m x = y + m x
                z[t] = z.get(t, 0) + 1
                if z[t] > 2:
                    return False
        return True
    fam = {'x^2': lambda x: M[x][x], 'x^(q/2)': lambda x: F.pw(x, q // 2)}
    for x0 in range(q):
        fam['1/(x+%d)' % x0] = (lambda x, x0=x0: F.inv[A[x][x0]] if x != x0 else 0)
    alle = set()
    gesamt = 0
    for name, gf in fam.items():
        gx = [gf(x) for x in range(1, q)]
        for a in range(q):
            for b in range(q):
                for c in range(1, q):
                    w = tuple(A[A[a][M[b][x]]][M[c][gx[x - 1]]] for x in range(1, q))
                    gesamt += 1
                    if not ist_bogen(w):
                        fehler += 1
                    alle.add(w)
    soll = q * q * (q - 1) * (q + 2)
    fehler += len(alle) != soll
    print('  %3d | >= %d verschiedene Boegen der Form aus %d Familien y = a + b x + c g(x) (alle als Bogen geprueft, '
          'Soll %d) | 3 q^2 (q-1) = %d' % (q, len(alle), len(fam), soll, 3 * q * q * (q - 1)))
    print('Lemma P: Fehler %d' % fehler)
    return fehler


# ------------------------------------------------------------------ Fahnen

def teil_fahnen(binary, work):
    print('Paare, Punkte, Fahnen und Beruehrbueschel je Lage.  Eine Lokalform verlangt je Paar >= 3(q-1) Boegen, je sichtbarem')
    print('Punkt >= 3q(q-1), je Fahne (u, t) >= 6(q-1) Boegen mit Tangente t in u und 6 Beruehrbueschel (Lemma B).')
    print('  Ebene    Lage (V A B)  Bahn | Boegen | Paare: min max, mit >= 3(q-1), alle | Punkte: min max, mit >= 3q(q-1), alle | '
          'Fahnen: min max, mit >= 6(q-1), alle | Fahnen mit 0,1,..,8,9+ Beruehrbuescheln')
    zeilen = []
    for q in (7, 9, 11, 13):
        g = pg(q)
        zeilen.append(('pg%d' % q, q, lage0(g), (q * q + q + 1) * (q + 1) * q // 2,
                       profil(binary, work, 'pg%d' % q, g, q, [lage0(g)], ['-f', '-v'])[0]))
    for name in ('hall9', 'hall9d', 'hughes9'):
        g, q, b, _ = bahnen.bahnen(name)
        rs = profil(binary, work, name, g, 9, [l for l, _ in b], ['-f', '-v'])
        zeilen += [(name, 9, l, c, r) for (l, c), r in zip(b, rs)]
    fehler = 0
    paar_gross = fahne_gross = punkt_gross = 0
    for name, q, l, c, r in zeilen:
        print('  %-8s %3d %3d %3d %6d | %6d | %2d %3d, %4d, %5d | %3d %3d, %3d, %3d | %2d %3d, %4d, %4d | %s' %
              (name, l[0], l[1], l[2], c, r['M'][q - 1], *r['PAAR'], *r['PUNKT'], *r['FAHNE'], ' '.join(map(str, r['BUE']))))
        if name.startswith('pg'):
            n = q * q * (q - 1)
            fehler += (r['M'][q - 1] != 2 * n or r['PAAR'][:3] != [2 * (q - 1), 2 * (q - 1), 0]
                       or r['FAHNE'][:3] != [4 * (q - 1), 4 * (q - 1), 0] or r['PUNKT'][:3] != [2 * q * (q - 1), 2 * q * (q - 1), 0]
                       or r['BUE'] != [0] * 6 + [n] + [0] * 3)
        else:
            paar_gross += c * (r['PAAR'][2] > 0)
            fahne_gross += c * (r['FAHNE'][2] > 0)
            punkt_gross += c * (r['PUNKT'][2] > 0)
            fehler += r['PAAR'][0] != 0
    print('  nicht desarguessche Lagen der Ordnung 9 (von 12285) mit einem Paar mit >= 24 Boegen: %d; mit einer Fahne mit >= 48: %d; '
          'mit einem Punkt mit >= 216: %d' % (paar_gross, fahne_gross, punkt_gross))
    print('Fahnen: Fehler %d' % fehler)
    return fehler


# ------------------------------------------------------------------ Netze, Familien, Lokalformen

def boegen_liste(boegen, work, name, g, q, lage):
    """Alle Boegen der Form einer Lage als Woerter (Position je sichtbarer Geraden), mit boegen.c
    (staerke5_ohne_e, unveraendert).  Liefert (Woerter, Histogramm 'genau' je tau)."""
    pfad = os.path.join(work, name + '.txt')
    ebenen.schreibe(g, q, pfad)
    out = subprocess.run([boegen, '-b', pfad], input='L %d %d %d\n' % lage, capture_output=True, text=True,
                         check=True).stdout.splitlines()
    V = lage[0]
    sicht = [L for L, x in enumerate(g) if V in x and L not in lage[1:]]
    pos = {}
    for i, L in enumerate(sicht):
        for j, p in enumerate(x for x in g[L] if x != V):
            pos[p] = (i, j)
    woerter = []
    for z in out:
        t = z.split()
        if t[0] == 'B':
            w = [None] * (q - 1)
            for p in map(int, t[2:]):
                i, j = pos[p]
                w[i] = j
            assert None not in w
            woerter.append(tuple(w))
    kopf = [z for z in out if z.startswith('L ')][0].split('|')
    assert int(kopf[1]) == len(woerter) == len(set(woerter))
    return woerter, [int(x) for x in kopf[4].split()]


def zaehlung(woerter, q, ueberdeckung):
    """Netze (q^2 Boegen, paarweise hoechstens ein gemeinsamer Punkt), Familien (q-1 Netze, Boegen
    verschiedener Netze hoechstens zwei gemeinsame Punkte), vertraegliche Familienpaare (hoechstens
    drei gemeinsame Punkte ueber Kreuz) und Lokalformen (drei paarweise vertraegliche Familien)."""
    import itertools
    import collections
    n, k = len(woerter), q - 1
    paare = list(itertools.combinations(range(k), 2))
    spalte = {}
    for i, j in paare:
        for s in range(q):
            for t in range(q):
                spalte[(i, s, j, t)] = len(spalte)
    ein = '%d %d %d\n' % (len(spalte), n, len(paare)) + ''.join(
        ' '.join(str(spalte[(i, w[i], j, w[j])]) for i, j in paare) + '\n' for w in woerter)
    out = subprocess.run([ueberdeckung], input=ein, capture_output=True, text=True, check=True).stdout.splitlines()
    assert out[-1].startswith('ANZAHL')
    knoten = int(out[-1].split()[3])
    netze = [tuple(int(x) for x in z.split()[1:]) for z in out if z.startswith('L')]
    assert all(len(s) == q * q for s in netze)
    schlecht = {}
    for groesse in (3, 4):          # Boegen mit mindestens 3 bzw. 4 gemeinsamen Punkten, als Bitmasken
        d = collections.defaultdict(int)
        for i, w in enumerate(woerter):
            for pos in itertools.combinations(range(k), groesse):
                d[(pos, tuple(w[p] for p in pos))] |= 1 << i
        m = [0] * n
        for i, w in enumerate(woerter):
            for pos in itertools.combinations(range(k), groesse):
                m[i] |= d[(pos, tuple(w[p] for p in pos))]
        schlecht[groesse] = m
    N = len(netze)
    maske = [sum(1 << i for i in s) for s in netze]
    verboten = []
    for s in netze:
        m = 0
        for i in s:
            m |= schlecht[3][i]
        verboten.append(m)
    adj = [0] * N
    for i in range(N):
        for j in range(i + 1, N):
            if not verboten[i] & maske[j]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    familien = []

    def rec(cl, cand):
        if len(cl) == q - 1:
            familien.append(tuple(cl))
            return
        while cand:
            v = cand.bit_length() - 1
            cand &= ~(1 << v)
            nc = cand & adj[v]
            if len(cl) + 1 + bin(nc).count('1') >= q - 1:
                rec(cl + [v], nc)
    rec([], (1 << N) - 1)
    fm, fv = [], []
    for cl in familien:
        m = v = 0
        for x in cl:
            m |= maske[x]
            for i in netze[x]:
                v |= schlecht[4][i]
        fm.append(m)
        fv.append(v)
    NF = len(familien)
    fadj = [0] * NF
    fpaare = 0
    for i in range(NF):
        for j in range(i + 1, NF):
            if not fv[i] & fm[j]:
                fadj[i] |= 1 << j
                fadj[j] |= 1 << i
                fpaare += 1
    lokal = 0
    for i in range(NF):
        for j in range(i + 1, NF):
            if fadj[i] >> j & 1:
                lokal += bin((fadj[i] & fadj[j]) >> (j + 1)).count('1')
    grad = sorted(set(bin(a).count('1') for a in adj)) if N else []
    return dict(netze=netze, N=N, grade=grad, familien=familien, NF=NF, fpaare=fpaare, lokal=lokal,
                grad0=sum(1 for x in adj if x == 0), knoten=knoten)


def teil_lokal(binary, work, boegen, ueberdeckung):
    print('Netze, Familien und Lokalformen (L3) je Lage.  Netz: q^2 Boegen der Form, paarweise hoechstens ein gemeinsamer')
    print('sichtbarer Punkt.  Familie: q-1 Netze, Boegen verschiedener Netze hoechstens zwei gemeinsame Punkte.')
    print('Lokalform: drei Familien, ueber Kreuz hoechstens drei gemeinsame Punkte.')
    print('  Ebene    Lage (V A B) | Boegen (3q^2(q-1)) | Paare min (3(q-1)) | tau nach "genau" 0,1,2,3,4,5+ | Netze | '
          'Netzgrade | Familien | vertraegliche Familienpaare | Lokalformen')
    fehler = 0
    faelle = [('pg7', pg(7), 7, None), ('pg8', pg(8), 8, None), ('pg9', pg(9), 9, None)]
    for name in ('hall9', 'hall9d', 'hughes9'):
        g, q, b, _ = bahnen.bahnen(name)
        faelle += [(name, g, 9, l) for l, _ in b]
    for name, g, q, l in faelle:
        l = l or lage0(g)
        w, genau = boegen_liste(boegen, work, name, g, q, l)
        r = profil(binary, work, name, g, q, [l], ['-v'])[0]
        assert r['M'][q - 1] == len(w)
        z = zaehlung(w, q, ueberdeckung)
        print('  %-8s %3d %3d %3d | %5d (%5d) | %3d (%2d) | %s | %5d | %s | %3d | %3d | %3d' %
              (name, l[0], l[1], l[2], len(w), 3 * q * q * (q - 1), r['PAAR'][0], 3 * (q - 1),
               ' '.join(map(str, genau)), z['N'], z['grade'], z['NF'], z['fpaare'], z['lokal']))
        if name == 'pg8':
            # Typen: y = a + b x + c g(x), g = x^2, x^(q/2), 1/(x + x0); reine Netze = festes (g, c)
            F = koerper(8)
            A, M = F.add, F.mul
            fam = {'x^2': lambda x: M[x][x], 'x^4': lambda x: F.pw(x, 4)}
            for x0 in range(8):
                fam['1/(x+%d)' % x0] = (lambda x, x0=x0: F.inv[A[x][x0]] if x != x0 else 0)
            rein = set()
            alle = set()
            for nm, gf in fam.items():
                for c in range(1, 8):
                    s = frozenset(tuple(A[A[a][M[bb][x]]][M[c][gf(x)]] for x in range(1, 8)) for a in range(8) for bb in range(8))
                    rein.add(s)
                    alle |= s
            # Vergleich als Mengen von Punktmengen: Woerter aus boegen in Koordinaten der Ebene zurueckrechnen
            # ist nicht noetig; es genuegt die Zahl der Netze in Familien und ihre Disjunktheit.
            innetz = set(x for cl in z['familien'] for x in cl)
            print('           PG(2,8): %d Boegen aus 10 Familien y = a + b x + c g(x) (g = x^2, x^4, 1/(x+x0)), %d reine Netze; '
                  'Netze in Familien: %d, Netze ohne vertraegliches Netz (Grad 0): %d; Suchknoten der Netzaufzaehlung: %d' %
                  (len(alle), len(rein), len(innetz), z['grad0'], z['knoten']))
            fehler += (len(alle) != 4480 or len(rein) != 70 or len(innetz) != 70 or z['N'] != 5950 or z['NF'] != 10
                       or z['fpaare'] != 1 or z['lokal'] != 0 or genau != [0, 0, 0, 0, 15680, 0] or r['PAAR'][0] != 70
                       or z['grad0'] != 5880)
        if name in ('pg7', 'pg9'):
            fehler += z['NF'] != 2 or z['fpaare'] != 1 or z['lokal'] != 0
        if name not in ('pg7', 'pg8', 'pg9'):
            fehler += z['N'] != 0
    print('Lokal: Fehler %d' % fehler)
    return fehler


# ------------------------------------------------------------------ Lemma T (c)

def rang_f2(zeilen):
    """Rang ueber GF(2); zeilen als ganze Zahlen (Bitmasken)."""
    basis = {}
    for z in zeilen:
        while z:
            h = z.bit_length() - 1
            if h in basis:
                z ^= basis[h]
            else:
                basis[h] = z
                break
    return len(basis)


def teil_f2(binary, work):
    print('Lemma T (c): Rang ueber GF(2).  Ebene: Inzidenzmatrix (Soll q^2+q fuer ungerades q); Lage: Geraden nicht durch V')
    print('          gegen Punkte ungleich V (Soll q^2, also T(K) eindeutig fuer jede Transversale K).')
    fehler = 0
    for name in ('pg9', 'hall9', 'hall9d', 'hughes9', 'pg8'):
        if name == 'pg8':
            g, q = pg(8), 8
        else:
            g, q = ebenen.ebene(name)
        r1 = rang_f2([sum(1 << p for p in L) for L in g])
        V = 0
        r2 = rang_f2([sum(1 << p for p in L) for L in g if V not in L])
        soll1 = q * q + q if q % 2 else None
        if q % 2:
            fehler += r1 != soll1 or r2 != q * q
        print('  %-8s q=%d  Rang Ebene %d (Soll %s)  Rang Lage %d (q^2 = %d)' % (name, q, r1, soll1 if soll1 else '-', r2, q * q))
    print('Lemma T (c): Fehler %d' % fehler)
    return fehler


if __name__ == '__main__':
    binary, work, teil = sys.argv[1:4]
    if teil == 'lokal':
        sys.exit(1 if teil_lokal(binary, work, sys.argv[4], sys.argv[5]) else 0)
    sys.exit(1 if {'formel': teil_formel, 'gerade': teil_gerade, 'fahnen': teil_fahnen, 'f2': teil_f2}[teil](binary, work) else 0)
