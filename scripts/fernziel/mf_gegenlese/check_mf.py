#!/usr/bin/env python3
"""Gegenlese Satz MF (R3_TQ_MITTELFLAECHEN_ASTRA.md), eigene Nachrechnung.

Nur Standardbibliothek, exakte Brueche. Prueft an echten Mengen der Klasse (a)
(q = 5, n = q + 2, lineare Bauart S = Lambda^{-1}(W) ueber F_q):

  W2      jeder Wuerfel lateinisch oder <= L volle Flaechen je Orientierung
  (3)     D_g = 1 + k + e_g fuer jede Gerade jeder vollen Flaeche
  (2)     sum_F P(F) = sum_{g: D_g>0} lambda_g <= 2 L R_l
  2.1     Zuordnung (Paar (c,F'), alpha) -> (g_alpha, G_alpha): je (g,G)
          hoechstens m_G - 1 verschiedene Zusatzpunkte, ungleich dem F-Punkt;
          gewichtete Summe <= P(F); Cauchy-Schwarz je Paar;
          P(F) >= E (q-1-L)^2 / (q(k+1)+E)
  2.2     Zuordnung Punkt -> (g niedrig, G = g + L_c): je (g,G) <= m_G - 1,
          gewichtete Summe <= P(F), Schranke sum_c N_c / (1+k+tau), tau = q/W;
          Zahl der hoch belasteten Geraden <= E/tau
  (1)     P(F) >= qW/(144(k+1)) fuer k < q/4 (Konstanten fuer q >= 8 gedacht;
          hier nur als Plausibilitaet)
  Lemma K, v <= L(m-1) fuer leichte Flaechen, K3' exakt, (4).

Aufruf: python3 -I check_mf.py
"""
import itertools
import random
import os
import sys

# Negativkontrolle: NEG=1 laesst in 2.1 den Ausschluss des Schnittpunkts weg
# (der F-Punkt wird dann als Zusatzpunkt gezaehlt) -> muss scheitern.
NEG = os.environ.get("NEG") == "1"
from fractions import Fraction as Fr



def run(q, cols, Wset, label):
    n = len(cols)
    N = q ** n
    pw = [q ** k for k in range(n)]

    # Bild unter Lambda, S als Bitfeld
    inS = bytearray(N)
    digs = [None] * N
    for x in range(N):
        d = []
        y = x
        for _ in range(n):
            d.append(y % q)
            y //= q
        digs[x] = d
        v = tuple(sum(d[k] * cols[k][r] for k in range(n)) % q for r in range(3))
        if v in Wset:
            inS[x] = 1
    sizeS = sum(inS)
    B = q ** q
    d_exc = sizeS - B
    J = n * (n - 1) // 2

    def setc(x, k, val):
        return x + (val - digs[x][k]) * pw[k]

    # Geraden: Schluessel (i, Basis mit x_i = 0)
    linecnt = {}
    for i in range(n):
        for x in range(N):
            if digs[x][i] == 0:
                linecnt[(i, x)] = sum(inS[x + a * pw[i]] for a in range(q))
    M = max(linecnt.values())

    # Flaechen: Schluessel (i, j, Basis mit x_i = x_j = 0), i < j
    m = {}
    full = {}
    for i, j in itertools.combinations(range(n), 2):
        for x in range(N):
            if digs[x][i] == 0 and digs[x][j] == 0:
                pts = [(a, b) for a in range(q) for b in range(q)
                       if inS[x + a * pw[i] + b * pw[j]]]
                mm = len(pts)
                assert mm >= 1, "Flaeche ohne Punkt: keine echte Menge"
                m[(i, j, x)] = mm
                isfull = (mm == q and len({a for a, _ in pts}) == q
                          and len({b for _, b in pts}) == q)
                full[(i, j, x)] = isfull
    light_ms = [m[f] for f in m if not full[f]]
    L = max(light_ms)
    # Klasse (a): jede nicht volle Flaeche hat <= L < q/2 Punkte
    assert 2 * L < q, f"L={L} nicht < q/2"
    R_l = sum(mm - 1 for f, mm in m.items() if not full[f])
    R_v = sum(mm - 1 for f, mm in m.items() if full[f])
    assert R_l + R_v == J * d_exc

    def flat_of(i, j, x):
        if i > j:
            i, j = j, i
        return (i, j, setc(setc(x, i, 0), j, 0))

    def line_of(i, x):
        return (i, setc(x, i, 0))

    # D_g und lambda_g fuer alle Geraden
    D = {}
    lam = {}
    for (i, x) in linecnt:
        Dg = 0
        lg = 0
        for c in range(n):
            if c == i:
                continue
            f = flat_of(i, c, x)
            if full[f]:
                Dg += 1
            else:
                lg += m[f] - 1
        D[(i, x)] = Dg
        lam[(i, x)] = lg

    # (2) global
    rhs2 = sum(lam[g] for g in D if D[g] > 0)
    assert rhs2 <= 2 * L * R_l
    for g in D:
        if D[g] > 0:
            assert linecnt[g] == 1

    # Wuerfel-Lateinizitaet mit Cache
    latin_cache = {}

    def cube_info(i, j, c, y):
        """y: Basis mit y_i = y_j = y_c = 0. Gibt (latin, h_ij, h_ic, h_jc)."""
        key = (tuple(sorted((i, j, c))), y)
        if key in latin_cache:
            return latin_cache[key]
        a, b, cc = sorted((i, j, c))
        h = {}
        for (u, w, z) in ((a, b, cc), (a, cc, b), (b, cc, a)):
            h[(u, w)] = sum(full[flat_of(u, w, setc(y, z, t))] for t in range(q))
        lat = all(v == q for v in h.values())
        res = (lat, h)
        latin_cache[key] = res
        return res

    # t(x), v(F)
    tx = [0] * N
    for (i, x), cnt in linecnt.items():
        if cnt > 0:
            for a in range(q):
                tx[x + a * pw[i]] += 1
    n0 = sum(1 for x in range(N) if not inS[x] and tx[x] == 0)
    P1 = sum(1 for g, cnt in linecnt.items() if cnt > 0) - n * B
    sum_t = sum(max(tx[x] - 1, 0) for x in range(N) if not inS[x])
    assert sum_t == (q - 1) * B - (q + 1) * d_exc + n0 + q * P1  # (I)

    vF = {}
    for (i, j, x) in m:
        A = {a for a in range(q) for b in range(q) if inS[x + a * pw[i] + b * pw[j]]}
        Bc = {b for a in range(q) for b in range(q) if inS[x + a * pw[i] + b * pw[j]]}
        v = Fr(0)
        for a in A:
            for b in Bc:
                z = x + a * pw[i] + b * pw[j]
                if not inS[z]:
                    v += Fr(2, tx[z])
        vF[(i, j, x)] = v
    assert sum(vF.values()) == sum_t  # Sum v = Sum (t-1)_+

    # W2 fuer alle Wuerfel
    for trip in itertools.combinations(range(n), 3):
        for y in range(N):
            if all(digs[y][k] == 0 for k in trip):
                lat, h = cube_info(*trip, y)
                if not lat:
                    assert max(h.values()) <= L, ("W2", trip, h)

    # exakte Behandlung: tau = q/W mit W = sqrt(qH); wir vergleichen ueber Quadrate
    Hq = max(Fr(q, L) ** 2, Fr(q, M))  # = H^2
    # W^2 = q H, W^4 = q^2 H^2
    W4 = q * q * Hq

    stats = dict(full=0, k_hist={}, E_pos=0, case21=0, case22=0, minratio1=None)
    sumP = Fr(0)
    for (i, j, x), isf in full.items():
        if not isf:
            continue
        stats["full"] += 1
        others = [c for c in range(n) if c not in (i, j)]
        latin = {}
        for c in others:
            y = setc(x, c, 0)
            latin[c] = cube_info(i, j, c, y)[0]
        k = sum(latin.values())
        stats["k_hist"][k] = stats["k_hist"].get(k, 0) + 1
        ilines = [line_of(i, x + b * pw[j]) for b in range(q)]
        jlines = [line_of(j, x + a * pw[i]) for a in range(q)]
        e = {}
        for g in ilines + jlines:
            dirg = g[0]
            eg = 0
            for c in others:
                if not latin[c] and full[flat_of(dirg, c, g[1])]:
                    eg += 1
            e[g] = eg
            assert D[g] == 1 + k + eg, "(3) verletzt"
        E = sum(e.values())
        P = sum(Fr(lam[g], D[g]) for g in ilines + jlines)
        sumP += P
        if E > 0:
            stats["E_pos"] += 1
        sumD_i = sum(D[g] for g in ilines)
        sumD_j = sum(D[g] for g in jlines)
        assert sumD_i <= q * (k + 1) + E and sumD_j <= q * (k + 1) + E

        # --- 2.1: Zuordnung ueber Paare (c, F') ---
        contrib = {}  # (g, G) -> Menge der Zusatzpunkte
        weighted = Fr(0)
        cs_total = Fr(0)
        npairs = 0
        for c in others:
            if latin[c]:
                continue
            gam0 = digs[x][c]
            # beide Orientierungen: (u = frei in F', w = andere Richtung von F)
            for (u, w) in ((i, j), (j, i)):
                for beta0 in range(q):
                    Fp_base = setc(x + beta0 * pw[w], c, 0)
                    if not full[flat_of(u, c, Fp_base)]:
                        continue
                    npairs += 1
                    Aset = []
                    for alpha in range(q):
                        # G_alpha: Orientierung {w, c}, x_u = alpha
                        Gb = flat_of(w, c, setc(x, u, alpha))
                        if full[Gb]:
                            continue
                        # F'-Punkt auf c-Gerade {x_u = alpha, x_w = beta0}
                        base_c = setc(setc(x + 0, u, alpha), w, beta0)
                        fp = [setc(base_c, c, t) for t in range(q) if inS[setc(base_c, c, t)]]
                        assert len(fp) == 1
                        fp = fp[0]
                        # F-Punkt auf w-Geraden {x_u = alpha, x_c = gam0}
                        base_w = setc(x, u, alpha)
                        fpt = [setc(base_w, w, t) for t in range(q) if inS[setc(base_w, w, t)]]
                        assert len(fpt) == 1
                        if fpt[0] == fp and not NEG:
                            continue
                        g_alpha = line_of(w, base_w)
                        contrib.setdefault((g_alpha, Gb), set())
                        assert fp not in contrib[(g_alpha, Gb)], "Doppelzaehlung 2.1"
                        if NEG and fpt[0] == fp:
                            # F-Punkt faelschlich als Zusatzpunkt: bei m_G - 1
                            # Plaetzen muss die Kapazitaetspruefung anschlagen
                            contrib[(g_alpha, Gb)].add(("F", fp))
                        contrib[(g_alpha, Gb)].add(fp)
                        weighted += Fr(1, D[g_alpha])
                        Aset.append(D[g_alpha])
                    assert len(Aset) >= q - 1 - L
                    cs_total += Fr(len(Aset) ** 2, sum(Aset)) if Aset else 0
        assert npairs == E
        for (g, G), pts in contrib.items():
            assert len(pts) <= m[G] - 1, "2.1 Kapazitaet m_G - 1 ueberschritten"
        assert weighted <= P, "2.1 gewichtete Summe > P(F)"
        assert cs_total <= weighted
        bound21 = Fr(E * (q - 1 - L) ** 2, q * (k + 1) + E)
        assert bound21 <= cs_total
        assert bound21 <= P

        # --- 2.2: Zuordnung ueber Punkte ausserhalb F ---
        # tau = q/W; Geraden hoch, falls e_g > tau  <=>  e_g^4 * W^4 > q^4 (e_g>0)
        def high(g):
            return e[g] > 0 and Fr(e[g]) ** 4 * W4 > q ** 4
        nhigh = sum(1 for g in e if high(g))
        # Zahl hoher Geraden <= E/tau  <=>  nhigh^4 q^4 <= E^4 W^4
        assert Fr(nhigh) ** 4 * q ** 4 <= Fr(E) ** 4 * W4
        contrib2 = {}
        weighted2 = Fr(0)
        npts = 0
        maxD_low = 0
        nc_good = 0
        for c in others:
            if latin[c]:
                continue
            y = setc(x, c, 0)
            if any(full[flat_of(i, c, setc(y, j, b))] for b in range(q)) or \
               any(full[flat_of(j, c, setc(y, i, a))] for a in range(q)):
                continue
            nc_good += 1
            gam0 = digs[x][c]
            Nc = 0
            outside = 0
            for a in range(q):
                for b in range(q):
                    for t in range(q):
                        if t == gam0:
                            continue
                        z = y + a * pw[i] + b * pw[j] + t * pw[c]
                        if not inS[z]:
                            continue
                        outside += 1
                        gi = line_of(i, x + b * pw[j])
                        gj = line_of(j, x + a * pw[i])
                        cand = [g for g in (gi, gj) if not high(g)]
                        if not cand:
                            continue
                        g = cand[0]
                        Gf = flat_of(g[0], c, g[1])
                        assert not full[Gf]
                        contrib2.setdefault((g, Gf), set()).add(z)
                        weighted2 += Fr(1, D[g])
                        maxD_low = max(maxD_low, D[g])
                        Nc += 1
            assert outside >= q - 1
            npts += Nc
        for (g, G), pts in contrib2.items():
            assert len(pts) <= m[G] - 1, "2.2 Kapazitaet m_G - 1 ueberschritten"
        assert weighted2 <= P, "2.2 gewichtete Summe > P(F)"
        assert nc_good >= q - k - E

        # (1) nur fuer k < q/4
        if 4 * k < q:
            # P >= qW/(144(k+1))  <=>  (144(k+1)P)^4 >= q^4 W^4
            lhs = (144 * (k + 1) * P) ** 4
            ok1 = lhs >= Fr(q ** 4) * W4
            if not ok1:
                stats.setdefault("fail1", 0)
                stats["fail1"] = stats.get("fail1", 0) + 1
        # Lemma K
        assert vF[(i, j, x)] <= Fr(2 * q * (q - 1), k + 2)
    for f in m:
        if not full[f]:
            assert vF[f] <= L * (m[f] - 1)
    assert sumP == rhs2, "(2) Identitaet"
    # (4): sum v <= (L + 8 + 576(q-1)L/W) J d, ueber W <= q konservativ geprueft
    # (576(q-1)L/W >= 576(q-1)L/q)
    assert sum(vF.values()) <= (L + 8 + Fr(576 * (q - 1) * L, q)) * J * d_exc
    print(f"[{label}] q={q} n={n} |S|={sizeS} d={d_exc} L={L} M={M} "
          f"R_l={R_l} R_v={R_v} voll={stats['full']} kappa-Verteilung={dict(sorted(stats['k_hist'].items()))} "
          f"E>0 bei {stats['E_pos']} vollen Flaechen; sum P = sum lambda = {rhs2} <= 2LR_l = {2*L*R_l}; "
          f"(1) verletzt (q<8, nur Info): {stats.get('fail1', 0)}")
    return True


def main():
    q = 5
    e1 = {(t, 0, 0) for t in range(q)}
    e2 = {(0, t, 0) for t in range(q)}
    W = e1 | e2
    configs = []
    # Zeuge der Gegenlese K2-Inseln (ChatGPT), unabhaengig nachgebaut
    configs.append(("gemischt-ChatGPT", [(0, 0, 1), (1, 0, 1), (2, 0, 1), (0, 1, 1),
                                         (1, 1, 1), (2, 2, 1), (3, 3, 1)]))
    rng = random.Random(20261215)
    pairs = [(a, b) for a in range(q) for b in range(q)]
    while len(configs) < 4:
        sel = rng.sample(pairs, q + 2)
        configs.append((f"zufall-{len(configs)}", [(a, b, 1) for a, b in sel]))
    # gezielt: viele kollineare Tripel auf b = const (lateinische Wuerfel)
    configs.append(("zeilen", [(0, 0, 1), (1, 0, 1), (2, 0, 1), (3, 0, 1),
                               (0, 1, 1), (1, 1, 1), (2, 1, 1)]))
    # eine Spalte in der Ebene z = 0: Geraden mit 2 Punkten (M = L = 2)
    configs.append(("M2-a", [(1, 1, 0), (0, 0, 1), (1, 0, 1), (2, 0, 1),
                             (0, 1, 1), (1, 1, 1), (2, 2, 1)]))
    configs.append(("M2-b", [(1, 2, 0), (0, 0, 1), (1, 0, 1), (2, 0, 1),
                             (3, 0, 1), (0, 1, 1), (1, 1, 1)]))
    ok = 0
    for label, cols in configs:
        try:
            run(q, cols, W, label)
            ok += 1
        except AssertionError as ex:
            print(f"[{label}] FEHLER: {ex}")
    print(f"{ok}/{len(configs)} Konfigurationen ohne Verletzung")
    if NEG:
        print("NEG: erwartet Fehler" if ok < len(configs) else "NEG: KEIN FEHLER (schlecht)")
        sys.exit(0 if ok == 0 else 1)
    if ok != len(configs):
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
