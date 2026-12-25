"""Neon §5 (q = 5), drei Pruefungen:
 1. Fuer A0 in {2,3,4}: welche Typ-b-Boegen (C, D) sind mit F_a = {(A0,0), (A0-1,1), (A0,1)}
    vertraeglich, welche Paare davon untereinander? (direkt und ueber (*))
 2. Die 40 gemischten 5-Bueschel aus mixed.py bilden eine Bahn der Gruppe der Ordnung 40
    (x,y) -> (x, alpha*y + lam*(x-1)), dazu die Lageninvolution (x,y) -> (1/x, y/x);
    P0 liegt darin.
 3. Fortsetzung von P0 auf [x=1]: vertraegliche uebrige Boegen, zulaessige 5-Bueschel durch
    (1,1) und (1,2), vertraegliche Paare solcher Bueschel."""
from itertools import combinations
from mixed import bundles, compat

q = 5
F, X, arcs, out = bundles(q)
Fs = list(range(1, q))  # sichtbare x
N = F.nonsquares


def fa(A, B):  # Typ a durch (1,0), ganze Funktion auf F_q^*
    return tuple(F.mul[F.sub(x, 1)][F.add[F.mul[A][x]][B]] for x in Fs)


def fb(C, D):
    return tuple(F.mul[F.mul[F.sub(x, 1)][F.add[F.mul[D][x]][C]]][F.inv[x]] for x in Fs)


def star(A, B, C, D):  # Bedingung (*)
    d = F.add[F.mul[F.sub(B, D)][F.sub(B, D)]][F.mul[4 % q][F.mul[A][C]]]
    return d in N or (C == F.neg[A] and F.sub(B, D) == F.neg[F.mul[2][A]])


def ok(u, v):  # hoechstens ein gemeinsamer sichtbarer Punkt
    return sum(a == b for a, b in zip(u, v)) <= 1


print("1. Kandidaten A0 (Neon §5):")
for A0 in (2, 3, 4):
    Fa = [(A0, 0), (A0 - 1, 1), (A0, 1)]
    assert all(ok(fa(*u), fa(*v)) for u, v in combinations(Fa, 2))
    cand = [(C, D) for C in range(1, q) for D in range(q) if all(ok(fa(*u), fb(C, D)) for u in Fa)]
    cand2 = [(C, D) for C in range(1, q) for D in range(q) if all(star(*u, C, D) for u in Fa)]
    assert cand == cand2
    pairs = [(u, v) for u, v in combinations(cand, 2) if ok(fb(*u), fb(*v))]
    print(f"  A0={A0}: vertraegliche (C,D): {cand}; vertraegliche Paare: {pairs}")

# 2. Bahn
def act(f, alpha, lam, inv):
    g = {x: F.add[F.mul[alpha][f[i]]][F.mul[lam][F.sub(x, 1)]] for i, x in enumerate(Fs)}
    if inv:
        g = {x: F.mul[g[F.inv[x]]][x] for x in Fs}
    return tuple(g[x] for x in Fs)


idx = {x: i for i, x in enumerate(Fs)}


def to_full(vals):  # Werte auf X = F_q^* \ {1} -> Werte auf F_q^* (f(1) = 0)
    d = dict(zip(X, vals)); d[1] = 0
    return tuple(d[x] for x in Fs)


mixed = {frozenset(to_full(arcs[i][2]) for i in cl) for cl in out['mixed']}
P0 = frozenset([fa(2, 0), fa(1, 1), fa(2, 1), fb(1, 3), fb(4, 0)])
orbit = {frozenset(act(f, al, la, iv) for f in P0) for al in range(1, q) for la in range(q) for iv in (0, 1)}
print(f"2. gemischte 5-Bueschel: {len(mixed)}; P0 darunter: {P0 in mixed}; Bahn von P0: {len(orbit)}; "
      f"Bahn = alle: {orbit == mixed}")

# 2b. Mehrheitsseite (3 Boegen) in allen 40 Bueschen nicht kollinear im Parameterraum
def collinear(P):  # drei Punkte auf einer Geraden der Richtungen 1. = const, 2. = const, Summe = const
    return any(len({h(p) for p in P}) == 1 for h in (lambda p: p[0], lambda p: p[1], lambda p: F.add[p[0]][p[1]]))


maj = []
for cl in out['mixed']:
    ta = [arcs[i][1] for i in cl if arcs[i][0] == 'a']
    tb = [arcs[i][1] for i in cl if arcs[i][0] == 'b']
    maj.append(collinear(ta if len(ta) == 3 else tb))
print(f"2b. Mehrheitsseite kollinear in {sum(maj)} von {len(maj)} Bueschen (Neon: 0)")

# 3. Fortsetzung auf [x=1]
allarcs = [tuple(F.add[F.add[F.mul[c][F.mul[x][x]]][F.mul[m][x]]][t] for x in Fs)
           for c in range(1, q) for m in range(q) for t in range(q)]
allarcs += [tuple(F.add[F.add[F.mul[d][F.inv[x]]][F.mul[n][x]]][s] for x in Fs)
            for d in range(1, q) for n in range(q) for s in range(q)]
assert len(set(allarcs)) == 2 * q * q * (q - 1)
rest = [f for f in allarcs if f[idx[1]] != 0 and all(ok(f, g) for g in P0)]
print(f"3. Boegen ohne (1,0), mit allen fuenf Boegen von P0 vertraeglich: {len(rest)}")
B = {}
for y in (1, 2, 3, 4):
    through = [f for f in rest if f[idx[1]] == y]
    B[y] = [S for S in combinations(through, q) if all(ok(u, v) for u, v in combinations(S, 2))]
    print(f"   zulaessige 5-Bueschel durch (1,{y}): {len(B[y])}")
for y1, y2 in combinations((1, 2, 3, 4), 2):
    good = sum(1 for S in B[y1] for T in B[y2] if all(ok(u, v) for u in S for v in T))
    print(f"   Paare (1,{y1})/(1,{y2}): {len(B[y1]) * len(B[y2])}, davon vertraeglich: {good}")
