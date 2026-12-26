#!/usr/bin/env python3
"""SAT-Kodierung des Ableitungsmodells A(p) (Dokument §7).

Fixiere Koordinate a und ein Nichtnullsymbol s.  Zu jeder Viererteilmenge R der
uebrigen p+1 Koordinaten gibt es genau ein Codewort mit a = s, das ausserhalb
{a} u R verschwindet; es hat Traeger genau {a} u R.  Wir kodieren seine Symbole
c_R(x) in 0..p-2 (x in R).
  (P) zwei Woerter mit |R n R'| = 2 stimmen nicht auf beiden gemeinsamen
      Koordinaten ueberein, bei |R n R'| = 3 auf keiner (Abstand >= 5);
  (G) fuer jede Koordinate x, jedes Symbol g und jede Ecke y != x:
      #{R : x,y in R, c_R(x) = g} >= (p-3)/2  (Gradbedingung des Paares (a,x)).
Umgebungsvariable ROWFIX: JSON-Liste von Bitmasken, legt die Zeile der Koordinate p fest.
Option 'sym': Normierung durch Umbenennen der Symbole je Koordinate (siehe Dok.).
Aufruf: enc_derived.py p [sym] [mapfile] > cnf
"""
import itertools, json, os, sys

p = int(sys.argv[1])
sym = len(sys.argv) > 2 and sys.argv[2] == 'sym'
mapfile = sys.argv[3] if len(sys.argv) > 3 else None
q = p - 1
N = p + 1
lo = (p - 3) // 2
RS = list(itertools.combinations(range(N), 4))
nv = 0
cl = []


def new():
    global nv
    nv += 1
    return nv


def amo(lits):
    n = len(lits)
    if n <= 1:
        return
    if n <= 6:
        for x, y in itertools.combinations(lits, 2):
            cl.append([-x, -y])
        return
    s = [new() for _ in range(n - 1)]
    cl.append([-lits[0], s[0]])
    for k in range(1, n - 1):
        cl.append([-lits[k], s[k]])
        cl.append([-s[k - 1], s[k]])
        cl.append([-lits[k], -s[k - 1]])
    cl.append([-lits[n - 1], -s[n - 2]])


def atleast(lits, k):
    n = len(lits)
    prev = [None] * (k + 1)
    for i in range(1, n + 1):
        cur = [None] * (k + 1)
        x = lits[i - 1]
        for j in range(1, min(i, k) + 1):
            v = new()
            cur[j] = v
            a = prev[j]
            b = prev[j - 1] if j >= 2 else None
            if a is None:
                cl.append([-v, x])
                if j >= 2:
                    cl.append([-v, b])
            else:
                cl.append([-v, a, x])
                if j >= 2:
                    cl.append([-v, a, b])
        prev = cur
    cl.append([prev[k]])


X = {}
for R in RS:
    for x in R:
        v = [new() for _ in range(q)]
        cl.append(v[:])
        amo(v)
        X[(R, x)] = v
for x, y in itertools.combinations(range(N), 2):
    sup = [R for R in RS if x in R and y in R]
    for g in range(q):
        for h in range(q):
            ws = []
            for R in sup:
                w = new()
                cl.append([-X[(R, x)][g], -X[(R, y)][h], w])
                ws.append(w)
            amo(ws)
# Schnitt drei: die drei gemeinsamen Symbole sind alle verschieden
for U in itertools.combinations(range(N), 3):
    sup = [R for R in RS if set(U) <= set(R)]
    for x in U:
        for g in range(q):
            amo([X[(R, x)][g] for R in sup])
if lo > 0:
    for x in range(N):
        for y in range(N):
            if y == x:
                continue
            sup = [R for R in RS if x in R and y in R]
            for g in range(q):
                atleast([X[(R, x)][g] for R in sup], lo)
rowfix = os.environ.get('ROWFIX')
if rowfix:
    # Zeile der letzten Koordinate x = p fest: Zelle c = Bitmaske ueber die
    # lexikographisch nummerierten Tripel der Koordinaten 0..p-1 (Dots Vertreter).
    masks = json.loads(rowfix)
    TRp = list(itertools.combinations(range(p), 3))
    for c, m in enumerate(masks):
        for n, T in enumerate(TRp):
            if m >> n & 1:
                cl.append([X[(T + (p,), p)][c]])
if sym:
    # Symbole jeder Koordinate x frei umbenennbar: wir normieren die Woerter
    # auf R = {0,1,2,3} (alle Koordinaten 0..3 Symbol 0) und fuer x >= 4 das
    # Wort auf {0,1,2,x} an x auf Symbol 0.
    for x in range(4):
        cl.append([X[((0, 1, 2, 3), x)][0]])
    for x in range(4, N - (1 if rowfix else 0)):
        cl.append([X[((0, 1, 2, x), x)][0]])
print(f"p cnf {nv} {len(cl)}")
print('\n'.join(' '.join(map(str, c)) + ' 0' for c in cl))
if mapfile:
    with open(mapfile, 'w') as f:
        json.dump({','.join(map(str, R)) + ':' + str(x): v for (R, x), v in X.items()}, f)
