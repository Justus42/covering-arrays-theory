#!/usr/bin/env python3
"""Kernel class t=q, k=q+2: character check, coloring statistics, Fourier identity.
Run from repo root:  python3 scripts/fernziel/uebergang/kern_fourier.py
Writes docs/fernziel/uebergang/kern_fourier.txt (stdlib only; C helper kern_lines.c for line statistics)."""
import itertools, math, os, random, subprocess, sys, tempfile, time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', '..', 'docs', 'fernziel', 'uebergang', 'kern_fourier.txt')
OUT = os.path.normpath(OUT)
LOG = []
def p(s=''):
    print(s); sys.stdout.flush(); LOG.append(s)

# ---------------- groups ----------------
class Grp:
    def __init__(s, q, kind):
        s.q, s.kind = q, kind          # kind 'Z' (Z_q) or 'V' (Z2xZ2 = F4 additive, elements 0..3 bits)
        if kind == 'Z':
            s.add = lambda x, y: (x + y) % q
            s.neg = lambda x: (-x) % q
            s.mul = lambda x, y: (x * y) % q
            s.name = 'Z_%d' % q
        else:
            # F4 = F2[w]/(w^2+w+1); element = b1*w + b0 -> code 2*b1+b0; w=2, w^2=3
            def m(x, y):
                r = 0
                for i in range(2):
                    if (y >> i) & 1: r ^= x << i
                if r & 4: r ^= 7          # w^2 = w+1
                return r
            s.add = lambda x, y: x ^ y
            s.neg = lambda x: x
            s.mul = m
            s.name = 'Z2xZ2(F4)'
        s.gtype = 0 if kind == 'Z' else 1

def lin_coeffs(G, name):
    q = G.q
    if G.kind == 'Z':
        base = list(range(q))                      # 0..q-1
        L1 = base + [0]                            # (0,1,..,q-1,0)
        L2 = base[:q-1] + [0, 1]                   # (0,1,..,q-2,0,1)
        MX = [1, 0] + base[2:] + [0]               # (1,0,2,..,q-1,0): collision pair {2,q+1}
    else:
        base = [0, 1, 2, 3]                        # 0,1,w,w^2 codes 0,1,2,3 (distinct field elements)
        L1 = base + [0]
        L2 = base[:3] + [0, 1]
        MX = [1, 0, 2, 3, 0]
    return dict(LIN1=L1, LIN2=L2, MIX2=MX)[name]

def kernel_iter(q):
    """yield coordinate tuples a_1..a_q in index order (a_1 least significant)."""
    for pr in itertools.product(range(q), repeat=q):
        yield pr[::-1]

def make_coloring(G, kind, seed=None):
    q = G.q; add, neg, mul = G.add, G.neg, G.mul
    N = q ** q
    f = bytearray(N)
    def lin(a, c):
        s = 0; tot = 0
        for i in range(q):
            tot = add(tot, a[i])
            s = add(s, mul(c[i], a[i]))
        s = add(s, mul(c[q], neg(tot)))
        return s
    if kind in ('LIN1', 'LIN2'):
        c = lin_coeffs(G, kind)
        for idx, a in enumerate(kernel_iter(q)): f[idx] = lin(a, c)
    elif kind == 'QUAD':
        c = lin_coeffs(G, 'LIN1')
        for idx, a in enumerate(kernel_iter(q)):
            tot = 0
            for x in a: tot += x
            ql = (-tot) % q
            s = (sum(x * x for x in a) + ql * ql) % q
            f[idx] = (s + lin(a, c)) % q
    elif kind == 'MIX':
        c1 = lin_coeffs(G, 'LIN1'); c2 = lin_coeffs(G, 'MIX2')
        th = q // 2
        for idx, a in enumerate(kernel_iter(q)):
            f[idx] = lin(a, c1) if a[0] < th else lin(a, c2)
    elif kind == 'RAND':
        r = random.Random(seed)
        for idx in range(N): f[idx] = r.randrange(q)
    else:
        raise ValueError(kind)
    return f

# ---------------- C line statistics ----------------
BIN = None
def build():
    global BIN
    d = tempfile.mkdtemp(prefix='kl_')
    BIN = os.path.join(d, 'kern_lines')
    subprocess.check_call(['gcc', '-O2', '-std=c99', '-o', BIN, os.path.join(HERE, 'kern_lines.c')])

def line_stats(G, f):
    q = G.q
    r = subprocess.run([BIN, str(q), str(G.gtype)], input=bytes(f), stdout=subprocess.PIPE, check=True)
    d = {}
    for ln in r.stdout.decode().splitlines():
        k, *v = ln.split(); d[k] = list(map(int, v))
    J = q * (q + 1) // 2
    h = d['H']; H = [h[i*q:(i+1)*q] for i in range(J)]
    return dict(E=d['E'][0], U=d['U'][0], types=d['TYPES'], Uij=d['UIJ'], H=H)

# ---------------- Task 1 ----------------
def pairing(G, x, g):
    """exponent-level pairing of dual element x with group element g (Z_q: x*g mod q; V: bit-dot)."""
    if G.kind == 'Z': return (x * g) % G.q
    return bin(x & g).count('1') & 1          # value in Z_2 (character (-1)^that)

def task1():
    p('=== TASK 1: characters of K, collision counts m(y) ===')
    p('character of K = psi in Ghat^(q+1) mod diagonal; trivial on D_ij iff psi_i(g)psi_j(-g)=1 for all g in G (checked literally).')
    for (q, kind) in [(3, 'Z'), (4, 'Z'), (4, 'V'), (5, 'Z'), (7, 'Z')]:
        G = Grp(q, kind); t0 = time.time()
        pairs = [(i, j) for i in range(q + 1) for j in range(i + 1, q + 1)]
        hist = {}; nchar = 0; minm = None
        if q <= 5:
            # literal check of triviality on D_ij
            for psi in itertools.product(range(q), repeat=q + 1):
                if psi[q] != 0: continue                       # representative of each class mod diagonal
                nchar += 1; m = 0
                for (i, j) in pairs:
                    ok = True
                    for g in range(q):
                        # psi_i(g) * psi_j(-g) = 1 <=> pair(psi_i,g) - pair(psi_j,g) = 0 (mod order)
                        if G.kind == 'Z':
                            if (pairing(G, psi[i], g) - pairing(G, psi[j], g)) % q != 0: ok = False; break
                        else:
                            if pairing(G, psi[i], g) != pairing(G, psi[j], g): ok = False; break
                    if ok: m += 1
                hist[m] = hist.get(m, 0) + 1
            meth = 'exhaustive enumeration of all q^q characters'
        else:
            # q=7: count psi in Ghat^(q+1) by multiplicity pattern; each class mod diagonal has q reps
            meth = 'exact count over multiplicity patterns (psi_i=psi_j <=> trivial on D_ij), divided by |G|'
            def parts(n, mx):
                if n == 0: yield []; return
                for x in range(min(n, mx), 0, -1):
                    for r in parts(n - x, x): yield [x] + r
            tot = 0
            for pt in parts(q + 1, q + 1):
                if len(pt) > q: continue
                # number of psi with this multiset of block sizes
                cnt = math.factorial(q) // math.factorial(q - len(pt))     # ordered distinct values
                for s in set(pt): cnt //= math.factorial(pt.count(s))
                cnt *= math.factorial(q + 1)
                for x in pt: cnt //= math.factorial(x)
                # check: ordered choices of values for blocks counted above divides symmetric blocks properly
                m = sum(x * (x - 1) // 2 for x in pt)
                hist[m] = hist.get(m, 0) + cnt // q
                tot += cnt
            nchar = tot // q
            assert tot == q ** (q + 1), (tot, q ** (q + 1))
        minm = min(hist)
        p('q=%d G=%s: |chars|=%d (= q^q = %d) [%s]; min m(y)=%d; every character trivial on >=1 D_ij: %s'
          % (q, G.name, nchar, q ** q, meth, minm, 'YES' if minm >= 1 and nchar == q ** q else 'NO'))
        p('   histogram m(y): count   ' + ', '.join('m=%d: %d' % (m, hist[m]) for m in sorted(hist)))
        print('   (time %.2fs)' % (time.time() - t0), file=sys.stderr)

# ---------------- Task 2 ----------------
def ceil_div(a, b): return -(-a // b)

def task2():
    p(); p('=== TASK 2: colorings, line statistics ===')
    p('Definitions: Emin=(q-1)q^q/2 ; Umin=(q-1)q^(q-1); J=C(q+1,2); bound=max(ceil(U/J), max U_ij, M_f).')
    p('LIN1 c=(0,1,..,q-1,0); LIN2 c=(0,1,..,q-2,0,1); for Z2xZ2 the group is F4 (additive), c in F4 codes 0,1,w=2,w^2=3: LIN1=(0,1,w,w2,0), LIN2=(0,1,w,0,1),')
    p('   f = sum_{i=1..q+1} c_i*a_i (field/ring product), a_{q+1}=-sum; colors = element codes.')
    p('QUAD (q odd prime): f = sum_{i=1..q+1} a_i^2 + LIN1(a) mod q (a_{q+1} included).')
    p('MIX: f = LIN1(a) if a_1 < floor(q/2) else sum c\'_i a_i with c\'=(1,0,2,..,q-1,0) (collision pair {2,q+1} instead of {1,q+1}); F4: c\'=(1,0,w,w2,0).')
    p('RAND: random.Random(seed).randrange(q) per kernel index (index = sum a_t q^t, t=0..q-1); seeds 1..5 (q=7: 1..2).')
    rows = []; allok = True
    cases = [(3, 'Z'), (4, 'Z'), (4, 'V'), (5, 'Z'), (7, 'Z')]
    p()
    hdr = '%-6s %-11s %9s %9s %7s %7s %7s %7s %7s %7s %6s %6s | %s | %s | %s' % (
        'col', 'G', 'E', 'U', 'E/Emin', 'U/Umin', 'U/J', 'minUij', 'maxUij', 'M_f', 'bound', 'ceilUJ', 'E>=Emin', 'U>=2E/q', 'lines bij/const/other')
    for (q, kind) in cases:
        G = Grp(q, kind); J = q * (q + 1) // 2; N = q ** q
        Emin = Fraction((q - 1) * N, 2); Umin = (q - 1) * q ** (q - 1)
        kinds = ['LIN1', 'LIN2'] + (['QUAD'] if (kind == 'Z' and q in (3, 5, 7)) else []) + ['MIX'] + ['RAND']
        p('--- q=%d G=%s |K|=%d J=%d lines/dir=%d Emin=%s Umin=%d ---' % (q, G.name, N, J, q ** (q - 1), Emin, Umin))
        p(hdr)
        for ck in kinds:
            seeds = [None]
            if ck == 'RAND': seeds = list(range(1, 6)) if q < 7 else [1, 2]
            for sd in seeds:
                t0 = time.time()
                f = make_coloring(G, ck, sd)
                st = line_stats(G, f)
                E, U, Uij, H = st['E'], st['U'], st['Uij'], st['H']
                Mf = sum(max(H[d][c] for d in range(J)) for c in range(q))
                ceilUJ = ceil_div(U, J); bound = max(ceilUJ, max(Uij), Mf)
                okE = Fraction(E) >= Emin; okU = (U * q >= 2 * E) and (U >= Umin)
                assert sum(Uij) == U and sum(st['types']) == J * q ** (q - 1)
                allok &= okE and okU
                label = ck if sd is None else '%s%d' % (ck, sd)
                p('%-6s %-11s %9d %9d %7.4f %7.4f %7.3f %7d %7d %7d %6d %6d | %-7s | %-7s | %d/%d/%d'
                  % (label, G.name, E, U, float(Fraction(E) / Emin), U / Umin, U / J, min(Uij), max(Uij), Mf, bound, ceilUJ,
                     'yes' if okE else 'NO', 'yes' if okU else 'NO', *st['types']))
                rows.append((label, G.name, q, float(Fraction(E) / Emin), U / Umin, U / J, max(Uij), Mf, bound, okE and okU))
                print('       time %.1fs' % (time.time() - t0), file=sys.stderr)
    p(); p('ALL inequalities (E>=Emin, U>=2E/q, U>=Umin) held in task 2: %s' % allok)
    return rows, allok

# ---------------- Task 3 ----------------
def vadd(v, w): return [x + y for x, y in zip(v, w)]
def vshift(v, s, q):
    s %= q
    if s == 0: return v
    return v[-s:] + v[:-s]            # element e -> e+s
def absq(v, q):
    """v * conj(v) in Z[x]/(x^q-1): w[e1-e2] += v[e1]v[e2]"""
    w = [0] * q
    for e1 in range(q):
        if v[e1] == 0: continue
        for e2 in range(q):
            if v[e2]: w[(e1 - e2) % q] += v[e1] * v[e2]
    return w
def real(v, q):
    return sum(v[s] * math.cos(2 * math.pi * s / q) for s in range(q))
def const_mod(v):   # equality in Z[zeta_q] (q prime) of v with 0  <=> v is a constant vector
    return all(x == v[0] for x in v)

def line_points(q):
    """for each direction, list of lines (lists of idx), Z_q."""
    st = [q ** t for t in range(q)]
    N = q ** q; res = []
    for i in range(q + 1):
        for j in range(i + 1, q + 1):
            L = []
            for idx in range(N):
                if (idx // st[i]) % q: continue
                pts = []
                for g in range(q):
                    pidx = idx + g * st[i]
                    if j < q:
                        aj = (idx // st[j]) % q
                        pidx += (((aj - g) % q) - aj) * st[j]
                    pts.append(pidx)
                L.append(pts)
            res.append(L)
    return res

def task3():
    p(); p('=== TASK 3: Fourier identity (exact arithmetic in Z[x]/(x^q-1), equality tested in Z[zeta_q] i.e. modulo constant vectors) ===')
    p('hat g_k(y) = sum_a g_k(a) conj(chi_y(a)), chi_y(a)=w^{sum_{i<=q} y_i a_i} (representative psi_{q+1}=0), g_k=w^{k f}; m(y)=#{i<j: psi_i=psi_j}.')
    allok = True
    for q in (3, 5):
        G = Grp(q, 'Z'); N = q ** q; J = q * (q + 1) // 2
        Emin = (q - 1) * N // 2
        lp = line_points(q)
        ys = list(itertools.product(range(q), repeat=q))      # y with y_1 slowest; we need index order -> map below
        # index of y in the transform array uses the same layout as a: idx = sum y_t q^t
        mvec = [0] * N
        for idx in range(N):
            psi = [(idx // q ** t) % q for t in range(q)] + [0]
            mvec[idx] = sum(1 for i in range(q + 1) for j in range(i + 1, q + 1) if psi[i] == psi[j])
        for ck, sd in [('LIN1', None), ('QUAD', None), ('RAND', 1)]:
            t0 = time.time()
            f = make_coloring(G, ck, sd)
            E = line_stats(G, f)['E']
            label = ck if sd is None else '%s%d' % (ck, sd)
            p('--- q=%d %s : E=%d Emin=%d (E-Emin=%d) ---' % (q, label, E, Emin, E - Emin))
            mass = [0.0] * N
            sumRHSreal = 0.0
            for k in range(1, q):
                # exact separable DFT
                zero = [0] * q
                arr = []
                for idx in range(N):
                    v = [0] * q; v[(k * f[idx]) % q] = 1; arr.append(v)
                for t in range(q):
                    stt = q ** t; new = [None] * N
                    for base in range(N):
                        if (base // stt) % q: continue
                        col = [arr[base + a * stt] for a in range(q)]
                        for y in range(q):
                            acc = [0] * q
                            for a in range(q):
                                acc = vadd(acc, vshift(col[a], -y * a, q))
                            new[base + y * stt] = acc
                    arr = new
                ab = [absq(v, q) for v in arr]
                par = [0] * q
                for w in ab: par = vadd(par, w)
                par[0] -= N * N
                parseval_ok = const_mod(par)
                lhs = [0] * q
                for idx in range(N):
                    if mvec[idx]: lhs = vadd(lhs, [mvec[idx] * x for x in ab[idx]])
                rhs = [0] * q
                for d in range(J):
                    for pts in lp[d]:
                        S = [0] * q
                        for pidx in pts: S[(k * f[pidx]) % q] += 1
                        rhs = vadd(rhs, absq(S, q))
                rhs = [x * (N // q) for x in rhs]
                diff = vadd(lhs, [-x for x in rhs])
                ident_ok = const_mod(diff)
                lr, rr = real(lhs, q), real(rhs, q)
                sumRHSreal += rr
                for idx in range(N): mass[idx] += real(ab[idx], q)
                p('  k=%d: sum_y|g^|^2 == |K|^2 : %s (real %.6f vs %d) ; sum_y m|g^|^2 == (|K|/q) sum_L|S_L|^2 : %s (real %.6f vs %.6f)'
                  % (k, 'OK' if parseval_ok else 'FAIL', real(par, q) + N * N, N * N, 'OK' if ident_ok else 'FAIL', lr, rr))
                allok &= parseval_ok and ident_ok
            tot_k = sumRHSreal
            p('  sum_k RHS = %.6f ; 2|K|E = %d ; match: %s' % (tot_k, 2 * N * E, abs(tot_k - 2 * N * E) < 1e-6 * max(1, 2 * N * E)))
            # spectral mass by m
            byM = {}
            for idx in range(N):
                m = mvec[idx]; c, s_ = byM.get(m, (0, 0.0)); byM[m] = (c + 1, s_ + mass[idx])
            tm = sum(s_ for c, s_ in byM.values())
            p('  total spectral mass sum_k sum_y |g^_k|^2 = %.4f (Parseval predicts (q-1)|K|^2 = %d)' % (tm, (q - 1) * N * N))
            for m in sorted(byM):
                c, s_ = byM[m]
                p('    m(y)=%d : #y=%5d  mass=%16.4f  fraction=%.6f' % (m, c, s_, s_ / tm))
            deficit = sum((m - 1) * s_ for m, (c, s_) in byM.items())
            p('  sum_y (m(y)-1) mass(y) = %.4f ; predicted 2|K|(E-Emin) = %d' % (deficit, 2 * N * (E - Emin)))
            mass_m1 = byM.get(1, (0, 0.0))[1] / tm
            p('  equality E==Emin: %s ; all mass on m=1: %s (fraction %.6f)' % (E == Emin, mass_m1 > 1 - 1e-9, mass_m1))
            print('  (time %.1fs)' % (time.time() - t0), file=sys.stderr)
    p(); p('Fourier identities all exact-OK: %s' % allok)
    return allok

def main():
    T0 = time.time()
    p('# command: python3 scripts/fernziel/uebergang/kern_fourier.py   (from repo root; deterministic, seeds fixed)')
    p('# host python %s' % sys.version.split()[0])
    build()
    t = time.time(); task1(); t1 = time.time() - t
    t = time.time(); rows, ok2 = task2(); t2 = time.time() - t
    t = time.time(); ok3 = task3(); t3 = time.time() - t
    p(); p('=== SUMMARY TABLE (task 2) ===')
    p('%-6s %-11s %2s %8s %8s %8s %8s %6s %6s %s' % ('col', 'G', 'q', 'E/Emin', 'U/Umin', 'U/J', 'maxUij', 'M_f', 'bound', 'ineq'))
    for (lb, gn, q, er, ur, uj, mu, mf, bd, ok) in rows:
        p('%-6s %-11s %2d %8.4f %8.4f %8.3f %8d %6d %6d %s' % (lb, gn, q, er, ur, uj, mu, mf, bd, 'ok' if ok else 'FAIL'))
    p('All task-2 inequalities held: %s ; all task-3 identities held: %s' % (ok2, ok3))
    print('# runtimes: task1 %.1fs task2 %.1fs task3 %.1fs total %.1fs' % (t1, t2, t3, time.time() - T0), file=sys.stderr)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w') as fh: fh.write('\n'.join(LOG) + '\n')

if __name__ == '__main__':
    main()
