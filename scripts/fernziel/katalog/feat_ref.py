#!/usr/bin/env python3
"""KATALOG-BILLIG: unabhaengige Nachrechnung der Merkmale (Python, ohne den C-Code).

Liest Klassenzeilen "K ..." von kanon_kat (classify) und rechnet fuer den Vertreter neu:
k, rho (ueber count_ref.counts aus A3: Z, T), Flaechentypen, Ueberschussanteile, Geradenlaengen,
Profil, Pins mit Wand, Muster, Bahnlaenge (fuer q <= 4 per Bahnaufzaehlung, optional).
Vergleicht Feld fuer Feld mit der C-Ausgabe. Aufruf: feat_ref.py q datei [bahn]
"""
import sys
from fractions import Fraction as Fr
from itertools import permutations
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/rho_exakt')
from count_ref import counts  # noqa: E402  (A3, unabhaengig vom Katalog-Code)


def planes(q, S):
    """Ebene (Klasse c, Wert g) -> Liste der Punkte."""
    P = {}
    for c in range(3):
        for g in range(q):
            P[c, g] = [p for p in S if p[c] == g]
    return P


def feats(q, S):
    S = set(S)
    k = len(S) - q
    cr = counts(q, S)
    n = q + 2
    rho = (cr['Z'] + Fr(3 * q, n) * cr['T']) / (q * k)
    P = planes(q, S)
    typ = {}
    info = {}
    for (c, g), pts in P.items():
        free = [d for d in range(3) if d != c]
        m = len(pts)
        pr = {d: {p[d] for p in pts} for d in free}
        a, b = len(pr[free[0]]), len(pr[free[1]])
        info[c, g] = (m, a, b, pr)
        if m == 1:
            t = 'sing'
        elif m == 2 and a == 2 and b == 2:
            t = 'zw'
        elif m == 2:
            t = 'pin'
        else:
            t = 'heavy'
        typ.setdefault(t, []).append(m - 1)
    out = dict(k=k, rho=f"{rho.numerator}/{rho.denominator}", Z=cr['Z'], T=cr['T'],
               sing=len(typ.get('sing', [])), zw=len(typ.get('zw', [])), pin=len(typ.get('pin', [])),
               heavy=len(typ.get('heavy', [])),
               exs=f"{sum(typ.get('zw', []))}/{sum(typ.get('pin', []))}/{sum(typ.get('heavy', []))}")
    assert sum(sum(v) for v in typ.values()) == 3 * k
    # Geraden
    hist = {}
    for d in range(3):
        o = [e for e in range(3) if e != d]
        for s in range(q):
            for r in range(q):
                ln = sum(1 for p in S if p[o[0]] == s and p[o[1]] == r)
                if ln:
                    hist[ln] = hist.get(ln, 0) + 1
    out['lines'] = ';'.join(f"{l}:{hist[l]}" for l in sorted(hist))
    # Pins mit Wand, Muster
    pinwand = 0
    muster = muster_reg = 0
    for c in range(3):
        free = [d for d in range(3) if d != c]
        zw = [g for g in range(q) if info[c, g][0] == 2 and info[c, g][1] == 2 and info[c, g][2] == 2]
        has_pw = False
        for g in range(q):
            m, a, b, pr = info[c, g]
            if m != 2 or (a == 2 and b == 2):
                continue
            ax = free[0] if a == 1 else free[1]
            val = next(iter(pr[ax]))
            if all(info[ax, bb][0] == 1 for bb in range(q) if bb != val):
                pinwand += 1
                has_pw = True
                other = free[1] if ax == free[0] else free[0]
                for h in zw:
                    for p in P[c, h]:
                        if info[other, p[other]][0] == 1:
                            muster_reg = 1
        if zw and has_pw:
            muster = 1
    out['pinwand'] = pinwand
    out['muster'] = muster
    out['muster_reg'] = muster_reg
    # Profil: je Klasse Nicht-Singletons (m, max(a,b), min(a,b)), absteigend; Klassen sortiert
    cls = []
    for c in range(3):
        tr = sorted(((m, max(a, b), min(a, b)) for (cc, g), (m, a, b, _) in info.items() if cc == c and m >= 2), reverse=True)
        cls.append('[' + ','.join(f"{m}/{a}/{b}" for m, a, b in tr) + ']')
    out['profil'] = ''.join(sorted(cls))
    return out


def orbit_size(q, S):
    P = list(permutations(range(q)))
    seen = set()
    for ax in permutations(range(3)):
        T0 = [tuple(p[ax[i]] for i in range(3)) for p in S]
        for p0 in P:
            for p1 in P:
                for p2 in P:
                    seen.add(frozenset((p0[a], p1[b], p2[c]) for a, b, c in T0))
    return len(seen), seen


def parse(line):
    d = {}
    for tok in line.split()[1:]:
        if '=' in tok:
            key, v = tok.split('=', 1)
            d[key] = v
    return d


def main():
    q = int(sys.argv[1])
    do_orbit = len(sys.argv) > 3
    rows = [parse(l) for l in open(sys.argv[2]) if l.startswith('K ')]
    bad = 0
    reps = []
    for r in rows:
        S = [tuple(int(ch) for ch in t) for t in r['vertreter'].split('.')]
        reps.append(frozenset(S))
        f = feats(q, S)
        for key, v in f.items():
            if str(v) != r[key]:
                bad += 1
                print('ABWEICHUNG', key, v, r[key], r['vertreter'])
    msg = f"feat_ref q={q}: {len(rows)} Klassen, {bad} Abweichungen"
    if do_orbit:
        allseen = {}
        obad = 0
        for i, (r, S) in enumerate(zip(rows, reps)):
            size, seen = orbit_size(q, S)
            if size != int(r['bahn']):
                obad += 1
            for T in seen:
                if T in allseen:
                    obad += 1
                    print('ZWEI VERTRETER IN EINER BAHN', i, allseen[T])
                allseen[T] = i
        msg += f"; Bahnen per Aufzaehlung: {obad} Abweichungen (Bahnlaenge oder Ueberschneidung), Summe {len(allseen)}"
    print(msg)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
