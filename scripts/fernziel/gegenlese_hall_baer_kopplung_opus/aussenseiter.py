"""Gegenlese Opus: unabhaengige Nachrechnung des Aussenseiter-Kriteriums (Dot §5, Maximalebene E0)
und der Zwangsfreiheit (H) fuer s = 7, 9, 11, 13 und s = 17, 19 (Dot §4)."""
from math import comb
for s in (7, 9, 11, 13, 17, 19):
    for h in range(3):
        r = s - 1 + h; t = s + 1 + h; L = 2*t - 1 - (1 if h % 2 == 0 else 0)
        f = (4 + h) if s == 9 else (2 + h)
        H = lambda k: max(0, k*(s - k + 1) - L)
        zwang = [k for k in range(3, r) if H(k) > 2*k]
        tot = []
        for m in range(3, r):
            ks = range(3, min(m, r - m + 2) + 1)
            nonforced = [H(k) for k in ks if H(k) <= 2*k]
            hmin = min(nonforced) if nonforced else None
            budget = 2*(r - 1) + 2*(m // 2)
            need = comb(m, 2) - f
            if need > 0 and (hmin is None or need*hmin > budget): tot.append(m)
        print(f"s={s} h={h} r={r} L={L} f={f} zwangsfrei k={zwang[0] if zwang else '-'}..{zwang[-1] if zwang else '-'} "
              f"Aussenseiter-tot m={tot}")
