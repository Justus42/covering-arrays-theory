#!/usr/bin/env python3
"""Loesen und exakt zertifizieren.

Stufen:
  2pt  Variablen y1, y_d (Paare). Bedingungen: M >= 0 (mit Rand; Delsarte/Krawtchouk),
       Sherali-Adams fuer Paare, Flaechenbedingungen ersten Grades
       E[g] >= 0, E[x_u g] >= 0, E[(1-x_u) g] >= 0.
  3pt  zusaetzlich Tripel-Variablen, M1 = E[x_0 x x^T] >= 0, M2 = E[(1-x_0) x x^T] >= 0 (Rand),
       MF = E[g_F (1,x)(1,x)^T] >= 0, Sherali-Adams fuer Tripel, Flaechenbedingungen
       zweiten Grades E[x_u x_v g] >= 0 usw.

Ziele: lin (|C|), sq (|C|^2), cube (|C|^3) minimieren; fixN: |C| = N und |C|^2 = N^2
fest, |C|^3 minimieren (N unmoeglich, wenn das Minimum > N^3).

Zertifikat: (lambda >= 0, mu, Z_j = L_j L_j^T) rational aus der numerischen Dualloesung;
Residuum r = c - A^T lambda - E^T mu - sum adj(Z_j) exakt. Fuer jedes echte Array gilt
0 <= y_T <= y1, also r^T y >= -R y1 mit R = sum max(0, -r_i) (Komponente y1 selbst exakt).
Damit:  c^T y >= D + mu^T e - R*y1,  D = lambda^T b - sum <F_j0, Z_j>.
"""
import argparse
import json
import math
import sys
import time
from fractions import Fraction

import numpy as np
import scipy.sparse as sp
import cvxpy as cp

from math import comb

from sdp3_core import (all_keys, face_linear, family_blocks, objectives, orbit_sizes,
                       sa_constraints)


def build(n, q, level):
    if level == '2pt':
        keys = [('1',)] + [('2', d) for d in range(1, n + 1)]
        fams = ['M']
    else:
        keys = all_keys(n, q)
        fams = ['M', 'M1', 'M2', 'MF']
    kset = set(keys)
    blocks = []
    for fam in fams:
        blocks += family_blocks(n, q, fam)
    lin = sa_constraints(n, q, keys)
    for f, lab in face_linear(n, q):
        if all(k == () or k in kset for k in f):
            lin.append((f, lab))
    # Duplikate entfernen
    seen = set()
    lin2 = []
    for f, lab in lin:
        sig = tuple(sorted((str(k), v) for k, v in f.items()))
        if sig in seen or not any(k != () for k in f):
            continue
        seen.add(sig)
        lin2.append((f, lab))
    return keys, blocks, lin2


TOL = {}


def pow2(x):
    return Fraction(2) ** int(round(math.log2(x))) if x > 0 else Fraction(1)


class Problem:
    def __init__(self, n, q, level):
        self.n, self.q, self.level = n, q, level
        t0 = time.time()
        self.keys, self.blocks, self.lin = build(n, q, level)
        self.build_time = time.time() - t0
        self.idx = {k: i for i, k in enumerate(self.keys)}
        self.m = len(self.keys)
        rho = Fraction(1, q * q)
        size = {'1': 1, '2': 2, '3': 3}
        self.s = [rho ** size[k[0]] for k in self.keys]           # y_k = s_k z_k
        yref = {k: float(self.s[i]) for i, k in enumerate(self.keys)}
        yref[()] = 1.0
        # Blockskalierung (Zweierpotenzen, exakt)
        self.bscale = []
        for lab, forms in self.blocks:
            sc = []
            for i in range(len(forms)):
                d = sum(abs(v) * yref[k] for k, v in forms[i][i].items())
                sc.append(1 / pow2(math.sqrt(d)) if d > 0 else Fraction(1))
            self.bscale.append(sc)
        self.lscale = []
        for f, lab in self.lin:
            mx = max(abs(v * yref[k]) for k, v in f.items())
            self.lscale.append(1 / pow2(mx))
        self.objs = objectives(n, q)

    # -------- numerisch
    def form_vec(self, f, scale=1):
        row = np.zeros(self.m)
        c = 0.0
        for k, v in f.items():
            if k == ():
                c += float(v * scale)
            else:
                i = self.idx[k]
                row[i] += float(v * self.s[i] * scale)
        return row, c

    def solve(self, obj, N=None, solver='CLARABEL', verbose=False):
        z = cp.Variable(self.m)
        farkas = obj == 'farkas'
        t = cp.Variable() if farkas else 0
        cons = [t >= -1] if farkas else []
        # linear
        rows, cs = [], []
        for (f, lab), sc in zip(self.lin, self.lscale):
            r, c = self.form_vec(f, sc)
            rows.append(r)
            cs.append(c)
        A = sp.csr_matrix(np.array(rows))
        lincon = A @ z + np.array(cs) + t >= 0
        cons.append(lincon)
        psd = []
        for (lab, forms), sc in zip(self.blocks, self.bscale):
            s = len(forms)
            Ab = np.zeros((s * s, self.m))
            cb = np.zeros(s * s)
            for a in range(s):
                for b in range(s):
                    r, c = self.form_vec(forms[a][b], sc[a] * sc[b])
                    Ab[a * s + b] = r
                    cb[a * s + b] = c
            X = cp.reshape(sp.csr_matrix(Ab) @ z + cb, (s, s), order='C')
            con = ((X + X.T) / 2 + t * np.eye(s) if farkas else (X + X.T) / 2) >> 0
            psd.append(con)
            cons.append(con)
        eqs = []
        if obj in ('fixN', 'farkas'):
            eql = (('lin', N), ('sq', N * N)) + ((('cube', N ** 3),) if farkas else ())
            for nm, val in eql:
                r, _ = self.form_vec(self.objs[nm])
                sc = 1.0 / val
                con = (r * sc) @ z == val * sc
                eqs.append((nm, con, sc))
                cons.append(con)
            cvec, _ = self.form_vec(self.objs['cube'])
        else:
            cvec, _ = self.form_vec(self.objs[obj])
        if farkas:
            cscale = 1.0
            prob = cp.Problem(cp.Minimize(t), cons)
        else:
            cscale = 1.0 / np.max(np.abs(cvec))
            prob = cp.Problem(cp.Minimize((cvec * cscale) @ z), cons)
        t0 = time.time()
        try:
            kw = dict(TOL) if solver == 'CLARABEL' else {}
            prob.solve(solver=solver, verbose=verbose, **kw)
        except cp.error.SolverError as e:
            return {'status': 'solver_error', 'msg': str(e)[:200], 'time': time.time() - t0}
        res = {'status': prob.status, 'time': time.time() - t0}
        if prob.status not in ('optimal', 'optimal_inaccurate'):
            return res
        res['value'] = prob.value / cscale
        res['z'] = z.value
        res['lam'] = np.maximum(lincon.dual_value, 0)
        res['Z'] = [c.dual_value for c in psd]
        res['eqs'] = eqs
        res['cscale'] = cscale
        return res

    # -------- exakt
    def certify(self, res, obj, N=None, mode_eps=0.0):
        """Exakte Schranke aus der Dualloesung. Gibt (D, mu1, mu2, R) in y-Einheiten:
        c^T y >= D + mu1*N + mu2*N^2 - R*y1 fuer jedes echte Array (mu = 0 ausser fixN)."""
        m = self.m
        # c in y-Einheiten
        cname = {'fixN': 'cube', 'farkas': None}.get(obj, obj)
        c = [Fraction(0)] * m
        if cname:
            for k, v in self.objs[cname].items():
                c[self.idx[k]] += v
        resid = list(c)               # wird zu r = c - A^T lam - adj Z - E^T mu
        D = Fraction(0)
        # linear: Zeile (in y): sc * f(y) >= 0  ->  beitrag lam * sc * f
        lam = res['lam']
        rec_lam, rec_L = [], []          # rationale Zertifikatsdaten (fuer pruefe_zertifikat.py)
        icsc = 1 / Fraction(float(res['cscale']))   # Duale gehoeren zum skalierten Ziel
        for li, ((f, lab), sc, lv) in enumerate(zip(self.lin, self.lscale, lam)):
            if lv <= 0:
                continue
            L = Fraction(float(lv)) * sc * icsc
            rec_lam.append((li, L))
            for k, v in f.items():
                if k == ():
                    D -= L * v           # f(y) = lin + const >= 0  =>  lin >= -const
                else:
                    resid[self.idx[k]] -= L * v
        # PSD: <Z, S F(y) S> >= 0
        for (lab, forms), sc, Zf in zip(self.blocks, self.bscale, res['Z']):
            Zs = (Zf + Zf.T) / 2
            w, V = np.linalg.eigh(Zs)
            w = np.maximum(w, 0)
            Lm = V * np.sqrt(w)
            s = len(forms)
            Lq = [[Fraction(float(Lm[a, b])) for b in range(s)] for a in range(s)]
            rec_L.append([[x * sc[a] for x in Lq[a]] for a in range(s)])   # S L, Gewicht 1/cscale extra
            Zq = [[sum(Lq[a][t] * Lq[b][t] for t in range(s)) for b in range(s)] for a in range(s)]
            for a in range(s):
                for b in range(s):
                    wab = Zq[a][b] * sc[a] * sc[b] * icsc
                    if wab == 0:
                        continue
                    for k, v in forms[a][b].items():
                        if k == ():
                            D -= wab * v
                        else:
                            resid[self.idx[k]] -= wab * v
        eqn = {'fixN': ['lin', 'sq'], 'farkas': ['lin', 'sq', 'cube']}.get(obj, [])
        mu = [Fraction(0)] * 3
        if eqn:
            # mu per kleinste Quadrate auf dem Gleitkomma-Residuum (jede Wahl ist gueltig)
            rr = []
            for nm in eqn:
                v_ = [Fraction(0)] * m
                for k, v in self.objs[nm].items():
                    v_[self.idx[k]] += v
                rr.append(v_)
            sv = np.array([float(x) for x in self.s])
            Bm = np.array([[float(rr[e][i]) * sv[i] for e in range(len(eqn))] for i in range(m)])
            rv = np.array([float(resid[i]) * sv[i] for i in range(m)])
            sol, *_ = np.linalg.lstsq(Bm, rv, rcond=None)
            for e in range(len(eqn)):
                mu[e] = Fraction(float(sol[e]))
                for i in range(m):
                    resid[i] -= mu[e] * rr[e][i]
        i1 = self.idx[('1',)]
        neg = {}
        for i in range(m):
            if i != i1 and resid[i] < 0:
                neg[self.keys[i]] = -resid[i]
        # r^T y >= resid[i1]*y1 - sum_{neg} |r_i| y_i,  0 <= y_i <= ub_i(Nmax), siehe penalty()
        return {'D': D, 'mu1': mu[0], 'mu2': mu[1], 'mu3': mu[2], 'coef_y1': resid[i1], 'neg': neg,
                'raw': {'lam': rec_lam, 'SL': rec_L, 'icsc': icsc, 'mu': mu[:len(eqn)], 'eqn': eqn},
                'maxres': max(abs(float(x) * float(sv_)) for x, sv_ in zip(resid, self.s))}

    def penalty(self, cert, Nmax):
        """Obere Schranke fuer sum |r_i| y_i bei jedem echten Array mit N <= Nmax Zeilen:
        y_T = #(Mengen der Bahn in C)/|Bahn| <= C(Nmax,|T|)/|Bahn|, und y_T <= y1 <= Nmax/q^n."""
        if not hasattr(self, 'osize'):
            self.osize = orbit_sizes(self.n, self.q)
        pen = Fraction(0)
        for k, r in cert['neg'].items():
            t = {'1': 1, '2': 2, '3': 3}[k[0]]
            pen += r * min(Fraction(comb(Nmax, t), self.osize[k]), Fraction(Nmax, self.q ** self.n))
        return pen


def bound_from_cert(P, cert, obj, start):
    """Groesstes B <= start, fuer das das Zertifikat jedes N in [q^{n-2}, B-1] ausschliesst:
    N^p < D + c1 N/q^n - pen(B-1)  (p = 1, 2, 3 fuer lin, sq, cube). Dann gilt CAN >= B."""
    qn = P.q ** P.n
    lo = qn // P.q ** 2
    p = {'lin': 1, 'sq': 2, 'cube': 3}[obj]
    D, c1 = cert['D'], cert['coef_y1']
    # f(N) = D + c1 N/q^n - N^p ist auf [lo, oo) fallend, falls c1/q^n <= p lo^(p-1) (exakt geprueft);
    # dann genuegt die Pruefung bei N = B-1 (pen(B-1) ist konstant in N).
    mono = c1 <= p * Fraction(lo) ** (p - 1) * qn
    B = start
    while B > lo:
        pen = P.penalty(cert, B - 1)
        Ns = [B - 1] if mono else range(lo, B)
        if all(Fraction(N) ** p < D + c1 * Fraction(N, qn) - pen for N in Ns):
            return B
        B -= 1
    return lo


def farkas_excludes(P, cert, N):
    """Exakt: schliesst das Farkas-Zertifikat N Zeilen aus?
    Fuer jedes echte Array mit N Zeilen gilt 0 >= D + mu.(N,N^2,N^3) + c1 N/q^n - pen(N)."""
    qn = P.q ** P.n
    val = (cert['D'] + cert['mu1'] * N + cert['mu2'] * N * N + cert['mu3'] * N ** 3
           + cert['coef_y1'] * Fraction(N, qn) - P.penalty(cert, N))
    return val > 0, val


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--q', type=int, required=True)
    ap.add_argument('--n', type=int, required=True)
    ap.add_argument('--level', default='3pt', choices=['2pt', '3pt'])
    ap.add_argument('--obj', default='cube', choices=['lin', 'sq', 'cube', 'fixN', 'farkas'])
    ap.add_argument('--N', type=int)
    ap.add_argument('--solver', default='CLARABEL')
    a = ap.parse_args()
    P = Problem(a.n, a.q, a.level)
    res = P.solve(a.obj, a.N, a.solver)
    out = {'q': a.q, 'n': a.n, 'level': a.level, 'obj': a.obj, 'N': a.N, 'status': res['status'],
           'time': round(res['time'], 2), 'vars': P.m, 'blocks': len(P.blocks), 'lin': len(P.lin)}
    if 'value' in res:
        out['value'] = res['value']
        cert = P.certify(res, a.obj, a.N)
        out['maxres'] = cert['maxres']
        if a.obj in ('lin', 'sq', 'cube'):
            p = {'lin': 1, 'sq': 2, 'cube': 3}[a.obj]
            out['num_root'] = res['value'] ** (1 / p)
            out['cert_bound'] = bound_from_cert(P, cert, a.obj, math.ceil(out['num_root'] - 1e-6))
        if a.obj == 'farkas':
            ok, val = farkas_excludes(P, cert, a.N)
            out['excluded'] = ok
    print(json.dumps(out))


if __name__ == '__main__':
    main()

