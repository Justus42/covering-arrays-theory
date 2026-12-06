"""Shared helpers for the rank-array checks (rang_*.py).

Convention exactly as rank_array in docs/fernziel/R2_LOCH_DATEN.md section 7:
  rng = random.Random(seed); T = [(u_i, v_i)] with entries rng.randrange(s), length D
  images[i][j] = u_i XOR j*v_i (j < s), images[i][s] = v_i.
Exact integer arithmetic only.
"""
import hashlib
import os
import random
import subprocess
import tempfile
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
POLY = {2: 3, 4: 7, 8: 11, 16: 19}   # GF(2) (value as in R2_LOCH_DATEN), z^2+z+1, z^3+z+1, z^4+z+1


def gmul(a, b, s):
    v = 0
    while b:
        if b & 1:
            v ^= a
        b >>= 1
        a <<= 1
        if a & s:
            a ^= POLY[s]
    return v


def params(q):
    s = q - 1
    return s, q + 2, q - 1, q + 4      # s, k, t, D


def make_T(q, seed):
    s, k, t, D = params(q)
    rng = random.Random(seed)
    return [([rng.randrange(s) for _ in range(D)], [rng.randrange(s) for _ in range(D)]) for _ in range(k)]


def images(q, T):
    s = q - 1
    return [[tuple(a ^ gmul(j, b, s) for a, b in zip(u, v)) for j in range(s)] + [tuple(v)] for u, v in T]


def matrix_sha(T):
    return hashlib.sha256(repr(T).encode()).hexdigest()


def core_binary():
    src = os.path.join(HERE, 'rang_core.c')
    data = open(src, 'rb').read()
    tag = hashlib.sha256(data).hexdigest()[:16]
    exe = os.path.join(tempfile.gettempdir(), f'rang_core_{tag}')
    if not os.path.exists(exe):
        tmp = f'{exe}.{os.getpid()}.tmp'
        subprocess.run(['gcc', '-O2', '-std=c99', '-Wall', '-o', tmp, src], check=True)
        os.replace(tmp, exe)
    return exe


def core_input(mode, q, T):
    lines = [f'{mode} {q}']
    for u, v in T:
        lines.append(' '.join(map(str, u)) + ' ' + ' '.join(map(str, v)))
    return lines


def run_core(mode, q, T, extra_lines=(), text=True):
    inp = '\n'.join(core_input(mode, q, T) + list(extra_lines)) + '\n'
    r = subprocess.run([core_binary()], input=inp.encode(), stdout=subprocess.PIPE, check=True)
    return r.stdout.decode() if text else r.stdout


def EH(q):
    s = q - 1
    p = Fraction(1)
    for i in range(2, q + 5):
        p *= 1 - Fraction(1, s ** i)
    return Fraction(q) ** (q + 1) * (1 - Fraction(1, s)) ** (s + 2) * p


def EN(q):
    s = q - 1
    p = Fraction(1)
    for h in range(3, q + 5):
        p *= 1 - Fraction(1, s ** h)
    return Fraction(q) ** (q + 2) * (1 - p)


def classify(triples):
    """Class of a cell from its rows restricted to S (list of 3-tuples)."""
    m = len(triples)
    if m == 1:
        return 'single'
    if m == 0:
        return 'EMPTY'
    pairs = [(a, b) for i, a in enumerate(triples) for b in triples[i + 1:]]
    if all(all(x != y for x, y in zip(a, b)) for a, b in pairs):
        return 'perm3'
    for keep in ((0, 1), (0, 2), (1, 2)):
        if len({tuple(r[j] for j in keep) for r in triples}) == 1:
            return 'line'
    for j in range(3):
        if len({r[j] for r in triples}) == 1:
            others = [o for o in range(3) if o != j]
            if all(all(a[o] != b[o] for o in others) for a, b in pairs):
                return 'plane-perm'
    return 'other'


CLASSES = ['single', 'perm3', 'line', 'plane-perm', 'other']


def dec(fr, sig=6):
    """Decimal string of a Fraction, exactly rounded (half-even) to `sig` significant digits."""
    fr = Fraction(fr)
    if fr == 0:
        return '0'
    neg = fr < 0
    num, den = abs(fr.numerator), fr.denominator

    def ge(a):                      # fr >= 10^a ?
        return num * 10 ** max(-a, 0) >= den * 10 ** max(a, 0)
    e = int((num.bit_length() - den.bit_length()) * 0.30103)
    while not ge(e):
        e -= 1
    while ge(e + 1):
        e += 1
    sh = sig - 1 - e
    a, b = num * 10 ** max(sh, 0), den * 10 ** max(-sh, 0)
    M, r = divmod(a, b)
    if 2 * r > b or (2 * r == b and M % 2):
        M += 1
    if M == 10 ** sig:
        M //= 10
        e += 1
    d = str(M)
    if abs(e) >= 5:
        out = f'{d[0]}.{d[1:]}e{e:+d}'
    elif e >= sig - 1:
        out = d + '0' * (e - sig + 1)
    elif e >= 0:
        out = d[:e + 1] + '.' + d[e + 1:]
    else:
        out = '0.' + '0' * (-e - 1) + d
    return ('-' if neg else '') + out
