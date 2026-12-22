"""Unabhaengige Pruefung eines Zeugen (ohne die CNF-Kodierung). Unveraendert uebernommen aus
scripts/fernziel/lemma_z_stapelhoehe/pruefe_zeuge.py (Opus, PR #659); prueft dieselbe Semantik
wie r4_cnf.py, ist aber von dessen Geradenkodierung unabhaengig. Einzige Ergaenzung: --cubes
(explizite Liste der Wuerfel durch s, wie bei r4_cnf.py).

Eingabe: Zeugendatei, eine Zeile je Wort (Ziffern ohne Trenner), alle Zeilen
der Kugel vom Radius 3 um s = 0. Prueft direkt aus den Definitionen:
  Abstand <= R (Standard 3), s enthalten, (E) keine Gerade mit zwei Zeilen,
  (D) jede Flaeche mit Restwort-Abstand <= 1 traegt eine Zeile,
  (T) t_w <= T (Kugelachsen), (M) m_F <= (q+1)/2 fuer diese Flaechen,
  (W) Grenzprofil mit s als Streuner fuer die angegebenen Wuerfel,
  (N) Nabe: keine weitere Zeile im Abstand <= 2,
  (A) Abschluss: jeder weitere Wuerfel der Kugel lateinisch oder Grenzprofil.
Gibt ausserdem die tatsaechlichen Kennzahlen aus (max t_w, max m_F, Profil).
Aufruf: python3 pruefe_zeuge.py q zeuge.txt (--stack k | --ball) [--T t] [--mbound] [--heavy g,..] [--nabe] [--radius R] [--closure]
Exit 0 bei Erfolg.
"""
import argparse
import sys
from itertools import combinations, product


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("zeuge")
    ap.add_argument("--stack", type=int)
    ap.add_argument("--ball", action="store_true")
    ap.add_argument("--cubes", default=None)
    ap.add_argument("--T", type=int)
    ap.add_argument("--mbound", action="store_true")
    ap.add_argument("--heavy", default=None)
    ap.add_argument("--nabe", action="store_true")
    ap.add_argument("--radius", type=int, default=3)
    ap.add_argument("--closure", action="store_true")
    a = ap.parse_args()
    q, n = a.q, a.q + 2
    h = (q + 1) // 2
    S = set()
    for line in open(a.zeuge):
        line = line.strip()
        if line:
            w = tuple(int(ch) for ch in line)
            assert len(w) == n and all(0 <= v < q for v in w), line
            S.add(w)
    wt = lambda p: n - p.count(0)
    s = (0,) * n
    fehler = []
    if s not in S:
        fehler.append("s fehlt")
    Rr = a.radius
    if any(wt(p) > Rr for p in S):
        fehler.append("Zeile ausserhalb der Kugel")
    # (E): zwei Zeilen im Abstand 1?
    Sl = sorted(S)
    for u, v in combinations(Sl, 2):
        if sum(x != y for x, y in zip(u, v)) == 1:
            fehler.append(f"Gerade doppelt: {u} {v}")
            break
    # Flaechen: Schluessel (i, j, Restwort)
    face = {}
    for p in S:
        for i, j in combinations(range(n), 2):
            key = (i, j, tuple(p[c] for c in range(n) if c not in (i, j)))
            face[key] = face.get(key, 0) + 1
    maxm = 0
    for i, j in combinations(range(n), 2):
        rests = [r for r in product(range(q), repeat=n - 2) if n - 2 - r.count(0) <= Rr - 2]
        for r in rests:
            m = face.get((i, j, r), 0)
            maxm = max(maxm, m)
            if m == 0:
                fehler.append(f"Flaeche leer {(i, j, r)}")
            if a.mbound and m > h:
                fehler.append(f"m_F > h {(i, j, r)}")
    # (T): alle Aussenpunkte mit Abstand <= 3
    maxt = 0
    # Kandidaten: Nachbarn von Zeilen
    cand = set()
    for p in S:
        for i in range(n):
            for v in range(q):
                w = p[:i] + (v,) + p[i + 1:]
                if w not in S and wt(w) <= Rr:
                    cand.add(w)
    for w in cand:
        t = 0
        for i in range(n):
            if wt(w) == Rr and w[i] == 0:
                continue  # Achse verlaesst die Kugel
            if any((w[:i] + (v,) + w[i + 1:]) in S for v in range(q) if v != w[i]):
                t += 1
        maxt = max(maxt, t)
        if a.T is not None and t > a.T:
            fehler.append(f"t_w = {t} > T bei {w}")
    cubes = list(combinations(range(n), 3)) if a.ball else [(0, 1, l) for l in range(2, 2 + (a.stack or 0))]
    if a.cubes:
        cubes = [tuple(sorted(int(ch) for ch in t)) for t in a.cubes.split(",")]
    for D in cubes:
        R = [p for p in S if all(p[c] == 0 for c in range(n) if c not in D)]
        groessen = set()
        for c in D:
            cnt = [0] * q
            for p in R:
                cnt[p[c]] += 1
            if cnt[0] != 1:
                fehler.append(f"Wuerfel {D}: s-Ebene in Spalte {c} hat {cnt[0]} Zeilen")
            rest = sorted(cnt[1:])
            if rest[:-1] != [1] * (q - 2):
                fehler.append(f"Wuerfel {D}: Klasse {c} Profil {cnt}")
            groessen.add(rest[-1])
        ok = set(int(x) for x in a.heavy.split(",")) if a.heavy else {h}
        if len(groessen) != 1 or not (groessen <= ok) or min(groessen) < 2:
            fehler.append(f"Wuerfel {D}: schwere Ebenen {groessen}")
    if a.closure:
        Hs = set(int(x) for x in a.heavy.split(",")) if a.heavy else {h}
        nlat = nlp = 0
        for D in combinations(range(n), 3):
            oth = [c for c in range(n) if c not in D]
            for r in product(range(q), repeat=n - 3):
                if n - 3 - r.count(0) > Rr - 3 or (D in cubes and not any(r)):
                    continue
                R = [p for p in S if all(p[c] == v for c, v in zip(oth, r))]
                profile = []
                for c in D:
                    cnt = [0] * q
                    for p in R:
                        cnt[p[c]] += 1
                    profile.append(sorted(cnt))
                if all(pr == [1] * q for pr in profile):
                    nlat += 1
                elif len({pr[-1] for pr in profile}) == 1 and profile[0][-1] in Hs and \
                        all(pr[:-1] == [1] * (q - 1) for pr in profile):
                    nlp += 1
                else:
                    fehler.append(f"Abschluss verletzt: Wuerfel {D} Restwort {r} Profil {profile}")
        print(f"Abschluss: lateinisch {nlat}, Grenzprofil {nlp}")
    if a.nabe:
        for p in S:
            if p != s and wt(p) <= 2:
                fehler.append(f"Nabe verletzt: {p}")
    print(f"q={q} Zeilen={len(S)} max_t_w(Kugelachsen)={maxt} max_m_F={maxm} Wuerfel={len(cubes)}")
    if fehler:
        print("FEHLER", len(fehler), fehler[:5])
        sys.exit(1)
    print("ZEUGE OK")


if __name__ == "__main__":
    main()
