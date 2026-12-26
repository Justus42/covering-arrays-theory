r"""Zahlenbedingungen im Beweis von Satz R1-hh (Bericht, Abschnitt 3), fuer p = 3..31.
k = q-p-1 (Bogengroesse im Typ hh), t = q+2-k = p+3, q = p^2."""
def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
cols = [('V  k>=2t+2 (Ball-Lavrauw 39)', lambda p, q, k, t: k >= 2 * t + 2),
        ('Ab k>2t (Abspaltung)', lambda p, q, k, t: k > 2 * t),
        ('A2 (q-1)/2>p+2 (Kegelschn.)', lambda p, q, k, t: (q - 1) / 2 > p + 2),
        ('A3 2k>q+1', lambda p, q, k, t: 2 * k > q + 1),
        ('Bred k>8', lambda p, q, k, t: k > 8),
        ('Bsing 2k>q+4p+2 (Weil, g<=2)', lambda p, q, k, t: 2 * k > q + 4 * p + 2),
        ('Bglatt k>28 (Doppeltang.)', lambda p, q, k, t: k > 28),
        ('Bglatt 2k>q+1+6p (Weil, g=3)', lambda p, q, k, t: 2 * k > q + 1 + 6 * p)]
print('p  q    k   t  ' + ' | '.join(c[0] for c in cols))
for p in [x for x in range(3, 32) if isprime(x)]:
    q = p * p; k = q - p - 1; t = q + 2 - k
    r = [c[1](p, q, k, t) for c in cols]
    print('%-2d %-4d %-3d %-2d ' % (p, q, k, t) + ' '.join('ja ' if x else 'NEIN' for x in r)
          + '   => Handbeweis %s' % ('gilt' if all(r[:6]) and (r[6] or r[7]) else 'greift nicht'))
