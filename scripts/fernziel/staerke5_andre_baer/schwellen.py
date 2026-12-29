"""Exakte ganzzahlige Schwellen der uebertragenen Schritte (Bericht §2, §3).

Bezeichnungen: s ungerade Primzahlpotenz, q = s^2, K ersetzte Reguli, h_I verborgene geerbte
Klassen (0..2), h_B = 2 - h_I verborgene Baer-Klassen.
  n = s^2 + 1 - K(s+1) - h_I   sichtbare geerbte Geraden,  |K_dual| = n + 1
  t = K(s+1) + h_I             fehlende Richtungen der Huelle (Grad 2t)
  L = 2t - 1 - [t gerade]      Tangenten ausser der Fern-Tangente an einem nichtfreien Punkt
  R' = (K-1)(s+1)              hoechstens so viele fremde Baer-Kosetten (schlechtester Fall)
(BL)   n + 1 >= 2t + 2                         Ball-Lavrauw Satz 39 anwendbar
(FF_k) k(s-k+1) - 2k - R' > L                   eine Ebene mit k Kappenpunkten ist frei
(PB)   b(n - s + b - 1) > 2t(2s-1)            ebener Block aus b Kosetten faellt (Bezout + Fernform);
       b = s+1 faellt immer ((s+2)-Bogen in PG(2,s)).
       PB_block: fuer b = s-1 und b = s (jeder ebene Teilblock aus >= s-1 Kosetten),
       PB_kappe: fuer alle b mit s-1+h_I <= b <= s (ganze ebene Familienkappe; eine Familie hat
                 r_i = s+1-h_i >= s+1-h_B = s-1+h_I sichtbare Kosetten).
"""


def ist_ungerade_pp(n):
    if n < 3 or n % 2 == 0:
        return False
    p = next(d for d in range(3, n + 1, 2) if n % d == 0)
    while n % p == 0:
        n //= p
    return n == 1


def groessen(s, K, hI):
    n = s * s + 1 - K * (s + 1) - hI
    t = K * (s + 1) + hI
    L = 2 * t - 1 - (1 if t % 2 == 0 else 0)
    Rp = (K - 1) * (s + 1)
    return n, t, L, Rp


def bl(s, K, hI):
    n, t, _, _ = groessen(s, K, hI)
    return n + 1 >= 2 * t + 2


def pb_b(s, K, hI, b):
    n, t, _, _ = groessen(s, K, hI)
    return b == s + 1 or (s >= 7 and bl(s, K, hI) and b * (n - s + b - 1) > 2 * t * (2 * s - 1))


def pb(s, K, hI):            # PB_block
    return all(pb_b(s, K, hI, b) for b in (s - 1, s))


def pb_kappe(s, K, hI):
    return all(pb_b(s, K, hI, b) for b in range(s - 1 + hI, s + 1))


def fenster(s, K, hI):
    n, t, L, Rp = groessen(s, K, hI)
    return [k for k in range(3, s + 2) if k * (s - k + 1) - 2 * k - Rp > L]


def main():
    print("== Tabelle 1: kleinstes ungerades s (Primzahlpotenz) mit (BL) bzw. (PB) fuer alle h_I = 0,1,2;")
    print("   ab dort gilt es fuer alle groesseren s (geprueft bis s = 400)")
    print("K | s_BL | s_PB_kappe | s_PB_block | Fenster (FF) bei s = s_PB_block, h_I = 2 | 3 im Fenster?")
    for K in range(1, 11):
        sbl = spb = spk = None
        for s in range(3, 401, 2):
            if not ist_ungerade_pp(s):
                continue
            if sbl is None and all(bl(s, K, h) for h in range(3)):
                sbl = s
            if spb is None and all(pb(s, K, h) for h in range(3)):
                spb = s
            if spk is None and all(pb_kappe(s, K, h) for h in range(3)):
                spk = s
        # Monotonie ab der Schwelle pruefen
        for s in range(spb, 401, 2):
            if ist_ungerade_pp(s):
                assert all(pb(s, K, h) and bl(s, K, h) for h in range(3)), (K, s)
        for s in range(spk, 401, 2):
            if ist_ungerade_pp(s):
                assert all(pb_kappe(s, K, h) for h in range(3)), (K, s)
        w = fenster(spb, K, 2)
        ws = f"[{w[0]}, {w[-1]}] ({len(w)} Werte)" if w else "leer"
        print(f"{K} | {sbl} | {spk} | {spb} | {ws} | {'ja' if 3 in w else 'nein'}")
    print()
    print("== Tabelle 2: Bruchstelle. Fuer K >= 2 liegt k = 3 fuer kein s im Fenster;")
    print("   kleinstes k im Fenster (h_I = 2, schlechtester Fall) und Vergleich mit Hall (K = 1)")
    print("s | K=1: k_min, [3,s-4] im Fenster? | K=2: k_min | K=3: k_min | K=4: k_min")
    for s in (7, 9, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 49, 53, 59, 61, 101, 199):
        zeile = [str(s)]
        for K in (1, 2, 3, 4):
            w = fenster(s, K, 2)
            km = w[0] if w else '-'
            if K == 1:
                voll = all(k in w for k in range(3, s - 3))
                zeile.append(f"{km}, {'ja' if voll else 'nein'}")
            else:
                zeile.append(f"{km}")
        print(' | '.join(zeile))
    # allgemeine Pruefung: fuer K >= 2 nie k = 3 (bis s = 400, K bis 30); Grund: L >= 4s+2 > 3s-6
    for s in range(3, 401, 2):
        for K in range(2, 31):
            for h in range(3):
                assert 3 not in fenster(s, K, h)
                n, t, L, Rp = groessen(s, K, h)
                assert L >= 4 * s + 2 > 3 * (s - 2)
    print("Pruefung: fuer alle ungeraden s <= 400, 2 <= K <= 30, h_I <= 2: 3 nicht im Fenster, L >= 4s+2 > 3(s-2)")
    print()
    print("== Tabelle 3: groesstes K mit (PB) bzw. (BL) fuer alle h_I, je s (Andre: K_eff = min(K, s-1-K))")
    print("s | K_max(BL) | K_max(PB_kappe) | K_max(PB_block) | (s-1)/2")
    for s in (7, 9, 11, 13, 17, 19, 23, 25, 27, 29, 31, 37, 41, 49, 61, 81, 101, 121, 199):
        kb = max([K for K in range(1, s) if all(bl(s, K, h) for h in range(3))], default=0)
        kp = max([K for K in range(1, s) if all(pb(s, K, h) for h in range(3))], default=0)
        kk = max([K for K in range(1, s) if all(pb_kappe(s, K, h) for h in range(3))], default=0)
        print(f"{s} | {kb} | {kk} | {kp} | {(s - 1) // 2}")


if __name__ == '__main__':
    main()
