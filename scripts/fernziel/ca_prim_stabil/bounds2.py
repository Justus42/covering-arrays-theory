#!/usr/bin/env python3
"""bounds2.py -- Zweitrechnung der Tabelle aus bounds.py, getrennt geschrieben.

Prueft fuer jeden Eintrag D (kleinstes zulaessiges d) direkt: bei D zulaessig, bei D-1 unzulaessig
(Monotonie in d ist im Text begruendet), mit anderen Mitteln:
- Fall E, Lemma A: direkte Auswertung der Ungleichung d >= G - B floor(d/p^{j-1}) bei D und D-1.
- Fall O, j = 2: bei D wird ein Zeugenpaar (e, f) gebaut und die UNREDUZIERTEN Bedingungen gezaehlt
  (jede Zeile a hat hoechstens e_a billige Zellen, jede Spalte b hoechstens f_b); bei D-1 werden alle
  zweistufigen Vektoren (Minimum x auf u Plaetzen, sonst Wert h) durchsucht.  Zweistufig genuegt: Wer
  eine Loesung hat, hat eine mit e_a in {x, max(x, s-y)} und Rest auf einem Platz (Text, Lemma G).
- Fall O, j >= 3: volle Schleife ueber m = 0..min(d, p^j), ohne Konvexitaetsabkuerzung.
Aufruf: python3 bounds2.py  (liest die Tabelle aus bounds.py nicht, rechnet die Eintraege neu und vergleicht
mit den unten fest eingetragenen Werten aus output.txt)
"""
from math import comb

def G(p, t, j): return (p - 1) * p**(t - j)
def B(p, t, j): return comb(p + 2 - j, t - j + 1) - 1
def s_of(p, t, j, d): return -(-(G(p, t, j) - d) // B(p, t, j))

def lemmaA_ok(p, t, j, d): return d >= G(p, t, j) - B(p, t, j) * (d // p**(j - 1))

def check_vectors(p, s, e, f):
    if min(e) < 1 or min(f) < 1 or sum(e) != sum(f): return False
    for ea in e:
        if sum(1 for fb in f if ea + fb < s) > ea: return False
    for fb in f:
        if sum(1 for ea in e if ea + fb < s) > fb: return False
    return True

def two_level(p, x, u, h, d):
    """Vektor: u Eintraege x, p-u Eintraege h, Rest von d auf den letzten Eintrag."""
    v = [x] * u + [h] * (p - u)
    r = d - sum(v)
    if r < 0: return None
    v[-1] += r
    if u == p: v = [x] * (p - 1) + [x + r]
    return v

def adv2_direct(p, t, d):
    s = s_of(p, t, 2, d)
    if s <= 0: return True
    for x in range(1, d // p + 1):
        for y in range(1, d // p + 1):
            u = p if x >= s - y else min(y, p)    # so viele Minima wie erlaubt (Lemma G)
            w = p if y >= s - x else min(x, p)
            e, f = two_level(p, x, u, max(x, s - y), d), two_level(p, y, w, max(y, s - x), d)
            if e is not None and f is not None and check_vectors(p, s, e, f): return True
    return False

def emin(m, p, j):
    L = p**(j - 1); q0, r = divmod(m, L)
    return j * ((L - r) * comb(q0, 2) + r * comb(q0 + 1, 2))

def avg_ok(p, t, j, d):
    s = s_of(p, t, j, d)
    if s <= 0: return True
    best = min((p**j - m) * s + 2 * emin(m, p, j) for m in range(0, min(d, p**j) + 1))
    return best <= j * (p - 1) * d

# Werte aus bounds.py (output.txt): (p, t): ({j: D_ex}, {j: D_no})
TAB = {
 (5, 4): ({2: 37}, {2: 21}), (7, 4): ({2: 56}, {2: 28}), (7, 5): ({2: 357, 3: 218}, {2: 49, 3: 139}),
 (11, 4): ({2: 77}, {2: 44}), (11, 5): ({2: 440, 3: 615}, {2: 121, 3: 315}),
 (13, 4): ({2: 91}, {2: 49}), (13, 5): ({2: 481, 3: 933}, {2: 169, 3: 442}),
 (17, 4): ({2: 119}, {2: 65}), (17, 5): ({2: 561, 3: 1734}, {2: 249, 3: 711}),
 (19, 4): ({2: 133}, {2: 73}), (19, 5): ({2: 608, 3: 2166}, {2: 283, 3: 836}),
 (23, 4): ({2: 161}, {2: 89}), (23, 5): ({2: 713, 3: 3174}, {2: 349, 3: 1227}),
 (101, 4): ({2: 707}, {2: 401}), (101, 5): ({2: 2626, 3: 61206}, {2: 1313, 3: 23769}),
 (101, 6): ({2: 13332, 3: 275427, 4: 1020100}, {2: 6546, 3: 90177, 4: 706404}),
 (101, 7): ({2: 83830, 3: 1417939, 4: 22666622, 5: 1020100}, {2: 10201, 3: 420248, 4: 6619684, 5: 1020100}),
}

def main():
    bad = 0
    for (p, t), (ex, no) in TAB.items():
        res = []
        for j, D in ex.items():
            ok = lemmaA_ok(p, t, j, D) and (D == 0 or not lemmaA_ok(p, t, j, D - 1))
            res.append(f"E{j}:{'ok' if ok else 'FEHLER'}"); bad += not ok
        for j, D in no.items():
            if j == 2: ok = adv2_direct(p, t, D) and not adv2_direct(p, t, D - 1)
            else: ok = avg_ok(p, t, j, D) and not avg_ok(p, t, j, D - 1)
            res.append(f"O{j}:{'ok' if ok else 'FEHLER'}"); bad += not ok
        print(f"p={p} t={t}: " + " ".join(res), flush=True)
    print("bounds2.py:", "alle Eintraege bestaetigt" if bad == 0 else f"{bad} ABWEICHUNGEN")

main()
