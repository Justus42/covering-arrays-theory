"""SDP-RESTMENGE: numerische Blockdiagonalisierung der G-invarianten Matrizen (Kommutantenalgebra).

Verfahren (Murota/Kanno/Kojima-Typ): Eigenräume eines zufälligen G-invarianten symmetrischen
Elements S sind irreduzible G-Moduln; ein zufälliges unsymmetrisches B verbindet die Eigenräume
desselben Isotypentyps. Reeller Typ: Hom_G(W_1, W_j) eindimensional, P_j B P_1 = s_j * Isometrie
-> Basis F_j; jede invariante Matrix E wird zu I_d (x) B(E), B(E)_jl = <E, F_j F_l^T>/d.
Komplexer Typ (z. B. Charaktere der Skalaren der Ordnung > 2): J = komplexe Struktur aus
P_1 B P_1; hermitescher m x m-Block, reell als 2m x 2m eingebettet.
F_j F_l^T (bzw. mit J) ist G-invariant, also konstant auf Orbitalen: B(E) wird über
Orbital-Repräsentanten berechnet. Jede Zerlegung wird gegen ein unabhängiges zufälliges
invariantes E geprüft (Eigenwerte vollständig mit Vielfachheiten).
"""
import numpy as np


def invariant_random(PX, rng, sym=True, olab=None):
    N = PX.shape[1]
    if olab is not None:  # zufälliger Wert je Orbital (exakt G-invariant)
        vals = rng.standard_normal(int(olab.max()) + 1)
        R = vals[olab]
        return R + R.T if sym else R
    R = rng.standard_normal((N, N))
    if sym:
        R = R + R.T
    S = np.zeros((N, N))
    for g in range(PX.shape[0]):
        p = PX[g]
        S += R[np.ix_(p, p)]
    return S / PX.shape[0]


def generators(P):
    """Kleines Erzeugendensystem der Permutationsgruppe (Zeilen von P), per Abschluss geprüft."""
    G = {tuple(p) for p in P}
    ident = tuple(range(P.shape[1]))
    gens, closure = [], {ident}
    for p in P:
        if tuple(p) in closure:
            continue
        gens.append(p)
        frontier = list(closure)
        closure = set(closure)
        while frontier:
            new = []
            for h in frontier:
                ha = np.array(h)
                for g in gens:
                    c = tuple(g[ha])
                    if c not in closure:
                        closure.add(c); new.append(c)
            frontier = new
        if len(closure) == len(G):
            break
    assert closure == G
    return np.array(gens)


def orbitals_gen(PX, gens_idx):
    """Orbitale über Zusammenhangskomponenten der Erzeugenden-Kanten (für große Gruppen)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    N = PX.shape[1]
    base = np.arange(N * N)
    xs, ys = base // N, base % N
    rows, cols = [], []
    for g in gens_idx:
        rows.append(base); cols.append(PX[g][xs] * N + PX[g][ys])
    r = np.concatenate(rows); c = np.concatenate(cols)
    nc, lab = connected_components(coo_matrix((np.ones(len(r), dtype=np.int8), (r, c)), shape=(N * N, N * N)),
                                   directed=True, connection="weak")
    first = np.full(nc, -1)
    first[lab[::-1]] = base[::-1]
    cnt = np.bincount(lab, minlength=nc)
    return xs[first], ys[first], cnt, lab.reshape(N, N)


def orbitals(PX, chunk=64):
    """Kanonische Orbital-Labels für alle Paare: min_g (g x)*N + (g y)."""
    G, N = PX.shape
    lab = np.empty((N, N), dtype=np.int64)
    for i0 in range(0, N, chunk):
        i1 = min(N, i0 + chunk)
        best = None
        for g in range(G):
            v = PX[g, i0:i1][:, None] * N + PX[g][None, :]
            best = v if best is None else np.minimum(best, v)
        lab[i0:i1] = best
    keys, inv, cnt = np.unique(lab.ravel(), return_inverse=True, return_counts=True)
    return keys // N, keys % N, cnt, inv.reshape(N, N)


def decompose(PX, seed=1, tol=1e-7, olab=None):
    rng = np.random.default_rng(seed)
    N = PX.shape[1]
    S = invariant_random(PX, rng, olab=olab)
    B = invariant_random(PX, rng, sym=False, olab=olab)
    w, U = np.linalg.eigh(S)
    scale = max(1.0, np.abs(w).max())
    cuts = np.nonzero(np.diff(w) > 1e-9 * scale)[0] + 1
    clusters = np.split(np.arange(N), cuts)
    nc = len(clusters)
    M = U.T @ B @ U
    parent = list(range(nc))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    Mn = np.abs(M)
    starts = np.array([c[0] for c in clusters])
    nrm = np.maximum.reduceat(np.maximum.reduceat(Mn, starts, axis=0), starts, axis=1)
    thr = 1e-6 * Mn.max()
    for a, b in zip(*np.nonzero(nrm > thr)):
        if a != b:
            parent[find(a)] = find(b)
    comps = {}
    for a in range(nc):
        comps.setdefault(find(a), []).append(a)
    E = invariant_random(PX, rng, olab=olab)  # Prüfmatrix
    blocks = []
    for cl in comps.values():
        dims = {len(clusters[a]) for a in cl}
        assert len(dims) == 1, "ungleiche Eigenraumdimensionen in einer Komponente"
        d = dims.pop()
        Us = [U[:, clusters[a]] for a in cl]
        U1 = Us[0]
        Fs = [U1]
        for Uj in Us[1:]:
            Cj = Uj.T @ B @ U1
            s2 = np.trace(Cj.T @ Cj) / d
            assert np.abs(Cj.T @ Cj - s2 * np.eye(d)).max() < 1e-6 * s2, "keine skalierte Isometrie"
            Fs.append(Uj @ Cj / np.sqrt(s2))
        m = len(Fs)
        # Test reeller Typ
        Fc = np.concatenate(Fs, axis=1)  # N x (m d), Spaltenblock j
        Big = (Fc.T @ (E @ Fc)).reshape(m, d, m, d).transpose(0, 2, 1, 3)  # j, l, k, k'
        Bt = np.einsum("jlkk->jl", Big) / d
        dev = float(np.abs(Big - Bt[:, :, None, None] * np.eye(d)[None, None]).max())
        if dev < tol * max(1.0, np.abs(E).max()):
            blocks.append(dict(kind="real", m=m, d=d, F=Fs))
            continue
        # komplexer Typ: J auf W_1 aus P_1 B P_1 = a I + b J
        assert d % 2 == 0
        C11 = U1.T @ B @ U1
        a = np.trace(C11) / d
        Jm = C11 - a * np.eye(d)
        b2 = np.trace(Jm.T @ Jm) / d
        Jm = Jm / np.sqrt(b2)
        assert np.abs(Jm @ Jm + np.eye(d)).max() < 1e-6, "kein komplexer Typ (quaternionisch?)"
        # Realifizierter 2m-Block, Basisfamilien F_j und F_j J (volle reelle Basis, Norm 1/d,
        # Vielfachheit d/2): Einträge tr(F_a^T E F_b)/d, F_a (F_b)^T G-invariant.
        blocks.append(dict(kind="complex", m=m, d=d, FR=Fs, FI=[F @ Jm for F in Fs]))
    return blocks


def phi_rows(blk):
    """Matrizen Phi_a[x] (N x m x d') je Basisfamilie; liefert Liste (rowfamilies) und Normierung."""
    if blk["kind"] == "real":
        Phi = np.stack(blk["F"], axis=1)  # N x m x d
        return [Phi], 1.0 / blk["d"]
    PR = np.stack(blk["FR"], axis=1)  # N x m x d
    PI = np.stack(blk["FI"], axis=1)
    Phi = np.concatenate([PR, PI], axis=1)  # N x 2m x d : Basis (f_1..f_m, Jf_1..Jf_m)
    return [Phi], 1.0 / blk["d"]


def reduce_matrix_family(blk, ox, oy, ocnt, olab_const, olab_list, nv):
    """B(E) für E = const + sum_v x_v E_v, E auf Orbitalen gegeben.

    ox, oy, ocnt: Orbital-Repräsentanten und -größen; olab_const: Konstante je Orbital;
    olab_list: Liste (label je Orbital (-1 = keiner), Koeffizient je Orbital).
    Rückgabe: C (s x s), Coef (nv x s x s).
    """
    (Phi,), norm = phi_rows(blk)
    s = Phi.shape[1]
    X = Phi[ox] * (ocnt * norm)[:, None, None]  # n_orb x s x d'
    Y = Phi[oy]

    def accumulate(w, sel):
        if len(sel) == 0:
            return np.zeros((s, s))
        Xs = (X[sel] * w[:, None, None]).transpose(1, 0, 2).reshape(s, -1)
        Ys = Y[sel].transpose(1, 0, 2).reshape(s, -1)
        return Xs @ Ys.T
    nz = np.nonzero(olab_const)[0]
    C = accumulate(olab_const[nz], nz)
    C = (C + C.T) / 2
    # nur oberes Dreieck (spaltenweise) je Variable: Wt[k, v]
    jj = np.concatenate([[j] * (j + 1) for j in range(s)]).astype(np.int64)
    ii = np.concatenate([np.arange(j + 1) for j in range(s)]).astype(np.int64)
    Wt = np.zeros((len(ii), nv))
    for lab, cf in olab_list:
        order = np.argsort(lab, kind="stable")
        ls = lab[order]
        starts = np.searchsorted(ls, np.arange(nv + 1))
        first = np.searchsorted(ls, 0)
        for v in np.unique(ls[first:]):
            sel = order[starts[v]:starts[v + 1]]
            Mv = accumulate(cf[sel], sel)
            Wt[:, v] += (Mv[ii, jj] + Mv[jj, ii]) / 2
    return C, Wt


def check_reduction(PX, blocks, seed=7, olab=None):
    """Vergleich der Eigenwerte (mit Vielfachheit) einer unabhängigen invarianten Matrix."""
    rng = np.random.default_rng(seed)
    E = invariant_random(PX, rng, olab=olab)
    ev_full = np.sort(np.linalg.eigvalsh(E))
    evs = []
    for blk in blocks:
        (Phi,), norm = phi_rows(blk)
        N, s_, d_ = Phi.shape
        Pf = Phi.reshape(N, s_ * d_)
        Bm = np.einsum("jklk->jl", (Pf.T @ (E @ Pf)).reshape(s_, d_, s_, d_)) * norm
        mult = blk["d"] if blk["kind"] == "real" else blk["d"] // 2
        evs.extend(list(np.linalg.eigvalsh((Bm + Bm.T) / 2)) * mult)
    evs = np.sort(np.array(evs))
    assert len(evs) == len(ev_full), (len(evs), len(ev_full))
    return float(np.abs(evs - ev_full).max() / max(1.0, np.abs(ev_full).max()))
