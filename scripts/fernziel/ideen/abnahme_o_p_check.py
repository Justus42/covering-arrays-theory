"""Abnahme O (Kombination M+N) und P (Gegenlese N) -- eigener Pruefcode, Claude 09.12.2026.

1. O: a(Q) = (I - H A)/(1 + alpha A) - e mit theta_N, delta = 16/Q, e = 12/Q, U = 1/27,
   H = 4/(Q-1) + (6 + 2/(1-U))/Q; I, A per Simpson (float, 200000 Teilintervalle).
   Werte bei 4592, 10^4, 10^5, 10^6, Grenze; Schwellen c > 3 und c >= 3,01 (grob, exakt).
2. P: die drei Blockkonstruktionen aus der Gegenlese nach ihrem Bauplan neu erzeugt und mit
   meinem eigenen Pruefer (check_M, check_N1, check_D4p aus abnahme_m_n_check.py) geprueft.
"""
import io, math, os, random, runpy, contextlib

here = os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()):
    lib = runpy.run_path(os.path.join(here, "abnahme_m_n_check.py"))
analyse, check_M, check_N1, check_D4p = lib["analyse"], lib["check_M"], lib["check_N1"], lib["check_D4p"]

U = 1 / 27
th = lambda u: 27 / 2 - 81 * u / 2 - 23 / (2 * (1 - u))

def simpson(fn, a, b, n=200000):
    h = (b - a) / n; t = fn(a) + fn(b)
    for i in range(1, n): t += (4 if i % 2 else 2) * fn(a + i * h)
    return t * h / 3

def a_O(Q):
    if Q is None: dl = e = H = 0.0; al = 1.0
    else:
        dl, e, al = 16 / Q, 12 / Q, Q / (Q - 1)
        H = 4 / (Q - 1) + (6 + 2 / (1 - U)) / Q
    A = simpson(lambda u: 1 / (4 + th(u)), dl, U)
    I = (U - dl) - 4 * A                     # I = Int theta/(4+theta) = L - 4A
    I2 = simpson(lambda u: th(u) / (4 + th(u)), dl, U)
    assert abs(I - I2) < 1e-13
    return (I - H * A) / (1 + al * A) - e

def cg(a, Q): return (1 - 1 / Q) / (1 / 3 - a / 6 + 3 / Q)
def ce(a, Q): return (1 - 1 / Q) / ((1 / 3 - a / 6) * (1 + 3 / Q + 2 / Q ** 2) + (Q + 1) / Q ** 3)
tr = lambda x, n=9: math.floor(x * 10 ** n) / 10 ** n

print("== O: Konstanten ==")
for Q in (4592, 10 ** 4, 10 ** 5, 10 ** 6):
    a = a_O(Q); print(Q, "a", tr(a, 12), "grob", tr(cg(a, Q)), "exakt", tr(ce(a, Q)))
ainf = a_O(None); print("Grenze", tr(1 / (1 / 3 - ainf / 6)))

def first(pred, lo=4592, hi=10 ** 6):
    assert pred(hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(mid): hi = mid
        else: lo = mid + 1
    return lo
for name, c in (("grob", cg), ("exakt", ce)):
    for target in (3.0, 3.01):
        Qs = first(lambda Q: c(a_O(Q), Q) >= target + (1e-15 if target == 3.0 else 0))
        print(f"Schwelle {name} c {'>' if target == 3 else '>='} {target}: {Qs}  "
              f"(Q-1: {c(a_O(Qs-1), Qs-1) if Qs > 4592 else float('nan'):.12f}, Q: {c(a_O(Qs), Qs):.12f})")
# Nebenfrage 3: Faktor-6-Bedingung schneidet nichts ab, falls alpha*U/3 + H < 2 theta(U)/(6+theta(U))
Q = 4592; print("Kappung:", Q / (Q - 1) * U / 3 + 4 / (Q - 1) + (6 + 2 / (1 - U)) / Q, "<", 2 * th(U) / (6 + th(U)))

print("\n== P: Blockkonstruktionen, eigener Pruefer ==")
rng = random.Random(972026)
for q, L, d, mode in [(4592, 14, 9, 0), (5003, 23, 0, 1), (6007, 26, 21, 2)]:
    z = list(range(L, q)); p = list(range(1, q - d)); n = len(z)
    assert len(p) >= n
    z1 = z[:]; z2 = z[:]; rng.shuffle(z1); rng.shuffle(z2)
    z1 += [z1[(i * 7) % n] for i in range(len(p) - n)]
    z2 += [z2[(i * 11) % n] for i in range(len(p) - n)]
    S = {(0, 0, i) for i in range(L)}
    S.update((i, 0, zz) for i, zz in zip(p, z1))
    S.update((0, i, zz) for i, zz in zip(p, z2))
    tail = list(range(q - d, q)); tail2 = tail[::-1]
    if mode == 2:
        S.update((i, r + 1, (r * 19 + L) % q) for r, i in enumerate(tail))
        S.update((r + 1, i, (r * 23 + L) % q) for r, i in enumerate(tail2))
    else:
        S.update((i, j, (r * 19 + L) % q) for r, (i, j) in enumerate(zip(tail, tail2)))
    dd = analyse(q, S)
    check_M(dd)
    if q // 2 <= dd["k"] <= 13 * q // 4: check_N1(dd, min(q, dd["k"] + 1))
    res = check_D4p(dd)
    print("Block", mode, "q", q, "k", dd["k"], "T", dd["T"], "rho", float(dd["rho"]), "-> (rest, str, zh, nzh)", res[1:])
print("alle Pruefungen bestanden")
