# Satz L (d) im RS-Modell (zwei Familien), Primkoerper
from collections import Counter
from math import comb
for q in (5, 7, 11, 13):
    xs = range(1, q)
    inv = {x: pow(x, q - 2, q) for x in xs}
    f1 = [tuple((a + b * x + c * x * x) % q for x in xs) for a in range(q) for b in range(q) for c in range(1, q)]
    f2 = [tuple((a + b * x + c * inv[x]) % q for x in xs) for a in range(q) for b in range(q) for c in range(1, q)]
    soll = {3: comb(q - 1, 3), 2: (q - 1) * (q - 2), 1: (q - 1) * (q * q - q + 2) // 2, 0: (q - 1) * q * (q + 1) // 3}
    ok = True
    for K in f1[:: max(1, len(f1) // 7)]:
        cnt = Counter(sum(u == v for u, v in zip(K, K2)) for K2 in f2)
        ok &= dict(cnt) == soll
    for K in f2[:: max(1, len(f2) // 7)]:
        cnt = Counter(sum(u == v for u, v in zip(K, K2)) for K2 in f1)
        ok &= dict(cnt) == soll
    # innerhalb einer Familie: max 2, Schicht max 1
    print(q, soll, 'ok' if ok else 'FEHLER', sum(soll.values()) == q * q * (q - 1))
