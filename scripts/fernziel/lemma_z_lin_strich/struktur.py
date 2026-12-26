"""Ziel 2: Struktur der bekannten nichtlinearen OA(q^3; 3, 5, q) (GA, F_s, PF_s je Achse), Lemma R am Beispiel.

Teile:
  kontrollen  lineare Codes q = 7, 8, 9, 11, 13; additiver nicht-F_9-linearer Code; Invarianz unter Umbenennung
  cat q       alle C(a, theta_[A,B]) mit quadratischem Orthomorphismus und linearem Mate a, q = 11, 13
  gdr6        GDR-Code der Laenge 6 bei q = 11 und seine 5-spaltigen Fasern (Sonderachsen)
  cstern      C* bei q = 9, n = 5, 6, und die 5-spaltigen Fasern von C*(6)
  lemmaR      quadratische theta: Zahl der Mates = (p-3)/2, laengster Code der Form C_lang = (p+1)/2
  pfklasse    alle PF-Codes der Laenge 5 und 6 ueber F_11 in Normalform (Lemma N): Sonderachse eindeutig,
              keine GA-Faser ueber einer anderen Achse
"""
import sys, random
from itertools import product
import codes as K


def prof_str(D, q, N):
    ga, F, PF = K.profil(D, q, N)
    return f"GA={ga} F={K.fmt_axes(F)} PF={K.fmt_axes(PF)}"


def relabel(D, q, N, rng):
    perm = list(range(N)); rng.shuffle(perm)
    sig = [rng.sample(range(q), q) for _ in range(N)]
    return [tuple(sig[j][x[perm[j]]] for j in range(N)) for x in D], perm


def kontrollen():
    for q in (7, 8, 9, 11, 13):
        L = K.lin_code(q, 5)
        print(f"lin({q},5): exakt={K.is_exact_oa(L, q, 5)} {prof_str(L, q, 5)}")
    # additiv (F_3-linear): theta(z) = b z^3 (Frobenius) ueber F_9 = F_3[i]
    A, M, neg, inv = K.geo.field(9)
    frob = [M[M[z][z]][z] for z in range(9)]
    found = None
    for a in range(2, 9):
        for b in range(1, 9):
            th = [M[b][frob[z]] for z in range(9)]
            C = [(x, y, z, A[A[x][y]][z], A[A[x][M[a][y]]][th[z]]) for x in range(9) for y in range(9) for z in range(9)]
            if K.is_exact_oa(C, 9, 5):
                found = (a, b, C); break
        if found:
            break
    a, b, C = found
    print(f"additiv (F_3-linear) q=9 (x,y,z,x+y+z,x+a y+b z^3), a={a}, b={b}: exakt=True {prof_str(C, 9, 5)}")
    rng = random.Random(20261226)
    th = K.theta_AB(2, 10, 11)
    C = K.C_a_theta(3, th, 11)
    for r in range(3):
        D, perm = relabel(C, 11, 5, rng)
        ga, F, PF = K.profil(D, 11, 5)
        sp = perm.index(2)  # neue Lage der z-Achse
        print(f"Umbenennung {r}: Spalten {perm}, z jetzt Achse {sp}: GA={ga} F={K.fmt_axes(F)} PF={K.fmt_axes(PF)}")
    D, perm = relabel(K.lin_code(11, 5), 11, 5, rng)
    print(f"lin(11,5) umbenannt: {prof_str(D, 11, 5)}")


def cat(q):
    Q = K.quad_orthos(q)
    n_codes = 0; summary = {}
    for A, B, th, ms in Q:
        for a in ms:
            if a in (0, 1):
                continue
            C = K.C_a_theta(a, th, q)
            ok = K.is_exact_oa(C, q, 5)
            key = (ok,) + K.profil(C, q, 5)[0:1] + (K.fmt_axes(K.profil(C, q, 5)[1]), K.fmt_axes(K.profil(C, q, 5)[2]))
            key = key + (tuple(ga_fasern(C, q, 5)),)
            summary[key] = summary.get(key, 0) + 1
            n_codes += 1
    nm = sorted({len(ms) for _, _, _, ms in Q})
    print(f"q={q}: quadratische Orthomorphismen theta_[A,B] (A != B): {len(Q)}; Zahl der b mit theta - b bijektiv: {nm} "
          f"(davon 0 und 1, also lineare Mates a != 0, 1: {[m - 2 for m in nm]}); (p-3)/2 = {(q - 3) // 2}")
    print(f"q={q}: Codes C(a, theta): {n_codes}")
    for key, v in sorted(summary.items()):
        print(f"  exakt={key[0]} GA={key[1]} F={key[2]} PF={key[3]} GA-Fasern je Achse={list(key[4])}: {v}")


def ga_fasern(D, q, N):
    """je Achse: Zahl der GA-Fasern (von q)."""
    return [sum(K.is_ga(F, q, N - 1) for F in K.fibers(D, t).values()) for t in range(N)]


def pfklasse():
    from itertools import permutations, combinations
    p = 11
    stat = {}
    for rest in permutations(range(2, p)):
        th = (0, 1) + rest
        ms = [b for b in range(1, p) if K.is_perm([(th[z] - b * z) % p for z in range(p)], p)]
        if len(ms) < 2 or len(ms) == p - 2:   # p - 2 Mates: theta = id (linear)
            continue
        for k in (2, 3):
            for bs in combinations(ms, k):
                N = k + 3
                D = K.C_lang(list(bs), th, p)
                ok = K.is_exact_oa(D, p, N)
                ga, F, PF = K.profil(D, p, N)
                gf = ga_fasern(D, p, N)
                z = N - 3
                key = (N, ok, ga, K.fmt_axes(F), K.fmt_axes(PF), tuple(gf))
                stat[key] = stat.get(key, 0) + 1
    for key, v in sorted(stat.items()):
        print(f"Laenge {key[0]}: exakt={key[1]} GA={key[2]} F={key[3]} PF={key[4]} GA-Fasern je Achse={list(key[5])}"
              f" (z = Achse {key[0] - 3}): {v} Codes")


def fiber_table(D, q, N, label):
    """5-spaltige Fasern eines Codes der Laenge 6: je Achse t Profil-Haeufigkeiten (Achsen in alter Nummerierung)."""
    for t in range(N):
        fb = K.fibers(D, t)
        cnt = {}
        for v, F in fb.items():
            ga, Fs, PFs = K.profil(F, q, N - 1)
            old = [i for i in range(N) if i != t]
            key = (ga, '{' + ','.join(str(old[i]) for i, f in enumerate(Fs) if f) + '}',
                   '{' + ','.join(str(old[i]) for i, f in enumerate(PFs) if f) + '}')
            cnt[key] = cnt.get(key, 0) + 1
        s = '; '.join(f"{c}x GA={k[0]} F={k[1]} PF={k[2]}" for k, c in sorted(cnt.items()))
        print(f"  {label} Fasern ueber Achse {t}: {s}")


def gdr6():
    p = 11
    th = K.theta_AB(7, 8, p)
    assert th == tuple((2 * z + 5 * pow(z, 6, p)) % p for z in range(p))
    D = K.C_lang([1, 3, 4], th, p)   # (x1, x2, x3, z, sum + z, x1 + 3 x2 + 4 x3 + theta(z)), z = Achse 3
    print(f"GDR-Code Laenge 6, q=11, theta = 2z + 5z^6: exakt={K.is_exact_oa(D, p, 6)} {prof_str(D, p, 6)} GA-Fasern je Achse={ga_fasern(D, p, 6)}")
    fiber_table(D, p, 6, "GDR6")


def cstern():
    for n in (5, 6):
        C = K.cstern(n)
        print(f"C*({n}), q=9: exakt={K.is_exact_oa(C, 9, n)} {prof_str(C, 9, n)} GA-Fasern je Achse={ga_fasern(C, 9, n)}")
    fiber_table(K.cstern(6), 9, 6, "C*(6)")


def lemmaR():
    for p in (11, 13, 17, 19, 23):
        Q = K.quad_orthos(p)
        nm = sorted({len(ms) for _, _, _, ms in Q})
        print(f"p={p}: quadratische theta: {len(Q)}, |{{b : theta - b bijektiv}}| in {nm}, (p-3)/2 = {(p - 3) // 2}, "
              f"laengster Code der Form C_lang: {max(nm) + 2} = (p+1)/2 = {(p + 1) // 2}")
    for p in (11, 13):
        A, B, th, ms = K.quad_orthos(p)[0]
        bs = [b for b in ms if b != 0]
        D = K.C_lang(bs, th, p)
        N = len(bs) + 3
        print(f"p={p}: C_lang mit allen {len(bs)} Mates != 0 (A={A}, B={B}): Laenge {N}, exakt={K.is_exact_oa(D, p, N)}, "
              f"GA={K.is_ga(D, p, N)}, PF ueber z-Achse {N - 3}: {K.is_PF(D, p, N, N - 3)}")


if __name__ == "__main__":
    teil = sys.argv[1]
    if teil == 'kontrollen':
        kontrollen()
    elif teil == 'cat':
        cat(int(sys.argv[2]))
    elif teil == 'gdr6':
        gdr6()
    elif teil == 'cstern':
        cstern()
    elif teil == 'pfklasse':
        pfklasse()
    elif teil == 'lemmaR':
        lemmaR()
