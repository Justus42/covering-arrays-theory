#!/usr/bin/env python3
"""Unabhaengige Pruefung einer Kegelloesung im vollen Rang (c = q, P = einheit).

Liest die Kegelbasis B aus einer Rohausgabe von kegel_opt.py, baut
T = {(y_1..y_q, -sum y) : (y_1..y_q) in Kegel ueber B} in L und prueft ohne
Geradenrechnung:  T liegt in L;  fuer jedes Spaltenpaar {i,j} sieht die
Projektion von T auf die uebrigen q-1 Spalten alle q^(q-1) Tupel
(gleichwertig: T trifft jede 2-Flaeche von L).  Schreibt T zeilenweise.

Aufruf: pruefe_voll.py q rohdatei ausgabedatei      (nur Primzahlen q)
"""
import sys, ast, itertools, hashlib

q, roh, aus = int(sys.argv[1]), sys.argv[2], sys.argv[3]
assert all(q % p for p in range(2, q)), 'nur Primzahlen'
B = None
for zeile in open(roh):
    if zeile.startswith('B '):
        B = ast.literal_eval(zeile[2:])
assert B and all(len(p) == q for p in B)
C = {tuple([0] * q)} | {tuple(l * x % q for x in p) for p in B for l in range(1, q)}
T = sorted(y + ((-sum(y)) % q,) for y in C)
assert all(sum(y) % q == 0 for y in T)
b = q ** (q - 1)
for i, j in itertools.combinations(range(q + 1), 2):
    rest = [k for k in range(q + 1) if k not in (i, j)]
    bild = {tuple(y[k] for k in rest) for y in T}
    assert len(bild) == b, (i, j, len(bild))
with open(aus, 'w') as f:
    for y in T:
        f.write(' '.join(map(str, y)) + '\n')
hd = hashlib.sha256(open(aus, 'rb').read()).hexdigest()
print(f'q={q} |B|={len(B)} |T|={len(T)} b={b} s={len(T) - b} sigma={(len(T) - b) * q * q / b:.3f} '
      f'alle {(q + 1) * q // 2} Spaltenpaare vollstaendig; sha256={hd}')
