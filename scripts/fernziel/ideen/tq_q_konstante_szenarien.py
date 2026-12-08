"""Nachrechnung Satz Q (Fable, 08.12.2026) und Szenarien fuer die Auftraege M und N (09.12.2026).

kappa_q(u) = theta/(c_b + theta), theta = (2 - 84u)/(1 + 2u); c_b = Faktor in Q2 Fall b (Fable: 6).
a(Q) = Int_{delta_Q}^{u_max} kappa - 0,012/Q - e(Q);  c = (1 - 1/Q)/(1/3 - a/6 + 3/Q).
Hinweis: Hier wird ab delta_Q exakt integriert statt mit -delta/4 abgeschaetzt (Fable);
die Werte liegen daher in der 4. Nachkommastelle minimal ueber Fables Tabelle.
Reines Python, Simpson mit 20000 Teilintervallen.
"""
import math

def kappa(u, cb):
    th = (2 - 84 * u) / (1 + 2 * u)
    return th / (cb + th)

def simpson(f, a, b, n=20000):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3

def const(Q, cb, upper, delta, ehat):
    if delta >= upper:
        return float("nan")
    a = simpson(lambda u: kappa(u, cb), delta, upper) - 0.012 / Q - ehat
    return (1 - 1 / Q) / (1 / 3 - a / 6 + 3 / Q)

print("I(6) Simpson:", simpson(lambda u: kappa(u, 6), 0, 0.01),
      " geschlossen:", 7 / 600 - 11 / 108 * math.log(100 / 91))
print("\nA) Fehlerterme wie D (delta = 20/sqrt q + 300/q, e = 10/floor(sqrt q) + 250/q), u_max = 1/100")
for cb in (6, 4):
    row = []
    for Q in (1e8, 1e9, 1e10, 1e12):
        d = 20 / math.sqrt(Q) + 300 / Q
        e = 10 / math.floor(math.sqrt(Q)) + 250 / Q
        row.append(f"{Q:.0e}: {const(Q, cb, 0.01, d, e):.6f}")
    I = simpson(lambda u: kappa(u, cb), 0, 0.01)
    print(f"  Faktor {cb}:", "; ".join(row), f"; q->inf: {1/(1/3 - I/6):.6f}")
print("\nB) Szenarien fuer ein neues Stabilitaetslemma (delta = A/sqrt q bzw. A/q, e = halb so gross)")
for cb in (6, 4):
    for upper in (0.01, 1 / 42):
        for A, sq, lab in ((20, True, "20/sqrt q (wie D)"), (2, True, "2/sqrt q"), (300, False, "300/q")):
            row = []
            for Q in (1e4, 1e5, 1e6, 1e8):
                f = (lambda x: x / math.sqrt(Q)) if sq else (lambda x: x / Q)
                row.append(f"{const(Q, cb, upper, f(A), f(A) / 2):.4f}")
            print(f"  Faktor {cb}, u_max={upper:.4f}, Fehler {lab:18s} q=1e4,1e5,1e6,1e8:", row)
print("\nC) c > 3 verlangt a/2 > 10/Q, also Q > 20/a; mit a <= Int_0^{1/42} kappa:")
for cb in (6, 4):
    a = simpson(lambda u: kappa(u, cb), 0, 1 / 42)
    print(f"  Faktor {cb}: a <= {a:.6f}, also q > {20 / a:.0f} noetig")
