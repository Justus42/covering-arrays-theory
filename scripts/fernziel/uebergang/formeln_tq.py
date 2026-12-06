#!/usr/bin/env python3
"""Exakte Erwartungswerte der r=2-Rangkonstruktion bei t=q (q=s+1, n=q+2) und
Vergleichsschranken (B2, KF, SAT).  Nur Python-stdlib, exakte Fractions.

Aufruf:  python3 scripts/fernziel/uebergang/formeln_tq.py > docs/fernziel/uebergang/formeln_tq.txt
"""
import sys
from fractions import Fraction as F
from math import comb, ceil, floor

CMD = "python3 scripts/fernziel/uebergang/formeln_tq.py > docs/fernziel/uebergang/formeln_tq.txt"


def fmt(x, nd=6):
    """Exakte Dezimaldarstellung mit nd Nachkommastellen (gerundet half-up auf |x|)."""
    x = F(x)
    neg = x < 0
    x = abs(x)
    sc = 10 ** nd
    v = (x.numerator * sc * 2 + x.denominator) // (2 * x.denominator)
    ip, fp = divmod(v, sc)
    return ("-" if neg else "") + f"{ip}.{fp:0{nd}d}"


def is_prime(p):
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


def is_prime_power(x):
    for p in range(2, x + 1):
        if is_prime(p):
            y = x
            while y % p == 0:
                y //= p
            if y == 1:
                return True
            if x % p == 0:
                return False
    return False


def pi(s, m):
    """P(m Zufallsvektoren in K^(m+1) linear unabhaengig) = prod_{h=2}^{m+1} (1 - s^-h)."""
    r = F(1)
    for h in range(2, m + 2):
        r *= 1 - F(1, s ** h)
    return r


def expect(s, n):
    q = s + 1
    J = comb(n, 2)
    p = pi(s, n)
    EN = q ** n * (1 - p)
    EV = q ** n * p
    ET = EV * F(n, s)
    EC = EV * F(J, s * s)
    Eopen = EV * J * (n - 2) * (1 - F(1, s)) / (s * s)
    Ed = EN - q ** (n - 2)
    EL = q * J * Ed - EC
    return dict(EN=EN, EV=EV, ET=ET, EC=EC, Eopen=Eopen, Ed=Ed, EL=EL)


def holes(s, m):
    q = s + 1
    p = pi(s, m)
    EH = q ** m * p * (1 - F(1, s)) ** m
    Ee = q ** m * (1 - p) - q ** (m - 2)
    return EH, Ee


def b2(q):
    """Kleinstes x>=0 mit q*[t x + (qJ'-u sigma) y - J' rho(y)(sigma-rho(y))] >= q^t sigma (u-q), t=q."""
    t = q
    u = t + 1
    sig = q - 1
    Jp = comb(u, 2)
    rhs = q ** t * sig * (u - q)

    def lhs(x):
        y = x // q
        r = y % sig
        return q * (t * x + (q * Jp - u * sig) * y - Jp * r * (sig - r))

    lo, hi = 0, 1
    while lhs(hi) < rhs:
        hi *= 2
    if lhs(lo) >= rhs:
        return 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if lhs(mid) >= rhs:
            hi = mid
        else:
            lo = mid
    # Monotonie-Stichprobe um das Ergebnis
    for x in range(max(0, hi - 3 * q), hi + 3 * q):
        assert lhs(x + 1) > lhs(x), ("nicht streng monoton", q, x)
    return hi


def main():
    out = []
    P = out.append
    P(CMD)
    P("")
    P("formeln_tq: exakte Erwartungswerte (Fractions) der r=2-Rangkonstruktion, q=s+1, t=q, n=q+2, Dim=n+1.")
    P("pi_n = prod_{h=2}^{n+1}(1-s^-h);  E[N]=q^n(1-pi_n); E[C]=q^n pi_n J/s^2; E[open]=q^n pi_n J(n-2)(1-1/s)/s^2;")
    P("E[d]=E[N]-q^(n-2); E[L]=qJ E[d]-E[C];  rho*=E[H]/E[e] fuer m=q+1 (E[H]=q^m pi_m (1-1/s)^m, E[e]=q^m(1-pi_m)-q^(m-2)).")
    P("x1=(q^q-q^(q-1))/(q+rho*/q);  B2: kleinstes x mit q[t x+(qJ'-u sig)y-J' rho(y)(sig-rho(y))] >= q^t sig (u-q), t=q,u=q+1,sig=q-1,J'=C(u,2),y=floor(x/q),rho(y)=y mod sig.")
    P("KF=ceil((q-1)q^(q-1)/C(q+1,2));  SAT=ceil((q-1)q^q/(q+1)^2);  rank_upper=floor(E[N])-q^q (= floor(E[d]) bei n=q+2).")
    P("Vergleich: 1/(3e) = " + fmt(1 / (3 * F(271828182845904523536, 10 ** 20))) + ",  3e = " + fmt(3 * F(271828182845904523536, 10 ** 20)))
    P("")
    P("B2-Gegenprobe (Referenzwerte q=4 -> 22, q=5 -> 170, q=7 -> 25095):")
    for q, ref in ((4, 22), (5, 170), (7, 25095)):
        v = b2(q)
        P(f"  q={q}: B2 = {v}  (Referenz {ref}) {'OK' if v == ref else 'ABWEICHUNG'}")
        assert v == ref
    P("")
    hdr = ("s", "q", "E[d]/q^(q-1)", "Eopen/EL", "(Eopen/EL)/q", "rho*/q^3", "x1/q^(q-2)",
           "xB2", "xB2/q^(q-2)", "KF/q^(q-2)", "SAT/q^(q-1)", "rankup/q^(q-1)")
    P("Tabelle 1 (n=q+2, t=q):")
    P(" ".join(f"{h:>16}" for h in hdr))
    detail = []
    for s in range(2, 129):
        if not is_prime_power(s):
            continue
        q = s + 1
        n = q + 2
        E = expect(s, n)
        assert E["Ed"] == E["EN"] - q ** q
        ratio = E["Eopen"] / E["EL"]
        EH, Ee = holes(s, q + 1)
        rho = EH / Ee
        x1 = F(q ** q - q ** (q - 1)) / (q + rho / q)
        xb = b2(q)
        J1 = comb(q + 1, 2)
        KF = -(-((q - 1) * q ** (q - 1)) // J1)
        SAT = -(-((q - 1) * q ** q) // ((q + 1) ** 2))
        EN = E["EN"]
        rankup = EN.numerator // EN.denominator - q ** q
        row = (s, q, fmt(E["Ed"] / q ** (q - 1)), fmt(ratio), fmt(ratio / q), fmt(rho / q ** 3),
               fmt(x1 / q ** (q - 2)), xb if q <= 10 else "-", fmt(F(xb, q ** (q - 2))),
               fmt(F(KF, q ** (q - 2))), fmt(F(SAT, q ** (q - 1))), fmt(F(rankup, q ** (q - 1))))
        P(" ".join(f"{str(c):>16}" for c in row))
        if q <= 10:
            detail.append((s, q, E, rho, x1, xb, KF, SAT, rankup))
    P("(xB2 absolut nur fuer q<=10 gezeigt; Verhaeltnisse fuer alle.)")
    P("")
    P("Absolutwerte fuer q<=10 (gerundet auf 6 Stellen):")
    for s, q, E, rho, x1, xb, KF, SAT, rankup in detail:
        P(f"  s={s} q={q}: E[N]={fmt(E['EN'])} E[d]={fmt(E['Ed'])} E[V]={fmt(E['EV'])} E[Ttot]={fmt(E['ET'])} "
          f"E[C]={fmt(E['EC'])} E[open]={fmt(E['Eopen'])} E[L]={fmt(E['EL'])} rho*={fmt(rho)} x1={fmt(x1)} "
          f"xB2={xb} KF={KF} SAT={SAT} rank_upper={rankup}")
    P("")
    P("Tabelle 2: (E[open]/E[L]) / ((n-2)/2) fuer allgemeines n:")
    P(f"{'s':>4} {'q':>4} {'n=q+2':>12} {'n=2q':>12} {'n=4q':>12}")
    for s in (2, 3, 4, 5, 7, 8, 16, 32):
        q = s + 1
        cells = []
        for n in (q + 2, 2 * q, 4 * q):
            E = expect(s, n)
            cells.append(fmt(E["Eopen"] / E["EL"] / F(n - 2, 2)))
        P(f"{s:>4} {q:>4} " + " ".join(f"{c:>12}" for c in cells))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
