#!/usr/bin/env python3
"""Symbol fusion of a strength-3 index-1 orthogonal array (standard construction).

Builds CA(N; 3, q+2, q) for odd q from an OA(Q^3; 3, k_Q, Q) with Q > q:
  * Q odd prime:  Reed-Solomon OA, columns x in F_Q (a + b x + c x^2) and the
                  column at infinity (c); k_Q = Q + 1.
  * Q = 2^h:      hyperoval OA, conic columns plus infinity (c) plus nucleus (b);
                  k_Q = Q + 2.
The first q+2 columns are kept, symbols s >= q are mapped to s - q (surjective
fusion onto {0..q-1}), duplicate rows are removed, rows are sorted.
Output: canonical array format (RULES.md section 2) on stdout or --out.
No search, no randomness.
"""
import argparse
import sys

GF2_MOD = {8: 0b1011, 16: 0b10011, 32: 0b100101, 64: 0b1000011}


def gf2_mul(a, b, Q):
    mod, r = GF2_MOD[Q], 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & Q:
            a ^= mod
    return r


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def columns(Q):
    """Return list of functions (a, b, c) -> symbol, one per OA column."""
    cols = []
    if is_prime(Q) and Q % 2 == 1:
        for x in range(Q):
            cols.append(lambda a, b, c, x=x: (a + b * x + c * x * x) % Q)
        cols.append(lambda a, b, c: c)
    elif Q in GF2_MOD:
        for x in range(Q):
            x2 = gf2_mul(x, x, Q)
            cols.append(lambda a, b, c, x=x, x2=x2: a ^ gf2_mul(b, x, Q) ^ gf2_mul(c, x2, Q))
        cols.append(lambda a, b, c: c)   # infinity
        cols.append(lambda a, b, c: b)   # nucleus
    else:
        sys.exit(f"unsupported Q={Q}")
    return cols


def build(q, Q):
    k = q + 2
    cols = columns(Q)
    if len(cols) < k:
        sys.exit(f"OA over Q={Q} has only {len(cols)} columns < {k}")
    cols = cols[:k]
    rows = set()
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                rows.add(tuple(f(a, b, c) % q if f(a, b, c) >= q else f(a, b, c) for f in cols))
    return sorted(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("Q", type=int)
    ap.add_argument("--out")
    a = ap.parse_args()
    rows = build(a.q, a.Q)
    text = "".join(" ".join(map(str, r)) + "\n" for r in rows)
    if a.out:
        with open(a.out, "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)
    print(f"q={a.q} Q={a.Q} k={a.q + 2} N={len(rows)} Delta={len(rows) - a.q ** 3}", file=sys.stderr)


if __name__ == "__main__":
    main()
