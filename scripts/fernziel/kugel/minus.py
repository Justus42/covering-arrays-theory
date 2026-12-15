#!/usr/bin/env python3
"""Satz M minus Punkte: entfernt nacheinander (gierig) Punkte aus dem Matching-Paar,
solange die Menge eine Ueberdeckung bleibt und N2/e steigt; zaehlt jeweils neu
mit zaehle.zaehle.  Aufruf: minus.py q r"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/packung')
from koerper import Koerper  # noqa: E402
from zaehle import matching_paar, zaehle  # noqa: E402

q, r = int(sys.argv[1]), int(sys.argv[2])
K = Koerper(q)
S = matching_paar(K, r, 0, 1)
res = zaehle(K, r, S)
best = res['N2'] / res['e']
print(f"Start: |S|={len(S)} e={res['e']} N2/e={best:.4f}")
while True:
    kand = None
    for x in S:
        T = [y for y in S if y != x]
        rs = zaehle(K, r, T)
        if rs['unbedeckt'] == 0 and rs['e'] > 0 and rs['N2'] / rs['e'] > best + 1e-12:
            best, kand, kres = rs['N2'] / rs['e'], x, rs
    if kand is None:
        break
    S.remove(kand)
    print(f"ohne {kand}: e={kres['e']} N2={kres['N2']} N2/e={best:.4f} N_k={kres['Nk']}")
print(f"Ende: e={len(S) - q ** (r - 2)} N2/e={best:.4f}")
