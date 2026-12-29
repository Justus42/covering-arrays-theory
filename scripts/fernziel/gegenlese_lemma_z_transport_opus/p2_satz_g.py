"""P2: Satz G numerisch. p=11, zwei Eingaben + zwei Ausgaben (4 Achsen) und p=7, drei Eingaben.
P affin in lambda (= Identitaet), P' affin in mu, mu_i = affine Abbildung mit wenigen
vertauschten Symbolen. Exakt: eps (Graphabstand), Sigma Delta ueber alle Achsen. Pruefe
Sigma Delta <= 18 eps fuer eps <= 1/100 und D_all <= 100 eps immer."""
import itertools, random

def best_affine(mu, p):
    best = None
    for a in range(1, p):
        cnt = [0] * p
        for x in range(p):
            cnt[(mu[x] - a * x) % p] += 1
        b = max(range(p), key=cnt.__getitem__)
        if best is None or p - cnt[b] < best[0]:
            best = (p - cnt[b], a, b)
    return best

def delta(mu, p):
    return best_affine(mu, p)[0] / p

def inv(perm):
    r = [0] * len(perm)
    for i, v in enumerate(perm):
        r[v] = i
    return r

def run(p, nin, trials, rng, swaps):
    worst_ratio_small = 0.0
    worst_ratio_all = 0.0
    cnt_small = 0
    for _ in range(trials):
        # Koeffizienten: P: out_k = sum c[k][i] x_i ; alle c != 0, Spalten paarweise unabh. genuegt hier nicht noetig
        c = [[rng.randint(1, p - 1) for _ in range(nin)] for _ in range(2)]
        mus = []
        for _ in range(nin + 2):
            a, b = rng.randint(1, p - 1), rng.randint(0, p - 1)
            m = [(a * x + b) % p for x in range(p)]
            for _ in range(rng.choice(swaps)):
                i, j = rng.sample(range(p), 2)
                m[i], m[j] = m[j], m[i]
            mus.append(m)
        # P' : mu_out_k(y_k) = sum c'[k][i] mu_i(x_i) + d_k  (P' affin in mu)
        cp = [[rng.randint(1, p - 1) for _ in range(nin)] for _ in range(2)]
        # damit eps klein bleibt: cp so waehlen, dass P' ~ P: setze cp = c * (Skalen der mu)
        # wir verwenden einfach cp aus der linearen Naeherung
        lin = [best_affine(m, p)[1:] for m in mus]
        for k in range(2):
            ao, bo = lin[nin + k]
            for i in range(nin):
                ai, bi = lin[i]
                cp[k][i] = ao * c[k][i] * pow(ai, -1, p) % p
        dk = []
        for k in range(2):
            ao, bo = lin[nin + k]
            s = bo
            for i in range(nin):
                ai, bi = lin[i]
                s -= cp[k][i] * bi
            dk.append(s % p)
        mo_inv = [inv(mus[nin]), inv(mus[nin + 1])]
        diff = 0
        tot = 0
        for x in itertools.product(range(p), repeat=nin):
            P = tuple(sum(c[k][i] * x[i] for i in range(nin)) % p for k in range(2))
            Pp = tuple(mo_inv[k][(sum(cp[k][i] * mus[i][x[i]] for i in range(nin)) + dk[k]) % p] for k in range(2))
            tot += 1
            if P != Pp:
                diff += 1
        eps = diff / tot
        sd = sum(delta(m, p) for m in mus)
        if eps == 0:
            continue
        worst_ratio_all = max(worst_ratio_all, min(1.0, sd) / eps)
        if eps <= 0.01:
            cnt_small += 1
            worst_ratio_small = max(worst_ratio_small, sd / eps)
    return cnt_small, worst_ratio_small, worst_ratio_all

rng = random.Random(352353)
for p, nin, trials, swaps in [(11, 2, 150, [0, 0, 1, 1, 2, 3]), (7, 3, 150, [0, 0, 1, 1, 2, 3]), (13, 2, 80, [0, 0, 1, 1, 2, 3]), (257, 2, 30, [0, 0, 0, 0, 1])]:
    cs, ws, wa = run(p, nin, trials, rng, swaps)
    print("P2 p=%d Eingaben=%d: Faelle eps<=1/100: %d, max SumDelta/eps dort = %.3f (<=18); max D_all/eps gesamt = %.3f (<=100)" % (p, nin, cs, ws, wa))
