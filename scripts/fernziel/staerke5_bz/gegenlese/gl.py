#!/usr/bin/env python3
"""Gegenlese zu STAERKE5-BZ (docs/fernziel/STAERKE5_BZ_FABLE.md): unabhaengige Rechnung, Treiber.

Aufruf: gl.py GL_LAGE-BINARY GL_NETZE-BINARY ARBEITSVERZEICHNIS

Benutzt nicht: profil.c, ueberdeckung.c, boegen.c, die Funktionen aus bz.py.
Benutzt: ebenen.ebene(name) aus ../../staerke5_ohne_e nur fuer die nicht desarguesschen Ebenen der
Ordnung 9 (Geradenlisten).  PG(2,q) wird hier selbst gebaut, mit eigener Koerperarithmetik und anderen
irreduziblen Polynomen als im Bericht (q = 8: x^3+x^2+1, q = 9: x^2+x+2, q = 16: x^4+x^3+1).
Die Sollwerte kommen aus ../output.txt (Ausgabe des Berichts, wird nur gelesen) und aus dem Berichtstext.
Nur Standardbibliothek.  Deterministisch; Laufzeiten gehen nach stderr.
"""
import os
import re
import subprocess
import sys
import time
from math import comb as C

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', '..', 'staerke5_ohne_e'))
import ebenen  # noqa: E402  (nur ebenen.ebene fuer hall9, hall9d, hughes9)

GL_LAGE, GL_NETZE, WORK = sys.argv[1:4]
abweichungen = 0
T0 = time.time()


def zeit(was):
    sys.stderr.write('[%7.1f s] %s\n' % (time.time() - T0, was))


def pruefe(text, ist, soll):
    """Eine Zeile Soll/Ist; zaehlt Abweichungen."""
    global abweichungen
    ok = ist == soll
    if not ok:
        abweichungen += 1
    print('  %-74s Ist %-22s Soll %-22s %s' % (text, ist, soll, 'gleich' if ok else 'ABWEICHUNG'))
    return ok


# ------------------------------------------------------------------ eigener Koerper, eigenes PG(2,q)

class Feld:
    """GF(p^h): Elemente 0..q-1 als Koeffizientenvektoren zur Basis p, Reduktion nach x^h = -(mod)."""

    def __init__(self, p, h, mod):
        q = p ** h
        self.q, self.p = q, p

        def ko(a):
            return [(a // p ** i) % p for i in range(h)]

        def zahl(c):
            return sum(ci * p ** i for i, ci in enumerate(c))

        self.add = [[zahl([(x + y) % p for x, y in zip(ko(a), ko(b))]) for b in range(q)] for a in range(q)]
        self.neg = [zahl([(-x) % p for x in ko(a)]) for a in range(q)]
        self.mul = [[0] * q for _ in range(q)]
        for a in range(q):
            for b in range(q):
                prod = [0] * (2 * h - 1)
                for i, x in enumerate(ko(a)):
                    for j, y in enumerate(ko(b)):
                        prod[i + j] = (prod[i + j] + x * y) % p
                for d in range(2 * h - 2, h - 1, -1):
                    c = prod[d]
                    prod[d] = 0
                    for i in range(h):
                        prod[d - h + i] = (prod[d - h + i] - c * mod[i]) % p
                self.mul[a][b] = zahl(prod[:h])
        self.inv = [None] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
        assert all(self.inv[a] is not None for a in range(1, q)), 'kein Koerper'
        # Stichproben der Axiome (Distributivitaet, Assoziativitaet) vollstaendig fuer kleine q
        if q <= 16:
            A, M = self.add, self.mul
            for a in range(q):
                for b in range(q):
                    assert M[a][b] == M[b][a]
                    for c in range(q):
                        assert M[a][A[b][c]] == A[M[a][b]][M[a][c]] and M[M[a][b]][c] == M[a][M[b][c]]

    def sub(self, a, b):
        return self.add[a][self.neg[b]]

    def pot(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r


FELDER = {5: (5, 1, [0]), 7: (7, 1, [0]), 11: (11, 1, [0]), 13: (13, 1, [0]),
          8: (2, 3, [1, 0, 1]), 9: (3, 2, [2, 1]), 16: (2, 4, [1, 0, 0, 1])}
_feld = {}


def feld(q):
    if q not in _feld:
        _feld[q] = Feld(*FELDER[q])
    return _feld[q]


def pg(q):
    """PG(2,q): Punkte (x,y) -> x*q+y, Fernpunkt der Steigung m -> q^2+m, V = Fernpunkt der Senkrechten -> q^2+q.
    Geraden: y = m x + t -> m*q+t; x = c -> q^2+c; Ferngerade -> q^2+q.
    Lage wie in Lemma P: V = q^2+q, a = Gerade x = 0 (Nummer q^2), b = Ferngerade (Nummer q^2+q).
    Sichtbare Geraden: x = 1..q-1 in dieser Reihenfolge; Position eines Punkts = y.  Ein Bogen der Form ist
    damit als Wort die Wertetabelle einer Funktion F_q^* -> F_q."""
    F = feld(q)
    A, M = F.add, F.mul
    g = []
    for m in range(q):
        for t in range(q):
            g.append([x * q + A[M[m][x]][t] for x in range(q)] + [q * q + m])
    for c in range(q):
        g.append([c * q + y for y in range(q)] + [q * q + q])
    g.append([q * q + m for m in range(q)] + [q * q + q])
    return g, (q * q + q, q * q, q * q + q)


def schreibe(g, q, name):
    pfad = os.path.join(WORK, name + '.ebene')
    with open(pfad, 'w') as f:
        f.write('%d\n' % q)
        for L in g:
            f.write(' '.join(map(str, L)) + '\n')
    return pfad


def lage(pfad, V, A, B, *opts):
    out = subprocess.run([GL_LAGE, pfad, str(V), str(A), str(B), *opts], capture_output=True, text=True)
    if out.returncode:
        raise SystemExit('gl_lage: ' + out.stderr)
    r = {}
    for z in out.stdout.splitlines():
        t = z.split()
        r[t[0]] = [int(x) for x in t[1:]]
    return r


# ------------------------------------------------------------------ Sollwerte aus ../output.txt

def lies_soll():
    soll = {'G_pg': {}, 'G_9': {}, 'F': {}, 'N': {}}
    teil = None
    for z in open(os.path.join(HIER, '..', 'output.txt')):
        if z.startswith('== '):
            teil = z.strip()
            continue
        m = re.match(r'\s+(pg\d+|hall9d?|hughes9)\s+(.*)', z)
        if teil.startswith('== Lemma G'):
            if m:
                v = [int(x) for x in re.findall(r'-?\d+', m.group(2))]
                # V A B Bahn | M6 M7 M8 | F2 G | H Psi PhiA PhiB | diff
                soll['G_9'][(m.group(1),) + tuple(v[:3])] = dict(bahn=v[3], M6=v[4], M7=v[5], M8=v[6], F2=v[7], G=v[8],
                                                               H=v[9], Psi=v[10], PhiA=v[11], PhiB=v[12], diff=v[13])
            elif re.match(r'\s+\d+ \|', z):
                v = [int(x) for x in re.findall(r'-?\d+', z.split('| gleich')[0].replace('| -', '|'))]
                soll['G_pg'][v[0]] = dict(M4=v[1], M5=v[2], M6=v[3], F2=v[4], G=v[5], H=v[6], Psi=v[7], PhiA=v[8], PhiB=v[9])
        elif teil.startswith('== Paare') and m:
            v = [int(x) for x in re.findall(r'-?\d+', m.group(2))]
            soll['F'][(m.group(1),) + tuple(v[:3])] = dict(bahn=v[3], N=v[4], PAAR=v[5:9], PUNKT=v[9:13], FAHNE=v[13:17], BUE=v[17:27])
        elif teil.startswith('== Netze') and m:
            teile = m.group(2).split('|')
            v = [int(x) for x in teile[0].split()]
            soll['N'][(m.group(1),) + tuple(v[:3])] = dict(N=int(teile[1].split()[0]), genau=[int(x) for x in teile[3].split()],
                                                         netze=int(teile[4]), grade=teile[5].strip(), NF=int(teile[6]),
                                                         fpaare=int(teile[7]), lokal=int(teile[8]))
    return soll


# ------------------------------------------------------------------ Formeln, abgeschrieben aus dem Berichtstext (Lemma G)

def formeln(q):
    M1 = q * (q - 1)
    M2 = C(q - 1, 2) * q * q
    M3 = C(q - 1, 3) * (q ** 3 - q ** 2)
    M4, r4 = divmod(M3 * (q - 3) * (q - 4), 4)
    E4 = 2 * q * C(q, 2) * C(q - 1, 2) * C(q - 3, 2)
    M5, r5 = divmod(M4 * ((q - 5) * (q - 6) + 3) - E4, 5)
    assert r4 == 0 and r5 == 0
    return [1, M1, M2, M3, M4, M5], E4


def sechs_M6(q, F2, G):
    """Bericht, Lemma G (b), rechte Seite (= 6 M_6)."""
    (_, _, _, _, M4, M5), E4 = formeln(q)
    return (M5 * ((q - 6) * (q - 10) + 15) - ((q - 5) * (q - 6) + 2) * E4 - (q - 5) * (3 * M4 - E4) + 2 * F2 - 2 * G)


def klammer(q):
    """Bericht, Lemma G (c): eckige Klammer (universeller Teil fuer zwei Diagonalpunkte auf derselben Zusatzgeraden)."""
    return C(q, 2) ** 2 * C(q - 2, 2) - (q - 1) * C(q, 2) ** 2 + q * (q - 1) * C(q, 2)


def F2_formel(q, H, Psi, PhiA, PhiB):
    """Bericht, Lemma G (c), rechte Seite."""
    return (q * q * C(q - 1, 2) ** 2 - q * q * (q - 1) * C(q - 1, 2) + 2 * klammer(q) + H - 2 * Psi + PhiA + PhiB)


def lemma_g(name, q, r, soll=None, mmax=6):
    """Prueft Lemma G (a), (b), (c) an den direkt gezaehlten Zahlen einer Lage; vergleicht mit dem Soll aus output.txt."""
    uni, E4 = formeln(q)
    M = r['M']
    E4d, F2, G, Fab, Faa, Fbb, bad = r['QUAD']
    H, Psi, PhiA, PhiB, PsiAA, PsiBB = r['INV']
    pruefe('%s: M_0..M_5 direkt = universelle Werte (a)' % name, M[:6], uni[:len(M[:6])])
    pruefe('%s: E_4 direkt = Formel; Formvierecke mit unzulaessigem Diagonalpunkt' % name, (E4d, bad), (E4, 0))
    if len(M) > 6:
        pruefe('%s: 6 M_6 direkt = Formel (b) mit F_2, G direkt' % name, 6 * M[6], sechs_M6(q, F2, G))
    pruefe('%s: F_2 direkt = Formel (c) mit H, Psi, Phi_a, Phi_b direkt' % name, F2, F2_formel(q, H, Psi, PhiA, PhiB))
    pruefe('%s: Teile von (c): F_ab, F_aa, F_bb' % name, (Fab, Faa, Fbb),
           (q * q * C(q - 1, 2) ** 2 - q * q * (q - 1) * C(q - 1, 2) + H, klammer(q) - PsiAA + PhiA, klammer(q) - PsiBB + PhiB))
    pruefe('%s: Psi (Definition) = PsiAA = PsiBB (Groessen im Ein-/Ausschluss)' % name, (PsiAA, PsiBB), (Psi, Psi))
    if soll is not None:
        ist = dict(F2=F2, G=G, H=H, Psi=Psi, PhiA=PhiA, PhiB=PhiB)
        for i in range(4, min(len(M), mmax + 1)):
            ist['M%d' % i] = M[i]
        s = {k: v for k, v in soll.items() if k in ist}
        pruefe('%s: %s gegen output.txt' % (name, ' '.join(sorted(s))), [ist[k] for k in sorted(s)], [s[k] for k in sorted(s)])


# ------------------------------------------------------------------ Lemma P: Marken

def lemma_p_familien(q):
    """Die q+2 Funktionen g aus Lemma P (q gerade) als Wertetabellen auf x = 1..q-1, im eigenen Koerper."""
    F = feld(q)
    A, M = F.add, F.mul
    fam = [('x^2', [M[x][x] for x in range(1, q)]), ('x^(q/2)', [F.pot(x, q // 2) for x in range(1, q)])]
    for x0 in range(q):
        gx = [F.pot(A[x][x0], q - 2) for x in range(1, q)]          # (x+x0)^(q-2), wie im Bericht definiert
        assert all((gx[x - 1] == 0) if x == x0 else (M[gx[x - 1]][A[x][x0]] == 1) for x in range(1, q))
        fam.append(('1/(x+%d)' % x0, gx))
    return fam


def marken(q):
    """Wort -> (Familie, Schicht).  q gerade: Lemma P.  q ungerade: a+bx+cx^2 (0) und a+bx+c/x (1)."""
    F = feld(q)
    A, M = F.add, F.mul
    if q % 2 == 0:
        fam = [gx for _, gx in lemma_p_familien(q)]
    else:
        fam = [[M[x][x] for x in range(1, q)], [F.inv[x] for x in range(1, q)]]
    d, doppelt = {}, 0
    for f, gx in enumerate(fam):
        for c in range(1, q):
            for a in range(q):
                for b in range(q):
                    w = tuple(A[A[a][M[b][x]]][M[c][gx[x - 1]]] for x in range(1, q))
                    doppelt += w in d
                    d[w] = (f, c)
    return d, doppelt


def netze(name, q, wortdatei, mit_marken=True):
    woerter = [tuple(int(x) for x in z.split()) for z in open(wortdatei)]
    d, doppelt = marken(q) if mit_marken else ({}, 0)
    ein = '%d %d %d\n' % (len(woerter), q - 1, q)
    ohne = 0
    for w in woerter:
        f, c = d.get(w, (-1, -1))
        ohne += f < 0
        ein += ' '.join(map(str, w)) + ' %d %d\n' % (f, c)
    out = subprocess.run([GL_NETZE], input=ein, capture_output=True, text=True)
    if out.returncode:
        raise SystemExit('gl_netze: ' + out.stderr)
    for z in out.stdout.splitlines():
        print('    ' + z)

    def zahl(kennwort, muster=r'^%s (-?\d+)'):
        for z in out.stdout.splitlines():
            m = re.match(muster % kennwort, z)
            if m:
                return int(m.group(1))
        return None
    r = dict(netze=zahl('NETZE'), familien=zahl('FAMILIEN'), lokal=zahl('LOKALFORMEN'),
             paare=zahl('FAMILIENPAARE', r'^%s .*Anzahl (-?\d+)'), text=out.stdout,
             woerter=set(woerter), marken=d, doppelt=doppelt, ohne=ohne)
    return r


# ------------------------------------------------------------------ Hauptteil

def main():
    soll = lies_soll()
    print('Gegenlese STAERKE5-BZ: unabhaengige Rechnung.  Soll = Bericht bzw. ../output.txt, Ist = eigene Programme.')
    print('Eigenes PG(2,q); Lage V = Fernpunkt der Senkrechten, a: x = 0, b: Ferngerade (wie Lemma P).')
    print()

    # ---------------- Teil 1: PG(2,8)
    print('== B1. PG(2,8): Boegen der Form, Paare ==')
    g, (V, A, B) = pg(8)
    pf = schreibe(g, 8, 'pg8')
    wd = os.path.join(WORK, 'pg8.woerter')
    r8 = lage(pf, V, A, B, '-w', wd)
    pruefe('PG(2,8): N_Form (Teilbogenzaehlung M_7 und Bogenaufzaehlung)', (r8['M'][7], r8['ARCS'][0]), (4480, 4480))
    pruefe('PG(2,8): Boegen je Paar min, max; Zahl der Paare', r8['PAAR'][:2] + [r8['PAAR'][3]], [70, 70, 1344])
    pruefe('PG(2,8): Paare mit >= 21 Boegen', r8['PAAR'][2], 1344)
    pruefe('PG(2,8): Rang ueber GF(2), Z gegen Punkte != V (Bericht: 27)', r8['RANG'][0], 27)
    lemma_g('PG(2,8)', 8, r8, soll['G_pg'][8])
    zeit('PG(2,8) Lage')

    print()
    print('== B2. PG(2,8): Lemma P, Netze, Familien, Familienpaare ==')
    n8 = netze('pg8', 8, wd)
    pruefe('PG(2,8): Lemma-P-Woerter (10 Familien x 7 x 64) verschieden und alle Boegen der Form',
           (len(n8['marken']), n8['doppelt'], len(set(n8['marken']) - n8['woerter'])), (4480, 0, 0))
    pruefe('PG(2,8): Boegen der Form, die keine Lemma-P-Woerter sind', n8['ohne'], 0)
    pruefe('PG(2,8): Netze', n8['netze'], 5950)
    pruefe('PG(2,8): Familien', n8['familien'], 10)
    pruefe('PG(2,8): vertraegliche Familienpaare', n8['paare'], 1)
    pruefe('PG(2,8): Lokalformen', n8['lokal'], 0)
    s = soll['N'][('pg8', 0, 0, 1)]
    pruefe('PG(2,8): output.txt des Berichts nennt dieselben Zahlen (Netze, Familien, Paare, Lokalformen)',
           [s['netze'], s['NF'], s['fpaare'], s['lokal']], [5950, 10, 1, 0])
    zeit('PG(2,8) Netze')

    # ---------------- Teil 3: Lemma G
    print()
    print('== B3. Lemma G: M_m, F_2, G, H, Psi, Phi direkt; Formeln (a), (b), (c) ==')
    erg = {}
    for q in (5, 7, 9, 11, 13):
        g, (V, A, B) = pg(q)
        pf = schreibe(g, q, 'pg%d' % q)
        opts = ['-bue', '-trans', '2000', '-w', os.path.join(WORK, 'pg%d.woerter' % q)]
        if q == 11:
            opts += ['-m', '8']
        if q == 13:
            opts += ['-m', '6']
        r = lage(pf, V, A, B, *opts)
        erg[q] = r
        lemma_g('PG(2,%d)' % q, q, r, soll['G_pg'][q])
        if q == 9:
            pruefe('PG(2,9): M_6, M_7, M_8 gegen output.txt (Zeile pg9)', r['M'][6:9],
                   [soll['G_9'][('pg9', 0, 0, 1)][k] for k in ('M6', 'M7', 'M8')])
        if q == 11:
            print('  PG(2,11): M_7 = %d, M_8 = %d (im Bericht nicht angegeben, kein Soll)' % (r['M'][7], r['M'][8]))
        zeit('PG(2,%d) Lage' % q)
    plaene = {}
    erg9 = {}
    for key in sorted(soll['G_9']):
        name, V, A, B = key
        if name == 'pg9':
            continue
        if name not in plaene:
            g, q = ebenen.ebene(name)
            assert q == 9
            plaene[name] = schreibe(g, 9, name)
        r = lage(plaene[name], V, A, B, '-bue', '-trans', '2000')
        erg9[key] = r
        tag = '%s (%d,%d,%d)' % key
        lemma_g(tag, 9, r, None)
        s = soll['G_9'][key]
        H, Psi, PhiA, PhiB = r['INV'][:4]
        pruefe('%s: M_5..M_8, F_2, G, H, Psi, Phi_a, Phi_b gegen output.txt' % tag,
               r['M'][5:9] + [r['QUAD'][1], r['QUAD'][2], H, Psi, PhiA, PhiB],
               [formeln(9)[0][5], s['M6'], s['M7'], s['M8'], s['F2'], s['G'], s['H'], s['Psi'], s['PhiA'], s['PhiB']])
    zeit('Ordnung 9, 25 Lagen')
    lagen9 = {}
    mehr6 = mehr7 = 0
    for key, r in erg9.items():
        b = soll['G_9'][key]['bahn']
        lagen9[key[0]] = lagen9.get(key[0], 0) + b
        mehr6 += b * (r['M'][6] > erg[9]['M'][6])
        mehr7 += b * (r['M'][7] > erg[9]['M'][7])
    pruefe('Ordnung 9: Bahnlaengen je Ebene (aus output.txt, nicht nachgerechnet) summieren zu 4095', sorted(lagen9.values()), [4095] * 3)
    pruefe('Ordnung 9: Lagen mit M_6 > M_6(PG), M_7 > M_7(PG) (gewichtet mit den Bahnlaengen)', (mehr6, mehr7), (78, 12190))
    pruefe('Ordnung 9: groesstes M_8 nicht desarguessch; groesstes M_7 / M_7(PG) in Prozent',
           (max(r['M'][8] for r in erg9.values()), max(r['M'][7] for r in erg9.values()) * 100 // erg[9]['M'][7]), (1080, 144))

    # ---------------- Teil 4: Ordnung 9, Paare, Punkte, Fahnen
    print()
    print('== B4. Ordnung 9: Paare, Punkte, Fahnen, Beruehrbueschel je Lage ==')
    r = erg9[('hall9', 81, 0, 82)]
    pruefe('hall9 (81,0,82): Boegen; sichtbare Punkte, durch die alle Boegen gehen', (r['ARCS'][0], r['PUNKT'][4]), (432, 1))
    pruefe('hall9 (81,0,82): groesste Bogenzahl je Paar, je Fahne, je Punkt', (r['PAAR'][1], r['FAHNE'][1], r['PUNKT'][1]), (48, 96, 432))
    pruefe('hall9 (81,0,82): kleinste Bogenzahl je Paar (Paare ohne Bogen)', r['PAAR'][0], 0)
    paar_gross = fahne_gross = punkt_gross = 0
    for key in sorted(erg9):
        r = erg9[key]
        s = soll['F'][key]
        tag = '%s (%d,%d,%d)' % key
        pruefe('%s: Boegen (zwei Wege), Paar, Punkt, Fahne, Bueschel-Histogramm gegen output.txt' % tag,
               [r['M'][8], r['ARCS'][0]] + r['PAAR'] + r['PUNKT'][:4] + r['FAHNE'][:4] + r['BUE'],
               [s['N'], s['N']] + s['PAAR'] + s['PUNKT'] + s['FAHNE'] + s['BUE'])
        pruefe('%s: Summe T(u,t) = 2(q-1) N; Lemma T (a),(b) an 2000 Transversalen: Verstoesse; Rang' % tag,
               (r['FAHNE'][4], r['TRANS'][1], r['RANG'][0]), (16 * r['ARCS'][0], 0, 81))
        pruefe('%s: Lemma D (b): (q-2)-Teilboegen mit mehr als zwei Fortsetzungen' % tag, sum(r['CONT'][3:]), 0)
        b = s['bahn']
        paar_gross += b * (r['PAAR'][2] > 0)
        fahne_gross += b * (r['FAHNE'][2] > 0)
        punkt_gross += b * (r['PUNKT'][2] > 0)
    pruefe('Ordnung 9: Lagen mit Paar >= 24, Fahne >= 48, Punkt >= 216 (gewichtet)', (paar_gross, fahne_gross, punkt_gross), (8055, 3600, 360))
    pruefe('Ordnung 9: Lagen, in denen alle Boegen durch einen Punkt gehen (N > 0, gewichtet)',
           sum(soll['F'][k]['bahn'] for k, r in erg9.items() if r['PUNKT'][4] > 0), 360)
    for nm, sollmax in (('hall9', (48, 96, 432)), ('hall9d', (24, 48, 48)), ('hughes9', (15, 24, 42))):
        pruefe('%s: groesster Wert je Paar, Fahne, Punkt ueber alle Lagenbahnen (Tabelle §5)' % nm,
               tuple(max(r[k][1] for key, r in erg9.items() if key[0] == nm) for k in ('PAAR', 'FAHNE', 'PUNKT')), sollmax)
    pruefe('Ordnung 9: Fahnen ohne Beruehrbueschel, Minimum ueber die 25 Lagen', min(r['BUE'][0] for r in erg9.values()), 576)
    print('  Folgerung ohne eigene Netzsuche: in jeder der 25 Lagen ist die kleinste Bogenzahl je Paar 0, also gibt es kein Netz.')
    pruefe('Ordnung 9: groesste kleinste Bogenzahl je Paar ueber die 25 Lagen', max(r['PAAR'][0] for r in erg9.values()), 0)

    # ---------------- Zusatz zu (U1): Ueberdeckungsradius in Lagen ohne Bogen
    print()
    print('== B4a. Zusatz zu (U1): Lagen ohne Bogen der Form, groesste Uebereinstimmung einer Transversale mit Z ==')
    print('  (U1) behauptet Ueberdeckungsradius q-3 und "tiefe Loecher = Boegen der Form".  In einer Lage ohne Bogen ist der')
    print('  Radius kleiner; tiefe Loecher sind dann die Woerter mit groesster Uebereinstimmung 3 (Stichprobe, 2000 Transversalen):')
    ohne = 0
    for key in sorted(erg9):
        r = erg9[key]
        if r['ARCS'][0] == 0:
            ohne += soll['G_9'][key]['bahn']
            if key in (('hall9d', 90, 81, 82), ('hughes9', 0, 4, 5)):
                h = r['TRANSMAX']
                print('  %s (%d,%d,%d): Boegen 0; Stichprobe nach groesster Uebereinstimmung 2,3,4,5,6+: %d %d %d %d %d; '
                      'Anteil mit 3: %.2f, hochgerechnet auf 9^8 Woerter etwa %.1e (RS-Code: 1296 tiefe Loecher)'
                      % (key + (h[2], h[3], h[4], h[5], sum(h[6:]), h[3] / 2000.0, 9 ** 8 * h[3] / 2000.0)))
                pruefe('%s (%d,%d,%d): Stichprobe enthaelt Woerter mit groesster Uebereinstimmung 3, keines mit 2' % key,
                       (h[3] > 0, h[2]), (True, 0))
    pruefe('Ordnung 9: Lagen ohne Bogen der Form (gewichtet; Ueberdeckungsradius dort < q-3)', ohne, 240)

    # ---------------- Teil 5: PG(2,q) ungerade
    print()
    print('== B5. PG(2,q), q ungerade: Boegen, Paare, Punkte, Fahnen, Beruehrbueschel; Lemma T, D ==')
    for q in (7, 9, 11, 13):
        r = erg[q]
        nfl = q * q * (q - 1)
        s = soll['F'][('pg%d' % q, 0, 0, 1)]
        pruefe('PG(2,%d): N_Form = 2q^2(q-1); je Paar, je Punkt, je Fahne (min, max)' % q,
               [r['ARCS'][0]] + r['PAAR'][:2] + r['PUNKT'][:2] + r['FAHNE'][:2],
               [2 * nfl, 2 * (q - 1), 2 * (q - 1), 2 * q * (q - 1), 2 * q * (q - 1), 4 * (q - 1), 4 * (q - 1)])
        pruefe('PG(2,%d): Fahnen nach Zahl der Beruehrbueschel 0..9+ (Soll: alle %d Fahnen genau 6)' % (q, nfl),
               r['BUE'], [0] * 6 + [nfl] + [0] * 3)
        pruefe('PG(2,%d): dieselben Zeilen in output.txt' % q, [s['N']] + s['PAAR'] + s['PUNKT'] + s['FAHNE'] + s['BUE'],
               [r['ARCS'][0]] + r['PAAR'] + r['PUNKT'][:4] + r['FAHNE'][:4] + r['BUE'])
        pruefe('PG(2,%d): Lemma T an 2000 Transversalen: Verstoesse; Rang (q^2)' % q, (r['TRANS'][1], r['RANG'][0]), (0, q * q))
        pruefe('PG(2,%d): zwei Boegen teilen hoechstens 3 Punkte (Paare mit >= 4 gemeinsamen)' % q, sum(r['AGR'][4:]), 0)
        if 'CONT' in r:
            pruefe('PG(2,%d): Lemma D (b): (q-2)-Teilboegen mit mehr als zwei Fortsetzungen' % q, sum(r['CONT'][3:]), 0)
    zeit('Auswertung')

    print()
    print('== B6. PG(2,7), PG(2,9): Netze und Familien (eigene Cliquensuche) ==')
    for q in (7, 9):
        n = netze('pg%d' % q, q, os.path.join(WORK, 'pg%d.woerter' % q))
        s = soll['N'][('pg%d' % q, 0, 0, 1)]
        pruefe('PG(2,%d): Boegen = Woerter a+bx+cx^2 und a+bx+c/x (ohne Marke, doppelt)' % q, (n['ohne'], n['doppelt']), (0, 0))
        pruefe('PG(2,%d): Netze, Familien, vertraegliche Paare, Lokalformen' % q,
               [n['netze'], n['familien'], n['paare'], n['lokal']], [s['netze'], s['NF'], s['fpaare'], s['lokal']])
        zeit('PG(2,%d) Netze' % q)

    print()
    print('== B7. Lemma P, q = 16: 18 Familien einzeln ==')
    q = 16
    F = feld(q)
    A, M = F.add, F.mul
    alle = set()
    kein_bogen = 0
    for nm, gx in lemma_p_familien(q):
        for c in range(1, q):
            cg = [M[c][v] for v in gx]
            for b in range(q):
                bx = [A[M[b][x]][cg[x - 1]] for x in range(1, q)]
                # Bogen: fuer jede Steigung m nimmt y + m x keinen Wert dreimal an; haengt nicht von a ab
                ok = True
                for m in range(q):
                    z = [0] * q
                    for x in range(1, q):
                        t = A[bx[x - 1]][M[m][x]]
                        z[t] += 1
                    if max(z) > 2:
                        ok = False
                        break
                for a in range(q):
                    kein_bogen += not ok
                    alle.add(tuple(A[a][v] for v in bx))
    pruefe('PG(2,16): verschiedene Woerter aus 18 Familien; davon kein Bogen der Form', (len(alle), kein_bogen), (69120, 0))
    zeit('q = 16')

    print()
    print('Abweichungen insgesamt: %d' % abweichungen)
    return abweichungen


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
