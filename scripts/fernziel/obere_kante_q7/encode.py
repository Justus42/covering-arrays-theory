#!/usr/bin/env python3
"""Obere Kante t = q-2: lokale Struktur eines hypothetischen (q+2, q^(q-2), 5)_q-Codes
als Erfuellbarkeitsproblem (Auftrag 3 aus docs/fernziel/R4_MDS_MOONSHOT_FABLE.md).

Bericht: docs/fernziel/R4_OBERE_KANTE_Q7_OPUS.md.

Modell.  c0 = 0^n ist ein Codewort.  Kodiert werden nur die Codewoerter in den
Schalen k = 5 .. R+4 um c0 (Traeger genau eine k-Menge K), je Traeger als Zeilen,
die durch ihre Werte auf den ersten k-4 Stellen von K indiziert sind.  Bedingungen
(Belege im Bericht, Abschnitt 2):
  (A0) Code-Axiome im Ball: Abstand >= 5 zwischen allen kodierten Codewoertern;
       MDS-Vollstaendigkeit (jede Verkuerzung auf die Nullen eines Traegers ist ein
       OA vom Index 1; eager fuer die Schalen 5, 6, fuer Schale 7 eine Deckungs-
       bedingung, der Rest folgt mit dem Abstand).
  (A2) Lemma T (Nr. 322) fuer die Punktierungen C^(a): an jedem Wort x mit
       d(x, c0) <= R+1 und d(x, C) in {2, 3} hat jeder Punkt im Restgraph Lambda(x)
       den Grad 0 oder 2, d. h. #Tripel durch a >= (q-3)/2 (x in X_2, Punkt
       ausserhalb des Paars) bzw. >= (q-1)/2 (x in X_3).
  (A4) Ueberdeckungsradius 3 (Folgerung T2): jedes Wort mit d(x, c0) = 4 hat ein
       Codewort im Abstand <= 3.
Radius R: Bedingungen an allen Woertern mit d(x, c0) <= R+1.  R = 1 ist die Umgebung
von c0 (die Familien R_ab), R = 2 enthaelt die X_2-Woerter der Nachbarcodewoerter.

Loesung: CaDiCaL (PySAT), Schale 5 und Radius 1 eager, sonst gegenbeispielgefuehrt
(Abstands-, Grad- und Deckungsbedingungen werden nachgeladen, sobald ein Modell sie
verletzt).  Jede nachgeladene Klausel gilt in jedem echten Code; ein UNSAT der
Teilformel ist also ein UNSAT des Ganzen.  Die Endformel wird als DIMACS geschrieben
(fuer Kissat + drat-trim).
"""
import argparse
import itertools
import json
import os
import sys
import time
from itertools import combinations, product
from math import comb

import numpy as np
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def shell_count(q, n, t, k):
    """Zahl der Codewoerter eines MDS-Codes (n, q^t, n-t+1) mit Traeger genau K, |K| = k."""
    d = n - t + 1
    if k < d:
        return 0
    return sum((-1) ** j * comb(k, j) * (q ** (k - d + 1 - j) - 1) for j in range(k - d + 1))


class Enc:
    def __init__(self, q, n, t, R, rule=True, symbreak=True, cnf_out=None, log=print, ansatz=False):
        assert n - t == 4, "nur Abstand 5"
        self.q, self.n, self.t, self.R = q, n, t, R
        self.m = q - 1
        self.SYM = tuple(range(1, q))
        self.rule = rule
        self.log = log
        self.top = 0
        self.ncl = 0
        self.sol = Solver(name='cadical195')
        self.cnf = open(cnf_out, 'w') if cnf_out else None
        self.maxk = min(n, R + 4)
        self.TRUE = self.new()
        self.add([self.TRUE])
        self.cont = {}
        self.pair5_cache = {}
        self.h_cache = {}
        self.look_cache = {}
        self.added_deg = set()
        self.added_cov = set()
        self.added_dist = set()
        t0 = time.time()
        for k in range(5, self.maxk + 1):
            if shell_count(q, n, t, k) <= 0:
                continue
            for K in combinations(range(n), k):
                self._container(K)
        self._shell5_distance()
        if symbreak:
            self._symbreak()
        if ansatz:
            self._scalar_ansatz()
        if 6 in self.shells():
            self._shell6_oa()
        if 7 in self.shells():
            self._shell7_cover()
        if rule:
            self._radius1_rule()
        self.log(f"  eager: {self.top} Variablen, {self.ncl} Klauseln, {time.time()-t0:.1f} s")

    # ---------- Grundlagen ----------
    def new(self):
        self.top += 1
        return self.top

    def add(self, cl):
        self.sol.add_clause(cl)
        self.ncl += 1
        if self.cnf:
            self.cnf.write(' '.join(map(str, cl)) + ' 0\n')

    def amo(self, lits):
        if len(lits) <= 6:
            for a, b in combinations(lits, 2):
                self.add([-a, -b])
        else:
            enc = CardEnc.atmost(lits=lits, bound=1, top_id=self.top, encoding=EncType.seqcounter)
            self.top = max(self.top, enc.nv)
            for cl in enc.clauses:
                self.add(cl)

    def exactly_one(self, lits):
        self.add(list(lits))
        self.amo(list(lits))

    def shells(self):
        return sorted({len(K) for K in self.cont})

    # ---------- Traeger ----------
    def _container(self, K):
        k = len(K)
        idx, free = K[:k - 4], K[k - 4:]
        rows = list(product(self.SYM, repeat=k - 4))
        Z, X = {}, {}
        for r in rows:
            Z[r] = self.TRUE if k == 5 else self.new()
            for p in free:
                for s in self.SYM:
                    X[(r, p, s)] = self.new()
        c = dict(k=k, idx=idx, free=free, rows=rows, Z=Z, X=X)
        self.cont[K] = c
        for r in rows:
            for p in free:
                lits = [X[(r, p, s)] for s in self.SYM]
                if k == 5:
                    self.exactly_one(lits)
                else:
                    for l in lits:
                        self.add([-l, Z[r]])
                    self.add([-Z[r]] + lits)
                    self.amo(lits)
        if k == 5:  # Lemma F (2): jede Spalte eine Permutation der q-1 Symbole
            for p in free:
                for s in self.SYM:
                    self.exactly_one([X[(r, p, s)] for r in rows])

    def val(self, K, r, p, s):
        c = self.cont[K]
        if p in c['idx']:
            return self.TRUE if r[c['idx'].index(p)] == s else -self.TRUE
        return c['X'][(r, p, s)]

    def pair5(self, S, p, s, p2, s2):
        """Exaktes Literal: Schale-5-Traeger S hat ein Codewort mit p:s und p2:s2."""
        if p > p2:
            p, s, p2, s2 = p2, s2, p, s
        key = (S, p, s, p2, s2)
        if key in self.pair5_cache:
            return self.pair5_cache[key]
        c = self.cont[S]
        X = c['X']
        if p == S[0]:
            e = X[((s,), p2, s2)]
        else:
            e = self.new()
            for r in c['rows']:
                self.add([-X[(r, p, s)], -X[(r, p2, s2)], e])
                self.add([-e, -X[(r, p, s)], X[(r, p2, s2)]])
        self.pair5_cache[key] = e
        return e

    def rowpair6(self, K, p, s, p2, s2):
        """Exakte Literale je Zeile: Zeile vorhanden und hat p:s, p2:s2 (Schale 6)."""
        c = self.cont[K]
        idx, X, Z = c['idx'], c['X'], c['Z']
        out = []
        for r in c['rows']:
            v1 = self.val(K, r, p, s)
            v2 = self.val(K, r, p2, s2)
            if v1 == -self.TRUE or v2 == -self.TRUE:
                continue
            if v1 == self.TRUE and v2 == self.TRUE:
                out.append(Z[r])
            elif v1 == self.TRUE:
                out.append(v2)
            elif v2 == self.TRUE:
                out.append(v1)
            else:
                key = (K, r, p, s, p2, s2)
                h = self.h_cache.get(key)
                if h is None:
                    h = self.new()
                    self.add([-h, v1])
                    self.add([-h, v2])
                    self.add([h, -v1, -v2])
                    self.h_cache[key] = h
                out.append(h)
        return out

    # ---------- eager Bedingungen ----------
    def _shell5_distance(self):
        n = self.n
        S5 = [K for K in self.cont if len(K) == 5]
        # |S cap S'| = 4: zwei Codewoerter teilen hoechstens einen Wert auf den 4 gemeinsamen
        # Stellen (= Packungsbedingung der Tripelsysteme, Lemma F (1)).
        for p, p2 in combinations(range(n), 2):
            rest = [x for x in range(n) if x not in (p, p2)]
            for U2 in combinations(rest, 2):
                U = set((p, p2) + U2)
                Ss = [S for S in S5 if U <= set(S)]
                if len(Ss) < 2:
                    continue
                for s in self.SYM:
                    for s2 in self.SYM:
                        self.amo([self.pair5(S, p, s, p2, s2) for S in Ss])
        # |S cap S'| = 3: nicht alle drei gemeinsamen Werte gleich.
        for Q in combinations(range(n), 3):
            Ss = [S for S in S5 if set(Q) <= set(S)]
            pairs = [(S, T) for S, T in combinations(Ss, 2) if len(set(S) & set(T)) == 3]
            if not pairs:
                continue
            q1, q2, q3 = Q
            for v in product(self.SYM, repeat=3):
                for S, T in pairs:
                    self.add([-self.pair5(S, q1, v[0], q2, v[1]), -self.pair5(S, q1, v[0], q3, v[2]),
                              -self.pair5(T, q1, v[0], q2, v[1]), -self.pair5(T, q1, v[0], q3, v[2])])

    def _symbreak(self):
        """Symbole je Stelle umbenennen (gruppenneutral): Zeile r von S0 = (0..4) hat
        ueberall den Wert r; ebenso fuer S1 = (0, n-4..n-1), falls disjunkt zu S0 bis auf 0."""
        n = self.n
        S0 = tuple(range(5))
        for r in self.cont[S0]['rows']:
            for p in S0[1:]:
                self.add([self.cont[S0]['X'][(r, p, r[0])]])
        S1 = (0,) + tuple(range(n - 4, n))
        if n >= 9 and S1 in self.cont:
            for r in self.cont[S1]['rows']:
                for p in S1[1:]:
                    self.add([self.cont[S1]['X'][(r, p, r[0])]])

    def _scalar_ansatz(self):
        """Heuristischer Ansatz (nur zum Finden von Zeugen, nie fuer UNSAT-Aussagen):
        der Ball ist invariant unter w -> lambda*w (q prim), wie in linearen Codes."""
        q = self.q
        for K, c in self.cont.items():
            for r in c['rows']:
                for lam in self.SYM[1:]:
                    r2 = tuple(lam * x % q for x in r)
                    if c['k'] > 5:
                        self.add([-c['Z'][r], c['Z'][r2]])
                    for p in c['free']:
                        for s in self.SYM:
                            self.add([-c['X'][(r, p, s)], c['X'][(r2, p, lam * s % q)]])

    def _shell6_oa(self):
        """Verkuerzung auf die n-6 Nullen eines 6-Traegers ist ein (6, q^2, 5)-Code:
        jedes Wertepaar (ungleich 0) auf zwei Stellen genau einmal."""
        for K in [K for K in self.cont if len(K) == 6]:
            for p, p2 in combinations(K, 2):
                others = [x for x in K if x not in (p, p2)]
                for s in self.SYM:
                    for s2 in self.SYM:
                        lits = [self.pair5(tuple(y for y in K if y != x), p, s, p2, s2) for x in others]
                        lits += self.rowpair6(K, p, s, p2, s2)
                        self.exactly_one(lits)

    def _shell7_cover(self):
        """Verkuerzung auf die Nullen eines 7-Traegers: jedes Wertetripel auf den
        Indexstellen wird gedeckt (mit Abstand >= 5 folgt die OA-Eigenschaft)."""
        for K in [K for K in self.cont if len(K) == 7]:
            Q = K[:3]
            rest = K[3:]
            for v in product(self.SYM, repeat=3):
                asg = tuple(zip(Q, v))
                lits = [self.cont[K]['Z'][v]]
                for x in rest:
                    K6 = tuple(y for y in K if y != x)
                    if K6 in self.cont:
                        lits.append(self.lookup(K6, asg, ()))
                for x, y in combinations(rest, 2):
                    K5 = tuple(z for z in K if z not in (x, y))
                    lits.append(self.lookup(K5, asg, ()))
                self.add(lits)

    # ---------- Nachschlagen (Richtung: Literal => Codewort existiert) ----------
    def lookup(self, K, asg, neg):
        """Literal L mit: L => K hat ein Codewort mit den Werten asg und nicht den
        Werten neg.  Pivot: k-4 Werte bestimmen das Codewort in K eindeutig (in jedem
        echten Code), daher L => OR_r P_r und L & P_r => Rest."""
        key = (K, asg, neg)
        if key in self.look_cache:
            return self.look_cache[key]
        c = self.cont[K]
        k, idx, Z = c['k'], c['idx'], c['Z']
        need = k - 4
        assert len(asg) >= need, (K, asg)
        cands = []
        for r in c['rows']:
            ok = all(r[idx.index(p)] == s for p, s in asg if p in idx) and \
                 all(r[idx.index(p)] != s for p, s in neg if p in idx)
            if ok:
                cands.append(r)
        if not cands:
            self.look_cache[key] = -self.TRUE
            return -self.TRUE
        nidx = sum(1 for p, s in asg if p in idx)
        nonidx = [(p, s) for p, s in asg if p not in idx]
        piv = nonidx[:max(0, need - nidx)]
        restp = nonidx[len(piv):]
        L = None
        P = []
        rests = []
        for r in cands:
            pl = [c['X'][(r, p, s)] for p, s in piv]
            if not pl:
                Pr = Z[r]
            elif len(pl) == 1:
                Pr = pl[0]
            else:
                Pr = self.new()
                for l in pl:
                    self.add([-Pr, l])
            rest = [c['X'][(r, p, s)] for p, s in restp] + [-c['X'][(r, p, s)] for p, s in neg if p not in idx]
            P.append(Pr)
            rests.append(rest)
        if len(cands) == 1 and P[0] == self.TRUE and not rests[0]:
            self.look_cache[key] = self.TRUE
            return self.TRUE
        L = self.new()
        self.add([-L] + P)
        for Pr, rest in zip(P, rests):
            for l in rest:
                self.add([-L, -Pr, l])
        self.look_cache[key] = L
        return L

    # ---------- Wortumgebung ----------
    def candidates(self, D0, v):
        """Alle Codewort-Muster im Abstand <= 3 von x = (D0, v):
        Liste (dist, Dset, literal)."""
        out = []
        h = len(D0)
        sD0 = set(D0)
        vd = dict(zip(D0, v))
        if h <= 3:
            out.append((h, frozenset(D0), self.TRUE))
        for K, c in self.cont.items():
            sK = set(K)
            sym = sK ^ sD0
            if len(sym) > 3:
                continue
            inter = sorted(sK & sD0)
            for mm in range(0, 4 - len(sym)):
                for M in combinations(inter, mm):
                    keep = [p for p in inter if p not in M]
                    if len(keep) < c['k'] - 4:
                        continue
                    asg = tuple((p, vd[p]) for p in keep)
                    neg = tuple((p, vd[p]) for p in M)
                    lit = self.lookup(K, asg, neg)
                    if lit == -self.TRUE:
                        continue
                    out.append((len(sym) + mm, frozenset(sym | set(M)), lit))
        return out

    def atleast_or(self, escapes, lits, bound):
        """Klausel: OR(escapes) oder mindestens bound der lits."""
        if any(e == self.TRUE for e in escapes):
            return
        esc = [e for e in escapes if e != -self.TRUE]
        L = []
        for l in lits:
            if l == self.TRUE:
                bound -= 1
            elif l != -self.TRUE:
                L.append(l)
        if bound <= 0:
            return
        if len(L) < bound:
            self.add(esc)
            return
        y = self.new()
        self.add(esc + [y])
        enc = CardEnc.atleast(lits=L, bound=bound, top_id=self.top, encoding=EncType.seqcounter)
        self.top = max(self.top, enc.nv)
        for cl in enc.clauses:
            self.add([-y] + cl)

    def deg_constraint(self, D0, v, a):
        key = (D0, v, a)
        if key in self.added_deg:
            return False
        self.added_deg.add(key)
        cands = self.candidates(D0, v)
        near1 = [l for dd, D, l in cands if dd <= 1]
        near2 = [(D, l) for dd, D, l in cands if dd == 2]
        tri = [l for dd, D, l in cands if dd == 3 and a in D]
        q = self.q
        # x in X_3: mindestens (q-1)/2 Tripel durch a
        self.atleast_or(near1 + [l for D, l in near2], tri, (q - 1) // 2)
        # x in X_2 mit Paar D, a nicht in D: mindestens (q-3)/2 Tripel durch a
        self.atleast_or(near1 + [l for D, l in near2 if a in D], tri, (q - 3) // 2)
        return True

    def cov_constraint(self, D0, v):
        key = (D0, v)
        if key in self.added_cov:
            return False
        self.added_cov.add(key)
        cands = self.candidates(D0, v)
        lits = [l for dd, D, l in cands]
        if self.TRUE in lits:
            return False
        self.add([l for l in lits if l != -self.TRUE])
        return True

    def _radius1_rule(self):
        n = self.n
        for D0 in combinations(range(n), 2):
            for v in product(self.SYM, repeat=2):
                for a in range(n):
                    if a not in D0:
                        self.deg_constraint(D0, v, a)

    def assumptions_for(self, code):
        """Annahmen, die die Primaervariablen auf einen gegebenen Code festlegen."""
        bysupp = {}
        for w in code:
            S = tuple(p for p in range(self.n) if w[p])
            bysupp.setdefault(S, []).append(w)
        A = []
        for K, c in self.cont.items():
            words = {tuple(w[p] for p in c['idx']): w for w in bysupp.get(K, [])}
            for r in c['rows']:
                w = words.get(r)
                if c['k'] > 5:
                    A.append(c['Z'][r] if w else -c['Z'][r])
                for p in c['free']:
                    for s in self.SYM:
                        A.append(c['X'][(r, p, s)] if (w and w[p] == s) else -c['X'][(r, p, s)])
        return A

    # ---------- Modell auslesen ----------
    def decode(self, model):
        mv = np.zeros(self.top + 2, dtype=bool)
        mm = np.array(model)
        mv[np.abs(mm)] = mm > 0
        cws, prov = [tuple([0] * self.n)], [None]
        for K, c in self.cont.items():
            for r in c['rows']:
                if c['k'] > 5 and not mv[c['Z'][r]]:
                    continue
                w = [0] * self.n
                for p, s in zip(c['idx'], r):
                    w[p] = s
                for p in c['free']:
                    vals = [s for s in self.SYM if mv[c['X'][(r, p, s)]]]
                    assert len(vals) == 1, (K, r, p, vals)
                    w[p] = vals[0]
                cws.append(tuple(w))
                prov.append((K, r))
        return cws, prov

    def row_lits(self, K, r, positions, w):
        """Literale, deren Konjunktion 'Zeile r von K hat w auf positions' ausdrueckt."""
        c = self.cont[K]
        lits = []
        for p in positions:
            if p in c['idx']:
                assert r[c['idx'].index(p)] == w[p]
            elif p in K:
                lits.append(c['X'][(r, p, w[p])])
        if not lits and c['k'] > 5:
            lits.append(c['Z'][r])
        return lits

    def dist_clause(self, i, j, cws, prov):
        a, b = cws[i], cws[j]
        agree = [p for p in range(self.n) if a[p] == b[p]]
        nz = [p for p in agree if a[p] != 0]
        zz = [p for p in agree if a[p] == 0]
        # 5 Uebereinstimmungen: Nullen zuerst (strukturell), dann Werte
        need = max(0, 5 - len(zz))
        best = None
        for sub in combinations(nz, need):
            la = self.row_lits(*prov[i], sub, a) if prov[i] else []
            lb = self.row_lits(*prov[j], sub, b) if prov[j] else []
            cl = sorted(set([-l for l in la + lb]))
            if best is None or len(cl) < len(best):
                best = cl
        key = tuple(best)
        if key in self.added_dist:
            return False
        self.added_dist.add(key)
        self.add(best)
        return True


# ---------- Pruefung eines Modells (in der Schleife) ----------
def analyse(q, n, R, cws, want_rule=True, limit=None):
    """Gibt (dist_pairs, deg_viol, cov_viol, stats) zurueck."""
    C = np.array(cws, dtype=np.int8)
    N = len(cws)
    # Abstand: Kollisionen der Projektionen auf 5-Mengen
    dist_pairs = set()
    for U in combinations(range(n), 5):
        seen = {}
        for i, w in enumerate(cws):
            key = tuple(w[u] for u in U)
            if key in seen:
                dist_pairs.add((seen[key], i))
            else:
                seen[key] = i
    supp = [frozenset(p for p in range(n) if w[p]) for w in cws]
    bysupp = {}
    for i, s in enumerate(supp):
        bysupp.setdefault(s, []).append(i)
    deg_viol, cov_viol = [], []
    stats = {}
    SYM = range(1, q)
    for h in range(2, R + 2):
        for D0 in combinations(range(n), h):
            sD0 = frozenset(D0)
            cidx = [i for s, L in bysupp.items() if len(s ^ sD0) <= 3 for i in L]
            if h <= 3:
                cidx.append(0)
            Cc = C[cidx]
            W = np.zeros((len(SYM) ** h, n), dtype=np.int8)
            vs = list(product(SYM, repeat=h))
            W[:, list(D0)] = np.array(vs, dtype=np.int8)
            dist = (W[:, None, :] != Cc[None, :, :]).sum(-1)
            for wi, v in enumerate(vs):
                row = dist[wi]
                close = np.nonzero(row <= 3)[0]
                if len(close) == 0:
                    cov_viol.append((D0, v))
                    stats['X4'] = stats.get('X4', 0) + 1
                    continue
                dmin = row[close].min()
                if dmin <= 1:
                    stats[f'h{h}_X{dmin}'] = stats.get(f'h{h}_X{dmin}', 0) + 1
                    continue
                x = W[wi]
                deg = [0] * n
                pairD = None
                for ci in close:
                    c = Cc[ci]
                    D = [p for p in range(n) if c[p] != x[p]]
                    if len(D) == 3:
                        for p in D:
                            deg[p] += 1
                    elif len(D) == 2:
                        pairD = D
                if dmin == 2:
                    P = [p for p in range(n) if p not in pairD]
                    need = (q - 3) // 2
                    ell = sum(1 for p in P if (q - 1) - 2 * deg[p] > 0)
                else:
                    P = list(range(n))
                    need = (q - 1) // 2
                    ell = sum(1 for p in P if (q + 1) - 2 * deg[p] > 0)
                key = f'h{h}_X{dmin}'
                stats[key] = stats.get(key, 0) + 1
                stats.setdefault(key + '_ell', {})
                stats[key + '_ell'][ell] = stats[key + '_ell'].get(ell, 0) + 1
                if want_rule:
                    for p in P:
                        if deg[p] < need:
                            deg_viol.append((D0, v, p))
    return dist_pairs, deg_viol, cov_viol, stats


def run(q, n, t, R, rule=True, cnf_out=None, witness_out=None, maxiter=10 ** 6, batch=4000,
        log=print, timelimit=3600, ansatz=False, fix_code=None):
    """fix_code: Liste von Codewoertern eines echten Codes; dann werden alle Primaer-
    variablen per Annahme darauf festgelegt (Positivkontrolle der Kodierung)."""
    t0 = time.time()
    E = Enc(q, n, t, R, rule=rule, cnf_out=cnf_out, log=log, ansatz=ansatz)
    assum = E.assumptions_for(fix_code) if fix_code is not None else []
    it = 0
    while True:
        it += 1
        ts = time.time()
        res = E.sol.solve(assumptions=assum)
        tsol = time.time() - ts
        if not res:
            log(f"  Iter {it}: UNSAT ({tsol:.1f} s); Formel {E.top} Var., {E.ncl} Kl.; gesamt {time.time()-t0:.1f} s")
            if E.cnf:
                E.cnf.close()
            return dict(result='UNSAT', iters=it, vars=E.top, clauses=E.ncl, time=time.time() - t0)
        cws, prov = E.decode(E.sol.get_model())
        dp, dv, cv, st = analyse(q, n, R, cws, want_rule=rule)
        nd = sum(E.dist_clause(i, j, cws, prov) for i, j in list(dp)[:batch])
        ng = 0
        for D0, v, a in dv[:batch]:
            ng += E.deg_constraint(D0, v, a)
        nc = sum(E.cov_constraint(D0, v) for D0, v in cv[:batch]) if rule else 0
        if not rule:
            cv = []
        log(f"  Iter {it}: SAT ({tsol:.1f} s), {len(cws)} Codew.; Verletzungen Abstand {len(dp)}, "
            f"Grad {len(dv)}, Deckung {len(cv)}; neu {nd}/{ng}/{nc}")
        if not dp and not dv and not cv:
            if witness_out:
                with open(witness_out, 'w') as f:
                    f.write(f"# q={q} n={n} t={t} R={R} rule={rule} ansatz={ansatz}\n")
                    for w in cws:
                        f.write(''.join(map(str, w)) + '\n')
            if E.cnf:
                E.cnf.close()
            return dict(result='SAT', iters=it, vars=E.top, clauses=E.ncl, time=time.time() - t0,
                        codewords=len(cws), stats=st)
        if nd + ng + nc == 0:
            raise RuntimeError("Verletzung ohne neue Klausel")
        if time.time() - t0 > timelimit:
            return dict(result='TIMEOUT', iters=it, time=time.time() - t0)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--q', type=int, default=7)
    ap.add_argument('--n', type=int)
    ap.add_argument('--t', type=int)
    ap.add_argument('--R', type=int, default=1)
    ap.add_argument('--norule', action='store_true')
    ap.add_argument('--cnf')
    ap.add_argument('--witness')
    ap.add_argument('--timelimit', type=int, default=3600)
    ap.add_argument('--ansatz', action='store_true')
    a = ap.parse_args()
    n = a.n if a.n else a.q + 2
    t = a.t if a.t else n - 4
    print(f"q={a.q} n={n} t={t} R={a.R} Regel={'aus' if a.norule else 'an'}"
          f"{' Ansatz=skalar' if a.ansatz else ''}")
    res = run(a.q, n, t, a.R, rule=not a.norule, cnf_out=a.cnf, witness_out=a.witness,
              timelimit=a.timelimit, ansatz=a.ansatz)
    print("ERGEBNIS", json.dumps(res, sort_keys=True, default=str))
