#!/usr/bin/env python3
"""Staerke 5, Ordnung p^2: direkte RA-Route (Baustein C).
Exakte F_p-Arithmetik, nur Standardbibliothek, keine Zufallszahlen.
Abschnitte: R (Ramsey/Goodman-Arithmetik), F (Formeln der sechs Tests gegen
Blockraenge), A (RS-Rahmen, MR k=1,2,3), G (lokales Gegenmodell G45),
P (was ausserhalb fehlt: Level-1-Verletzungen des Modells)."""
import sys
from itertools import combinations, product

p = int(sys.argv[1]) if len(sys.argv) > 1 else 5
NS = {3: 2, 5: 2, 7: 3}[p]          # Nichtquadrat, theta^2 = NS
q = p * p

# ---------- 2x2-Matrizen ueber F_p als 4-Tupel (a,b,c,d) = [[a,b],[c,d]] ----------
def add(a, b): return tuple((x + y) % p for x, y in zip(a, b))
def sub(a, b): return tuple((x - y) % p for x, y in zip(a, b))
def neg(a): return tuple(-x % p for x in a)
def mul(a, b):
    return ((a[0]*b[0] + a[1]*b[2]) % p, (a[0]*b[1] + a[1]*b[3]) % p,
            (a[2]*b[0] + a[3]*b[2]) % p, (a[2]*b[1] + a[3]*b[3]) % p)
def det(a): return (a[0]*a[3] - a[1]*a[2]) % p
def inv(a):
    d = pow(det(a), -1, p)
    return (a[3]*d % p, -a[1]*d % p, -a[2]*d % p, a[0]*d % p)
I2 = (1, 0, 0, 1); Z2 = (0, 0, 0, 0)
ALL = list(product(range(p), repeat=4))

# ---------- F_q = F_p(theta), Element (a,b) = a + b theta ----------
def fmul(x, y): return ((x[0]*y[0] + NS*x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0]) % p)
def finv(x):
    d = pow((x[0]*x[0] - NS*x[1]*x[1]) % p, -1, p)
    return (x[0]*d % p, -x[1]*d % p)
def fadd(x, y): return ((x[0]+y[0]) % p, (x[1]+y[1]) % p)
def fsub(x, y): return ((x[0]-y[0]) % p, (x[1]-y[1]) % p)
def M(x):  # Rechtsmultiplikation auf Zeilenvektoren (u,v) ~ u + v theta
    return (x[0], x[1], NS*x[1] % p, x[0])
FQ = [(a, b) for a in range(p) for b in range(p)]
ONE = (1, 0); ZERO = (0, 0)

# ---------- Rang ueber F_p ----------
def rank(rows):
    A = [list(r) for r in rows]; r = 0; ncol = len(A[0])
    for c in range(ncol):
        k = next((k for k in range(r, len(A)) if A[k][c]), None)
        if k is None: continue
        A[k], A[r] = A[r], A[k]; iv = pow(A[r][c], -1, p)
        A[r] = [x*iv % p for x in A[r]]
        for k in range(len(A)):
            if k != r and A[k][c]:
                f = A[k][c]; A[k] = [(x - f*y) % p for x, y in zip(A[k], A[r])]
        r += 1
    return r

def blocks_full(cols):
    """cols: Liste von Bloecken, jeder Block = Liste von 2x2-Matrizen (Zeilenbloecke).
    Gibt True, wenn die zusammengesetzte quadratische Matrix invertierbar ist."""
    nb = len(cols[0])
    rows = []
    for b in range(nb):
        for rr in range(2):
            row = []
            for blk in cols:
                m = blk[b]; row += [m[2*rr], m[2*rr+1]]
            rows.append(row)
    return rank(rows) == len(rows)

out = []
def say(*a):
    s = " ".join(str(x) for x in a); out.append(s); print(s, flush=True)

say(f"== p={p}, q={q} ==")

# ================= R: Ramsey/Goodman fuer 51 Spalten =================
if p == 7:
    n = 51
    tri = n*(n-1)*(n-2)//6
    # max sum_v d_v(n-1-d_v) unter Paritaet (Gradsumme gerade)
    best = 0
    # n-1 = 50 gerade: d=25 optimal (625); 51*25 ungerade -> ein Knoten 24 oder 26
    best = (n-1)*25*25 + 24*26 if (n*25) % 2 else n*625
    mono = tri - best//2
    say("R: Tripel", tri, "| Goodman: monochromatische Dreiecke >=", mono)
    say("R: Mantel: ergaenzbare Fastebenen <=", n*n//4, "| nicht ergaenzbare >=", n*(n-1)//2 - n*n//4)
    # kleiner Ramsey-Kontrolltest R(3,3)=6: K5 hat Faerbung ohne einfarbiges Dreieck, K6 nicht
    def has_mono(nn, col):
        return any(col[(a,b)] == col[(a,c)] == col[(b,c)] for a,b,c in combinations(range(nn),3))
    k5 = {(a,b): (1 if (b-a) % 5 in (1,4) else 0) for a,b in combinations(range(5),2)}
    e6 = list(combinations(range(6),2))
    allmono6 = all(has_mono(6, dict(zip(e6, bits))) for bits in product((0,1), repeat=15))
    say("R: K5 ohne einfarbiges Dreieck:", not has_mono(5, k5), "| jede 2-Faerbung von K6 hat eines:", allmono6)

# ================= A: RS-Rahmen =================
# f(u)=t0(1-u)+t1 u+tinf(u^4-u)+u(u-1)(alpha+beta u); sichtbare Spalte f(u)/(u(u-1))
# = y - x sigma - sum t_r C^r mit y=alpha, x=-beta, sigma=u,
# C^0=1/u, C^1=-1/(u-1), C^inf=-(u^2+u+1)
RS = [u for u in FQ if u not in (ZERO, ONE)]
FAM = ("0", "1", "inf")
def rs_data(u):
    um1 = fsub(u, ONE)
    c0 = finv(u)
    c1 = fsub(ZERO, finv(um1))
    cinf = fsub(ZERO, fadd(fadd(fmul(u, u), u), ONE))
    return M(u), {"0": M(c0), "1": M(c1), "inf": M(cinf)}

def G(sig, C, fams):
    """Blockspalte des Funktionals y - x sigma - sum t_r C^r (Zeilen: x, y, t_r...)."""
    return [neg(sig), I2] + [neg(C[r]) for r in fams]

def U(Ci, Cj, si, sj): return mul(sub(Ci, Cj), inv(sub(sj, si)))
def V(Ci, Cj, si, sj): return add(Ci, mul(U(Ci, Cj, si, sj), si))

# ---------- F: Formeln der Tests gegen Blockraenge (Stichprobe im RS-Rahmen) ----------
data = {u: rs_data(u) for u in RS}
cnt = [0, 0, 0, 0]
idx = RS[:7]
for r in FAM:
    for i, j in combinations(idx, 2):
        si, Ci = data[i]; sj, Cj = data[j]
        Uij = U(Ci[r], Cj[r], si, sj); Vij = V(Ci[r], Cj[r], si, sj)
        for L in ALL[::max(1, len(ALL)//60)]:
            gx = [I2, Z2, neg(L)]       # x - t L
            gy = [Z2, I2, neg(L)]       # y - t L
            bx = blocks_full([gx, G(si, Ci, (r,)), G(sj, Cj, (r,))])
            by = blocks_full([gy, G(si, Ci, (r,)), G(sj, Cj, (r,))])
            ax = sub(add(Ci[r], mul(L, si)), add(Cj[r], mul(L, sj)))          # alpha_i - alpha_j
            ay = sub(mul(sub(Ci[r], L), inv(si)), mul(sub(Cj[r], L), inv(sj)))  # beta_i - beta_j
            cnt[0] += bx == (det(sub(L, Uij)) != 0)
            cnt[1] += by == (det(sub(L, Vij)) != 0)
            cnt[2] += bx == (det(ax) != 0)
            cnt[3] += by == (det(ay) != 0)
tot = 3 * 21 * len(ALL[::max(1, len(ALL)//60)])
say("F: x-Test = det(L-U)!=0:", cnt[0] == tot, "| y-Test = det(L-V)!=0:", cnt[1] == tot,
    "| alpha-Form:", cnt[2] == tot, "| beta-Form:", cnt[3] == tot, "| Faelle", tot)

# ---------- A: MR k=1,2,3 auf RS-Indizes ----------
def mr_check(ids, D, k_list, limit=None):  # vollstaendig, wenn limit None
    res = {}
    for k in k_list:
        bad = 0; n = 0
        for R in combinations(FAM, k):
            for tup in combinations(ids, k + 2):
                n += 1
                if not blocks_full([G(D[j][0], D[j][1], R) for j in tup]): bad += 1
                if limit and n >= limit: break
        res[k] = (n, bad)
    return res
def mr_stride(ids, D, k_list, step):
    res = {}
    for k in k_list:
        n = bad = 0
        for R in combinations(FAM, k):
            for t, tup in enumerate(combinations(ids, k + 2)):
                if t % step: continue
                n += 1; bad += not blocks_full([G(D[j][0], D[j][1], R) for j in tup])
        res[k] = (n, bad)
    return res
if p == 5:
    say("A: RS-Rahmen, sichtbar", len(RS), "| MR (Tupel, Verletzungen), vollstaendig:", mr_check(RS, data, (1, 2, 3)))
else:
    say("A: RS-Rahmen, sichtbar", len(RS), "| MR (Tupel, Verletzungen), jedes 97. Tupel:", mr_stride(RS, data, (1, 2, 3), 97))

def holes(o, ids, D, r, kind):
    """alle M mit det(M - W_oj)!=0 fuer j in ids\\{o}, W=U (kind x) oder V (kind y)."""
    so, Co = D[o]
    W = []
    for j in ids:
        if j == o: continue
        sj, Cj = D[j]
        W.append(U(Co[r], Cj[r], so, sj) if kind == "x" else V(Co[r], Cj[r], so, sj))
    return [Mx for Mx in ALL if all(det(sub(Mx, w)) for w in W)]

o0 = RS[0]
say("A: Loecher am Stern o im RS-Rahmen (Defizienz 3):",
    {r: (len(holes(o0, RS, data, r, "x")), len(holes(o0, RS, data, r, "y"))) for r in FAM})


# ================= B: RS-Rahmen + 48. Spalte (sigma = 1), Level 1 je Familie =================
# Direkte Pruefung aller C* in M_2(F_p): N_r mit der neuen Spalte ist genau dann eine
# Fastebene, wenn jedes Tripel {j*, i, k} (i,k in RS) unabhaengige Blockspalten hat.
o = RS[0]
pairs = list(combinations(RS, 2))
Lvl1 = {}
for r in FAM:
    Gi = {u: G(data[u][0], data[u][1], (r,)) for u in RS}
    good = []
    for Cs in ALL:
        gs = G(I2, {r: Cs}, (r,))
        if all(blocks_full([gs, Gi[i], Gi[k]]) for i, k in pairs): good.append(Cs)
    Lvl1[r] = good
say("B: Level-1-gueltige Wahlen C* fuer die Spalte sigma=1 (von", len(ALL), "):",
    {r: len(Lvl1[r]) for r in FAM})
for r in FAM:
    for Cs in Lvl1[r]:
        Fq_lin = any(Cs == M(z) for z in FQ)
        D = dict(data); D[ONE] = (I2, {r: Cs}); J = RS + [ONE]
        so, Co = D[o]
        res = []
        for kind in ("x", "y"):
            Hs = holes(o, J, D, r, kind)
            okc = [H for H in Hs if all(det(sub(H, (U if kind == "x" else V)(D[i][1][r], D[j][1][r], D[i][0], D[j][0])))
                                         for i, j in combinations([u for u in J if u != o], 2))]
            res.append(f"{kind}: {len(Hs)} Loecher, {len(okc)} Erfolg")
        say(f"B: Familie {r}: C*={Cs} F_q-linear={Fq_lin}; " + "; ".join(res))

# ================= S: Erfolgsmuster im RS-Rahmen und Scan ueber alle Anker =================
def passes(o, ids, D, r, H):
    so, Co = D[o]; Hy = add(Co[r], mul(H, so))
    oth = [u for u in ids if u != o]
    px = all(det(sub(H, U(D[i][1][r], D[j][1][r], D[i][0], D[j][0]))) for i, j in combinations(oth, 2))
    py = all(det(sub(Hy, V(D[i][1][r], D[j][1][r], D[i][0], D[j][0]))) for i, j in combinations(oth, 2))
    return px, py
from collections import Counter
pat = Counter()
for oo in RS:
    for r in FAM:
        st = tuple(sorted(passes(oo, RS, data, r, H) for H in holes(oo, RS, data, r, "x")))
        pat[(r, st)] += 1
say("S: RS-Rahmen, je Anker o die drei Loecher (x-Erfolg, y-Erfolg); Haeufigkeit ueber alle Anker:")
for k in sorted(pat): say("   ", k[0], ["".join("x" if a else "-") + ("y" if b else "-") for a, b in k[1]], pat[k])

def fail_vals(o, J0, r, cand):
    return [H for H in cand if passes(o, J0, data, r, H) == (False, False)]
n47 = 0; n46 = 0; first46 = None
for oo in RS:
    so, Co = data[oo]
    if all(len(fail_vals(oo, RS, r, holes(oo, RS, data, r, "x"))) >= 2 for r in FAM): n47 += 1
    hit = None
    for j1 in RS:
        if j1 == oo: continue
        J0 = [u for u in RS if u != j1]
        ch = {}
        for r in FAM:
            cand = holes(oo, RS, data, r, "x") + [U(Co[r], data[j1][1][r], so, data[j1][0])]
            f = fail_vals(oo, J0, r, cand)
            if len(f) < 2: break
            ch[r] = (cand, f[:2])
        else:
            hit = (j1, ch); break
    if hit:
        n46 += 1
        if first46 is None: first46 = (oo, hit)
say("S: Anker mit Modell |J0|=q-2 (nur j*=1 aussen):", n47, "von", len(RS),
    "| Anker mit Modell |J0|=q-3 (j1 und j* aussen):", n46, "von", len(RS))

# ================= G: lokales Gegenmodell G46 =================
o, (j1, ch) = first46
J = [u for u in FQ if u != ZERO]
J0 = [u for u in RS if u != j1]
outs = [j1, ONE]
D = {u: data[u] for u in J0}
so, Co = data[o]
Cout = {u: {} for u in outs}
for r in FAM:
    cand, hole2 = ch[r]
    rest = [H for H in cand if H not in hole2]
    for u, Hv in zip(outs, rest):
        Cout[u][r] = sub(Co[r], mul(Hv, sub(M(u), so)))
for u in outs: D[u] = (M(u), Cout[u])
say("G: Modell o =", o, "| aussen j1 =", j1, "und j* = 1 | |J| =", len(J), "| |J0| =", len(J0))
wit_ids = {o}
for r in FAM:
    Ws = [U(Co[r], D[j][1][r], so, D[j][0]) for j in J if j != o]
    okstar = all(det(sub(a, b)) for a, b in combinations(Ws, 2))
    hx = holes(o, J, D, r, "x"); hy = holes(o, J, D, r, "y")
    ly = sorted(add(Co[r], mul(h, so)) for h in hx) == sorted(hy)
    say(f"G: Familie {r}: Stern o vollstaendig={okstar}, Loecher x={hx}, y={hy}, (LY)={ly}")
    for kind, Hs in (("x", hx), ("y", hy)):
        for Hm in Hs:
            w = None
            for i, j in combinations([u for u in J0 if u != o], 2):
                W = (U if kind == "x" else V)(D[i][1][r], D[j][1][r], D[i][0], D[j][0])
                if det(sub(Hm, W)) == 0: w = (i, j); break
            say(f"    {kind}-Kandidat {Hm} scheitert an Kante {w} in J0")
            wit_ids |= set(w)
say("G: alle 12 Kandidaten scheitern; Zeugenmenge mit o:", len(wit_ids), "Indizes")
W0 = sorted(wit_ids)
say("G: MR auf Zeugenmenge (Tupel, Verletzungen), vollstaendig:", mr_check(W0, D, (1, 2, 3)))
# MR auf ganz J0: J0 ist Teilmenge des RS-Rahmens (Vandermonde); p=5 vollstaendig, p=7 Stichprobe
if p == 5:
    say("G: MR auf ganz J0, vollstaendig:", mr_check(J0, D, (1, 2, 3)))
else:
    res = {}
    for k in (1, 2, 3):
        n = bad = 0
        for R in combinations(FAM, k):
            for t, tup in enumerate(combinations(J0, k + 2)):
                if t % 97: continue
                n += 1; bad += not blocks_full([G(D[j][0], D[j][1], R) for j in tup])
        res[k] = (n, bad)
    say("G: MR auf J0, jedes 97. Tupel:", res)

# ================= P: was dem Modell fehlt =================
viol = {}
for r in FAM:
    v = 0
    for tup in combinations(J, 3):
        if not any(u in outs for u in tup): continue
        v += not blocks_full([G(D[j][0], D[j][1], (r,)) for j in tup])
    viol[r] = v
n3 = sum(1 for tup in combinations(J, 3) if any(u in outs for u in tup))
say("P: k=1-Tripel mit Aussenspalte:", n3, "je Familie | verletzt:", viol)
# andere Zuordnung der zwei Restwerte an j1/j*
viol2 = {}
for r in FAM:
    cand, hole2 = ch[r]; rest = [H for H in cand if H not in hole2][::-1]
    Dt = dict(D)
    for u, Hv in zip(outs, rest):
        Cu = dict(Dt[u][1]); Cu[r] = sub(Co[r], mul(Hv, sub(M(u), so))); Dt[u] = (M(u), Cu)
    viol2[r] = sum(1 for tup in combinations(J, 3) if any(u in outs for u in tup)
                   and not blocks_full([G(Dt[j][0], Dt[j][1], (r,)) for j in tup]))
say("P: dieselbe Zaehlung bei vertauschter Zuordnung der Restwerte:", viol2)
# k=2,3: Tupel mit mindestens einer Aussenspalte (p=5 vollstaendig, p=7 jedes 7. Tupel)
step = 1 if p == 5 else 7
for k in (2, 3):
    for R in combinations(FAM, k):
        n = bad = 0
        for t, tup in enumerate(combinations(J, k + 2)):
            if not any(u in outs for u in tup): continue
            n += 1
            if (n - 1) % step: continue
            bad += not blocks_full([G(D[j][0], D[j][1], R) for j in tup])
        say(f"P: k={k}, R={R}: Tupel mit Aussenspalte {n}, geprueft {(n + step - 1)//step}, verletzt {bad}")
sig = [D[j][0] for j in J] + [Z2]
say("P: S_T regulaer (sigma ∪ {0} = F_q):", len(set(sig)) == q and all(det(sub(a, b)) for a, b in combinations(sig, 2)))
say("--- Ende ---")
