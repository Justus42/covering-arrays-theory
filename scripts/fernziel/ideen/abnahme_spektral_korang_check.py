"""Abnahme SPEKTRAL-MESSUNG (PR #312) und KORANG-S4 (ChatGPT) -- eigener Pruefcode, Claude 09.12.2026.
1. CA(4250;5,7,5): Translationsstabilisator K in Z_5^7, Korang, |W|, delta_4.
2. Paaridentitaet (II) an CA(340;4,6,4), CA(4250;5,7,5) (Gewicht 1 bei tau = 0).
3. ChatGPTs s = 3-Gegenbeispiele (q = 3 ueber F_3, q = 4 ueber F_4): Bedingung W + U_ij = V fuer alle Paare.
4. ChatGPTs s = 4-Schranke bei q = 3..9 gegen den gemessenen Wert delta_4 = 9 (q = 5).
"""
import sys, os, itertools, math
from collections import Counter

def load(p): return [tuple(int(x) for x in l.split()) for l in open(p) if l.strip()]

def stabilizer(S, q):
    Sset = set(S); x0 = S[0]; K = []
    for y in S:
        v = tuple((b - a) % q for a, b in zip(x0, y))
        if all(tuple((a + c) % q for a, c in zip(z, v)) in Sset for z in S): K.append(v)
    return K

def krawtchouk(k, i, n, q):
    return sum((-1) ** j * (q - 1) ** (k - j) * math.comb(i, j) * math.comb(n - i, k - j) for j in range(k + 1))

def check_II(S, q):
    n = q + 2; N = len(S); B = q ** q; d = N - B
    D = Counter(sum(a != b for a, b in zip(x, y)) for x in S for y in S)
    a = [sum(D[i] * krawtchouk(k, i, n, q) for i in range(n + 1)) for k in range(n + 1)]
    assert sum(a) == q ** n * N and min(a) >= 0
    def C2(m): return m * (m - 1) // 2   # Polynom: C(-1,2) = 1
    Qhat = sum(a[k] * C2(n - k - 1) for k in range(1, n + 1))
    lhs = B * (D[1] + D[2]); rhs = N * ((q - 1) * B + math.comb(q + 1, 2) * d) + Qhat
    return lhs == rhs, D[1], Qhat / (q * B * B)

class GF:
    def __init__(s, q): s.q = q
    def add(s, a, b): return a ^ b if s.q == 4 else (a + b) % s.q
    def mul(s, a, b):
        if s.q != 4: return a * b % s.q
        x = (a if b & 1 else 0) ^ ((a << 1) if b & 2 else 0)
        return x ^ 7 if x & 4 else x

def coset_condition(q, W, cols):
    f = GF(q); s = len(cols[0]); V = list(itertools.product(range(q), repeat=s))
    for c1, c2 in itertools.combinations(cols, 2):
        U = {tuple(f.add(f.mul(a, x), f.mul(b, y)) for x, y in zip(c1, c2)) for a in range(q) for b in range(q)}
        if len({tuple(f.add(w_, u_) for w_, u_ in zip(w, u)) for w in W for u in U}) != len(V): return False
    return True

base = sys.argv[1]
S5 = load(os.path.join(base, "CA_4250_5_7_5.txt"))
K = stabilizer(S5, 5)
print("q=5: |K| =", len(K), " Korang s =", 7 - round(math.log(len(K), 5)), " |W| =", len(S5) // len(K), " delta_4 =", len(S5) // len(K) - 25)
for q, fn in ((4, "CA_340_4_6_4.txt"), (5, "CA_4250_5_7_5.txt")):
    ok, D1, ratio = check_II(load(os.path.join(base, fn)), q)
    print(f"(II) q={q}: {ok}, D1 = {D1}, Qhat/(qB^2) = {ratio:.3f}")
print("s=3 Gegenbeispiel q=3:", coset_condition(3, [(0,0,0),(1,0,0),(0,1,0),(0,0,1)], [(0,1,1),(1,0,1),(1,1,0),(1,1,1),(1,1,2)]))
print("s=3 Gegenbeispiel q=4:", coset_condition(4, [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(0,0,2),(0,2,0)], [(0,1,2),(1,0,3),(1,1,2),(1,2,1),(1,3,0),(1,3,3)]))
for q in (3, 4, 5, 7, 8, 9):
    J = math.comb(q + 2, 2)
    b = math.ceil((math.sqrt((J + q + 1) ** 2 + 4 * J * q * q * (q - 1)) - (J + q + 1)) / (2 * J))
    print(f"s=4 Schranke q={q}: delta_4 >= {b}  (sqrt(2q) = {math.sqrt(2*q):.2f})")
