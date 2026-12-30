"""Orientierung bei p = 13, 17: konstruierte delta=2-Schichten (sichere Flaeche + 2 Punkte).

Fuer jede Spalte c werden alle projektiven Formen u in H_c durchlaufen und die Profile
n_t(u) = mu({u = t}) mit mu = 1_W - 1_{q1} - 1_{q2} (Satz Z2: z_i = q_i) bestimmt.
Ausgegeben: Lemma T (n_t = 0 mod p), Phi(u) = sum_t t n_t/p mod p (Defekt l_c != 0 genau dann,
wenn Phi auf H_c nicht verschwindet), tau_c, Kostenverteilung und die Radon-Identitaet
D(x) = sum_u (nu_{u(x)}(u) - 1) = p m_c(x) - 1 an Stichproben. Nur Standardbibliothek.
"""
import random
from itertools import product

SEED = 20261230


def kvec(a, p):
    return (1, a % p, a*a % p, a**3 % p)


def dot(u, w, p):
    return (u[0]*w[0] + u[1]*w[1] + u[2]*w[2] + u[3]*w[3]) % p


def add(x, y, p):
    return tuple((a + b) % p for a, b in zip(x, y))


def smul(s, x, p):
    return tuple(s*a % p for a in x)


def nullspace(rows, p, n=4):
    M = [list(r) for r in rows]
    piv, r = [], 0
    for c in range(n):
        i0 = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if i0 is None:
            continue
        M[r], M[i0] = M[i0], M[r]
        iv = pow(M[r][c], p - 2, p)
        M[r] = [x*iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f*y) % p for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    out = []
    for fc in [c for c in range(n) if c not in piv]:
        v = [0]*n
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-M[i][fc]) % p
        out.append(tuple(v))
    return out


def nonsquare(p):
    return next(d for d in range(2, p) if pow(d, (p - 1)//2, p) == p - 1)


def layer(p, V, rng):
    K = [kvec(a, p) for a in range(p)]
    x0 = tuple(rng.randrange(p) for _ in range(4))
    flat = {add(x0, add(smul(s, V[0], p), smul(t, V[1], p), p), p) for s in range(p) for t in range(p)}
    bad = {add(f, smul(s, k, p), p) for f in flat for k in K for s in range(p)}
    adm = [q for q in product(range(p), repeat=4) if q not in bad]
    while True:
        q1, q2 = rng.sample(adm, 2)
        d = add(q1, smul(p - 1, q2, p), p)
        if all(any((d[i]*k[j] - d[j]*k[i]) % p for i in range(4) for j in range(4)) for k in K):
            return list(flat) + [q1, q2], q1, q2


def column_report(p, W, q1, q2, c, rng):
    kc = kvec(c, p)
    B = nullspace([kc], p)
    forms = []
    for t in product(range(p), repeat=3):
        nz = [x for x in t if x]
        if nz and nz[0] == 1:
            forms.append(tuple(sum(t[i]*B[i][j] for i in range(3)) % p for j in range(4)))
    assert len(forms) == p*p + p + 1
    prof = {}
    costs = {}
    defect = 0
    for u in forms:
        n = [0]*p
        for w in W:
            n[dot(u, w, p)] += 1
        n[dot(u, q1, p)] -= 1
        n[dot(u, q2, p)] -= 1
        assert all(x % p == 0 for x in n), "Lemma T verletzt"
        nu = [x//p for x in n]
        prof[u] = nu
        if sum(t*nu[t] for t in range(p)) % p:
            defect += 1
        cst = sum((x - 1)**2 for x in nu)
        costs[cst] = costs.get(cst, 0) + 1
    # tau_c: Spaltengeraden durch q_i mit W-Punkt (hier q_i in W, also 2)
    def colkey(x):
        return add(x, smul((-x[0]) % p, kc, p), p)
    Wk = {colkey(w) for w in W}
    tau = sum(1 for q in (q1, q2) if colkey(q) in Wk)
    # Radon-Identitaet an Stichproben
    m = {}
    for w in W:
        m[colkey(w)] = m.get(colkey(w), 0) + 1
    for q in (q1, q2):
        m[colkey(q)] = m.get(colkey(q), 0) - 1
    xs = [q1, q2] + rng.sample(W, 3) + [tuple(rng.randrange(p) for _ in range(4)) for _ in range(3)]
    for x in xs:
        D = sum(prof[u][dot(u, x, p)] - 1 for u in forms)
        assert D == p*m.get(colkey(x), 0) - 1
    summ2 = sum(v*v for v in m.values())
    assert sum(k*v for k, v in costs.items()) == summ2 - p
    return defect, tau, costs


def run(p, rng):
    Dn = nonsquare(p)
    for name, V in (("T_inf", [(0, 0, 1, 0), (0, 0, 0, 1)]), ("imag. Sehne", [(1, 0, Dn, 0), (0, 1, 0, Dn)])):
        W, q1, q2 = layer(p, V, rng)
        dcols, taus, cdist = 0, set(), {}
        for c in range(p):
            defect, tau, costs = column_report(p, W, q1, q2, c, rng)
            dcols += defect > 0
            taus.add(tau)
            for k, v in costs.items():
                cdist[k] = cdist.get(k, 0) + v
        print(f"p={p} {name:11s}: Lemma T ok in allen {p} Spalten; Defektspalten (Phi != 0 auf H_c): {dcols}; "
              f"tau_c in {sorted(taus)}; Kosten (Summe ueber Spalten) {dict(sorted(cdist.items()))}; "
              f"Radon-Identitaet ok")


if __name__ == "__main__":
    rng = random.Random(SEED)
    for p in (13, 17):
        run(p, rng)
