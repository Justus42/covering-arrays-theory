"""Aufbau des symmetrisierten Grad-4-Programms (Lasserre-Stufe 2) in A_q.

Variablen x_p (p in H), x = 1_W.  Momente y_u = L(prod_{p in S} x_p), u = G-Bahn der
(Multi-)Menge S, |S| <= 4, G = Translationen x (S_(q+1) x F_q^* x Gal).  y(leer) = 1.

Bausteine (jeder Eintrag ist eine Linearform in y, gesammelt als (Zeile, Bahncode, Koeffizient)):
  PSD 'mom f'  : Momentmatrix Grad <= 2, Fourier-zerlegt nach Translationen, ein Block je
                 Formenbahn f.  Zeilen: leer (nur f = 0), Punkt (0), Paare (0, z), z in Zrows
                 (reell zusaetzlich (0, 0)).  M_f[R, R'] = sum_t chi_f(t) y(R + (t + R')) (f = 0: / n),
                 M_0[leer, R] = y(R), M_0[leer, leer] = 1.
  PSD 'lok ...': Lokalisierung (Zeilen leer + alle Punkte) von
                 g = sum_{s in l0} x_s - 1 >= 0 (l0 = F_q (e_0 - e_q)); reell auch h = q - sum_{l0} x >= 0;
                 'box': x_0 >= 0 und 1 - x_0 >= 0.
  PSD 'norm f' : reell (P+): Lokalisierung von sum_p (x_p - 1/q)^2 - S(delta) >= 0, Fourier-zerlegt
                 (Zeilen leer, Punkt).
  EQ           : L((sum_p x_p - N) x^S) = 0 fuer alle |S| <= 3, N = A + delta.
  LP (>= 0)    : Produkte paralleler Geradenbedingungen (g g', reell auch g h', h g', h h').
"""
import time

import numpy as np
import scipy.sparse as sp

from g4core import Lage


def form_reps(L):
    q, F = L.q, L.F
    maps = []
    for mp in F.lin_maps():
        for b in range(q):
            maps.append(F.add[mp, b])
    seen, reps, sizes = {}, [], []
    for fi in range(L.n):
        full = list(L.P[fi][:q]) + [0]
        cnt = np.bincount(full, minlength=q)
        key = min(tuple(cnt[np.argsort(g)]) for g in maps)
        if key not in seen:
            seen[key] = len(reps)
            reps.append(np.array(full))
            sizes.append(0)
        sizes[seen[key]] += 1
    return reps, sizes


def form_values(L, f):
    F = L.F
    out = np.zeros(L.n, dtype=np.int64)
    for i in range(L.q + 1):
        out = F.add[out, F.mul[f[i], L.P[:, i]]]
    return out


def pair_classes(L, maxw=None):
    seen = np.zeros(L.n, dtype=bool)
    out = []
    w = (L.P != 0).sum(axis=1)
    for z in range(1, L.n):
        if seen[z]:
            continue
        seen[z] = seen[L.pneg[z]] = True
        if maxw is None or w[z] <= maxw:
            out.append(z)
    return out


def tuples_union(parts, shape):
    """Verbindet Offsetlisten zu (..., 4)-Tupeln; parts: Liste von Arrays (broadcastbar auf shape)."""
    T = np.full(shape + (4,), -1, dtype=np.int32)
    for j, a in enumerate(parts):
        T[..., j] = np.broadcast_to(a, shape)
    return T


class Bau:
    """Sammelt Linearformen; am Ende werden Codes auf Bahn-IDs abgebildet."""

    def __init__(self, L, binary):
        self.L, self.binary = L, binary
        self.items = []   # (art, name, dim, rows, codes, coefs, extra)
        self.reps = {}

    def codes(self, T):
        T = np.asarray(T)
        c = self.L.canon(T, self.binary)
        cf = np.asarray(c).ravel()
        u, i = np.unique(cf, return_index=True)
        Tf = T.reshape(-1, 4)
        for cc, ii in zip(u.tolist(), i.tolist()):
            if cc not in self.reps:
                self.reps[cc] = Tf[ii].copy()
        return c

    def add(self, art, name, dim, rows, codes, coefs, extra=None):
        self.items.append((art, name, dim, np.asarray(rows, dtype=np.int64).ravel(),
                           np.asarray(codes, dtype=np.uint64).ravel(), np.asarray(coefs).ravel(), extra))

    def finish(self):
        for it in self.items:
            assert it[4].dtype == np.uint64
            bad = [c for c in np.unique(it[4]).tolist() if c not in self.reps and c != 0]
            assert not bad, (it[1], bad[:3])
        # Gleichungen mit Bahnen, die sonst nirgends vorkommen, sind wirkungslos (freie Variable): weglassen
        used = np.unique(np.concatenate([it[4] for it in self.items if it[0] != "eq"] +
                                        [np.array([0], dtype=np.uint64)]))
        keep, self.dropped_eq = [], 0
        for it in self.items:
            if it[0] == "eq" and not np.all(np.isin(it[4], used)):
                self.dropped_eq += 1
                continue
            keep.append(it)
        self.items = keep
        allc = np.concatenate([it[4] for it in self.items] + [np.array([0], dtype=np.uint64)])
        self.ucodes = np.unique(allc)
        self.U = len(self.ucodes)
        out = []
        for art, name, dim, rows, codes, coefs, extra in self.items:
            ids = np.searchsorted(self.ucodes, codes)
            assert np.all(self.ucodes[ids] == codes)
            nrow = dim * dim if art == "psd" else dim
            M = sp.coo_matrix((coefs, (rows, ids)), shape=(nrow, self.U)).tocsr()
            M.sum_duplicates()
            out.append((art, name, dim, M, extra))
        return out


class Modell:
    def __init__(self, q, mode="bin", delta=0, maxw=None, log=print, norm_eq=False, lokw=None, loksym=False):
        """mode: 'bin' (R), 'real' (P+), 'box' (P+ mit 0 <= x <= 1)."""
        self.q, self.mode = q, mode
        self.binary = mode == "bin"
        L = self.L = Lage(q)
        n = self.n = L.n
        self.N = L.A + delta
        t0 = time.time()
        B = Bau(L, self.binary)
        self.Z = Z = pair_classes(L, maxw)
        rows = [(0,)] + [(0, z) for z in Z]
        if not self.binary:
            rows.append((0, 0))
        self.rows = rows
        NR = len(rows)
        log(f"q={q} mode={mode} delta={delta} maxw={maxw}: {len(Z)} Paarklassen, {NR} Zeilen je Block")
        tt = np.arange(n)
        # ---- Momentbloecke ----
        Cblk = np.empty((NR, NR, n), dtype=np.uint64)
        for a, R in enumerate(rows):
            for b, R2 in enumerate(rows):
                parts = [np.full(n, o) for o in R] + [L.padd[o] for o in R2]
                Cblk[a, b] = B.codes(tuples_union(parts, (n,)))
        CRe = np.array([B.codes(tuples_union([np.array(o) for o in R], ()))[()] for R in rows], dtype=np.uint64)
        self.freps, self.fsizes = freps, fsizes = form_reps(L)
        p = L.F.p
        for fi, f in enumerate(freps):
            tr = L.F.tr[form_values(L, f)]
            chi = np.exp(2j * np.pi * tr / p)
            if p == 2:
                chi = chi.real
            is0 = not np.any(f[:q] != f[q])
            if p > 2 and not is0:
                # rationaler, zirkulanter Block: Zeilen (R, s), Eintrag sum_{u: f(u) = s'-s} y(R + (u + R'))
                # (Gram-Matrix der Polynome sum_{f(t)=s} x^(t+R); gleichwertig zu den Bloecken a f, a in F_p)
                fv = tr  # q prim: f(t) selbst
                dim = p * NR
                ka = np.arange(NR)
                RR, CC, VV = [], [], []
                AB = (ka[:, None] * NR + ka[None, :])
                for d in range(p):
                    Td = np.nonzero(fv == d)[0]
                    cc = Cblk[:, :, Td].reshape(NR * NR, -1)
                    key_r = np.repeat(np.arange(NR * NR), len(Td))
                    key_c = cc.ravel()
                    o = np.lexsort((key_c, key_r))
                    kr, kc = key_r[o], key_c[o]
                    new = np.ones(len(kr), dtype=bool)
                    new[1:] = (kr[1:] != kr[:-1]) | (kc[1:] != kc[:-1])
                    starts = np.nonzero(new)[0]
                    cnt = np.diff(np.append(starts, len(kr)))
                    ur, uc = kr[starts], kc[starts]
                    a_, b_ = ur // NR, ur % NR
                    for s_ in range(p):
                        RR.append((a_ * p + s_) * dim + b_ * p + (s_ + d) % p)
                        CC.append(uc)
                        VV.append(cnt.astype(float))
                B.add("psd", f"mom f={''.join(map(str, f))} |O|={fsizes[fi]} (rational)", dim,
                      np.concatenate(RR), np.concatenate(CC), np.concatenate(VV))
                continue
            keep = list(range(NR))
            if p == 2:
                keep = [a for a, R in enumerate(rows) if len(R) == 1 or R[1] == 0 or tr[R[1]] == 0]
            nk = len(keep)
            sh = 1 if is0 else 0
            dim = nk + sh
            ka = np.array(keep)
            ii = (np.arange(nk)[:, None, None] + sh) * dim + (np.arange(nk)[None, :, None] + sh)
            rr = np.broadcast_to(ii, (nk, nk, n))
            cc = Cblk[np.ix_(ka, ka)]
            vv = np.broadcast_to(chi / (n if is0 else 1), (nk, nk, n))
            if is0:
                r0 = [0] + [a + 1 for a in range(nk)] + [(a + 1) * dim for a in range(nk)]
                c0 = [0] + [CRe[k] for k in keep] * 2
                rr = np.concatenate([rr.ravel(), r0])
                cc = np.concatenate([cc.ravel(), np.array(c0, dtype=np.uint64)])
                vv = np.concatenate([vv.ravel(), np.ones(len(r0))])
            B.add("psd", f"mom f={''.join(map(str, f))} |O|={fsizes[fi]}", dim, rr, cc, vv)
        # ---- Lokalisierungen mit Zeilen leer + Punkte ----
        wts = (L.P != 0).sum(axis=1)
        lokpts = np.arange(n) if lokw is None else np.nonzero(wts <= lokw)[0]
        self.lokpts = lokpts
        dim = len(lokpts) + 1
        log(f"  Lokalisierung: {dim} Zeilen (lokw={lokw})")
        I, J = np.meshgrid(np.arange(dim), np.arange(dim), indexing="ij")
        # Tupel m_i m_j: Punkt lokpts[i-1] bzw. leer (-1)
        mi = np.where(I > 0, lokpts[np.maximum(I - 1, 0)], -1)
        mj = np.where(J > 0, lokpts[np.maximum(J - 1, 0)], -1)
        ent = (I * dim + J)

        dimL, entL = dim, ent
        if loksym:
            # Zeilen = Summen sum_{a in O} x_a ueber Bahnen O von Stab(l0) (Koordinatentausch, der {0, q}
            # festlaesst, Skalare/Galois, Translation um v0): Gram-Matrix dieser Polynome, also psd-Bedingung
            # auf dem invarianten Teilraum (gueltige Abschwaechung der vollen Lokalisierung).
            gens = []
            for (i, j) in [(0, q)] + [(i, i + 1) for i in range(1, q - 1)]:
                P2 = L.P.copy(); P2[:, [i, j]] = P2[:, [j, i]]
                gens.append(L.index(P2))
            for mp in L.F.lin_maps():
                gens.append(L.index(mp[L.P]))
            l0_ = L.line0()
            gens.append(L.padd[l0_[1]])
            lab = np.arange(n)
            while True:
                old_lab = lab.copy()
                for g in gens:
                    lab = np.minimum(lab, lab[g])
                    lab[g] = np.minimum(lab[g], lab)
                lab = lab[lab]
                if np.array_equal(lab, old_lab):
                    break
            assert lokw is None
            _, olab = np.unique(lab, return_inverse=True)
            nO = olab.max() + 1
            red = np.concatenate([[0], olab + 1])          # Zeile i -> reduzierte Zeile
            dimL = int(nO) + 1
            entL = red[I] * dimL + red[J]
            log(f"  Lokalisierung symmetrisiert: {dimL} Zeilen (Bahnen von Stab(l0))")

        def lok(name, terms):
            """terms: Liste (coef, Offsets) fuer g = sum coef x^Offsets."""
            rr, cc, vv = [], [], []
            for coef, offs in terms:
                parts = [np.full((dim, dim), o) for o in offs] + [mi, mj]
                T = tuples_union(parts, (dim, dim))
                c_ = B.codes(T).ravel()
                r_ = entL.ravel()
                if loksym:   # gleich verdichten (Speicher)
                    o = np.lexsort((c_, r_))
                    r_, c_ = r_[o], c_[o]
                    new = np.ones(len(r_), dtype=bool)
                    new[1:] = (r_[1:] != r_[:-1]) | (c_[1:] != c_[:-1])
                    st = np.nonzero(new)[0]
                    cnt = np.diff(np.append(st, len(r_)))
                    r_, c_ = r_[st], c_[st]
                    vv.append(cnt * float(coef))
                else:
                    vv.append(np.full(dim * dim, float(coef)))
                rr.append(r_)
                cc.append(c_)
            B.add("psd", name, dimL, np.concatenate(rr), np.concatenate(cc), np.concatenate(vv))

        l0 = self.l0 = L.line0()
        lok("lok g (Gerade >= 1)", [(1, (s,)) for s in l0] + [(-1, ())])
        if not self.binary:
            lok("lok h (Gerade <= q)", [(-1, (s,)) for s in l0] + [(q, ())])
        if mode == "box":
            lok("lok x0 >= 0", [(1, (0,))])
            lok("lok 1 - x0 >= 0", [(1, ()), (-1, (0,))])
        # ---- Norm (P+), Fourier: Zeilen leer (f=0), Punkt ----
        if not self.binary:
            # g = sum_p x_p^2 - c,  ||F||^2 = sum x^2 - 2N/q + n/q^2 >= S(delta)
            S = (1 - 1 / q) * L.A + (1 - 2 / q) * delta
            c = S + 2 * self.N / q - n / q ** 2
            self.norm_c = c
            pp = np.arange(n)
            # Codes: (p,p,0,t)[t,p], (0,t)[t]; (p,p,0)[p], (0)  ; (p,p)[p], ()
            C4 = B.codes(tuples_union([pp[None, :], pp[None, :], np.zeros((1, 1), int), tt[:, None]], (n, n)))
            C2 = B.codes(tuples_union([np.zeros(n, int), tt], (n,)))
            C3 = B.codes(tuples_union([pp, pp, np.zeros(n, int)], (n,)))
            C1 = B.codes(tuples_union([np.zeros((), int)], ()))[()]
            Cs = B.codes(tuples_union([pp, pp], (n,)))
            for fi, f in enumerate(freps):
                tr = L.F.tr[form_values(L, f)]
                chi = np.exp(2j * np.pi * tr / p)
                if p == 2:
                    chi = chi.real
                is0 = not np.any(f[:q] != f[q])
                if is0:
                    dimn = 2
                    rr = np.concatenate([np.full(n * n, 3), np.full(n, 3),
                                         np.full(n, 1), [1], np.full(n, 2), [2], np.full(n, 0), [0]])
                    U1 = np.array([C1], dtype=np.uint64); U0 = np.array([0], dtype=np.uint64)
                    cc = np.concatenate([C4.ravel(), C2, C3, U1, C3, U1, Cs, U0])
                    vv = np.concatenate([np.full(n * n, 1 / n), np.full(n, -c / n),
                                         np.ones(n), [-c], np.ones(n), [-c], np.ones(n), [-c]])
                else:
                    dimn = 1
                    rr = np.concatenate([np.zeros(n * n, int), np.zeros(n, int)])
                    cc = np.concatenate([C4.ravel(), C2])
                    vv = np.concatenate([np.repeat(chi, n), -c * chi])
                name = f"norm f={''.join(map(str, f))}"
                if norm_eq and is0:
                    # Gleichheit ||F||^2 = S(delta) (echte W): (leer, leer)-Eintrag = 0
                    sel = rr == 0
                    B.add("eq", "norm =", 1, np.zeros(sel.sum(), int), cc[sel], vv[sel])
                B.add("psd", name, dimn, rr, cc, vv)
        # ---- Gleichungen (sum x - N) x^S = 0, |S| <= 3 ----
        T3 = tuples_union([np.zeros((n, n), int), tt[:, None], tt[None, :]], (n, n))
        c3 = B.codes(T3).ravel()
        uc, first = np.unique(c3, return_index=True)
        Sreps = [np.array([-1, -1, -1, -1])] + [T3.reshape(-1, 4)[i] for i in first]
        # auch S = (0) und (0, z) sind in (0, a, b) enthalten (bin: Duplikate fallen zusammen; reell: nicht!)
        if not self.binary:
            T2 = tuples_union([np.zeros(n, int), tt], (n,))
            _, f2 = np.unique(B.codes(T2), return_index=True)
            Sreps += [T2[i] for i in f2] + [np.array([0, -1, -1, -1])]
        seen = set()
        neq = 0
        for S in Sreps:
            cS = B.codes(S[None, :])[0]
            if int(cS) in seen:
                continue
            seen.add(int(cS))
            m = int((S >= 0).sum())
            T = np.repeat(S[None, :], n, axis=0).astype(np.int32)
            T[:, m] = tt
            B.add("eq", f"eq {m}", 1, np.zeros(n + 1, int), np.concatenate([B.codes(T), np.array([cS], dtype=np.uint64)]),
                  np.concatenate([np.ones(n), [-float(self.N)]]))
            neq += 1
        # ---- LP: parallele Geradenpaare ----
        cpt = B.codes(np.array([[0, -1, -1, -1]]))[0]
        for cidx in range(n):
            T = np.array([[s, L.padd[cidx, s2], -1, -1] for s in l0 for s2 in l0])
            cP = B.codes(T)
            # E E' = SS' - S - S' + 1
            B.add("lp", "gg", 1, np.zeros(len(cP) + 2, int), np.concatenate([cP, np.array([cpt, 0], dtype=np.uint64)]),
                  np.concatenate([np.ones(len(cP)), [-2.0 * q, 1.0]]))
            if not self.binary:
                # (S-1)(q-S') = qS - SS' - q + S'
                B.add("lp", "gh", 1, np.zeros(len(cP) + 2, int), np.concatenate([cP, np.array([cpt, 0], dtype=np.uint64)]),
                      np.concatenate([-np.ones(len(cP)), [q * q + q, -float(q)]]))
                # (q-S)(q-S') = q^2 - qS - qS' + SS'
                B.add("lp", "hh", 1, np.zeros(len(cP) + 2, int), np.concatenate([cP, np.array([cpt, 0], dtype=np.uint64)]),
                      np.concatenate([np.ones(len(cP)), [-2.0 * q * q, float(q * q)]]))
        self.items = B.finish()
        self.U = B.U
        self.ucodes = B.ucodes
        self.sizes = (self.ucodes >> np.uint64(58)).astype(np.int64)
        B.reps.setdefault(0, np.array([-1, -1, -1, -1]))
        self.reps = np.array([B.reps[int(c)] for c in self.ucodes])
        log(f"  {self.U} Momentbahnen (Groessen {np.bincount(self.sizes).tolist()}), {neq - B.dropped_eq} Gleichungen ({B.dropped_eq} wirkungslose weggelassen), "
            f"PSD-Bloecke {[it[2] for it in self.items if it[0] == 'psd']}, Aufbau {time.time() - t0:.1f} s")
