"""Reine 1-Phantome zu den F_s-rationalen Richtungen D = PG(h-1, s) in F_q^h, q = s^h (Abschnitt 6).

Modell der linearisierten Polynome: c = (c_0, .., c_{h-1}) in F_q^h steht fuer L(x) = sum c_i x^(s^i), also fuer eine
h x h-Matrix ueber F_s.  Rang 1  <=>  c = u (v, v^s, .., v^(s^(h-1))).  Zeilenfamilie R_v = F_q (v, v^s, ..) (das sind
die Geraden durch 0 mit F_s-rationaler Richtung), Spaltenfamilie C_u = {u (v, v^s, ..) : v in F_q}.
Gesucht: W ohne 0, |W| = q^(h-1) + 1, jede Nebenklasse jedes R_v genau 1 Punkt, R_v selbst genau 2.

Aufruf:
  python3 mrd.py sym  <s> <h> <neg 0|1> [tl]   Symmetrieansatz c_i -> b^(s^i - m) c_i (b in F_q^*), alle zulaessigen m
  python3 mrd.py frob <s> <h> <neg 0|1> [tl]  Symmetrieansatz c -> (c_0^s, .., c_{h-1}^s) (Ordnung h), alle Richtungen
  python3 mrd.py voll <s> <h> [tl]            volles Modell ohne Symmetrie (Spaltenbedingungen redundant dabei)
"""
import itertools
import math
import sys
import time

from ortools.sat.python import cp_model

from ff import GF


def erzeuger(F):
    for g in range(1, F.q):
        o, x = 1, g
        while x != 1:
            x = F.mul[x][g]
            o += 1
        if o == F.q - 1:
            return g
    raise ValueError


def richtungen(F, s, h):
    """Normierte Richtungen (1, v^(s-1), ..)."""
    res = []
    seen = set()
    for v in range(1, F.q):
        d = tuple(F.pw(v, s ** i) for i in range(h))
        dn = tuple(F.mul[y][F.inv[d[0]]] for y in d)
        if dn not in seen:
            seen.add(dn)
            res.append(dn)
    return res


def pruefe(F, s, h, W):
    """Vollpruefung ohne Symmetrie: alle Richtungen, alle Geraden."""
    q = F.q
    if len(set(W)) != len(W) or len(W) != q ** (h - 1) + 1 or tuple([0] * h) in set(W):
        return False
    for dn in richtungen(F, s, h):
        cnt = {}
        for c in W:
            key = tuple(F.sub[c[i]][F.mul[c[0]][dn[i]]] for i in range(1, h))
            cnt[key] = cnt.get(key, 0) + 1
        if len(cnt) != q ** (h - 1) or any(n != (2 if not any(k) else 1) for k, n in cnt.items()):
            return False
    return True


def sym(s, h, use_neg, tl):
    q = s ** h
    F = GF(q)
    g = erzeuger(F)
    nD = (q - 1) // (s - 1)
    bs, x = [], 1
    for _ in range(nD):
        bs.append(x)
        x = F.mul[x][g]
    gefunden = False
    for mm in range(1, q - 1):
        if (mm - 1) % (s - 1) or math.gcd(mm, nD) != 1:
            continue
        exps = [(s ** i - mm) % (q - 1) for i in range(h)]
        pot = [[F.pw(b, e) for e in exps] for b in bs]
        orb_id, orbs = {}, []
        for c in itertools.product(range(q), repeat=h):
            if c in orb_id or not any(c):
                continue
            O = set()
            for pb in pot:
                y = tuple(F.mul[pb[i]][c[i]] for i in range(h))
                O.add(y)
                if use_neg:
                    O.add(tuple(F.neg[t] for t in y))
            for y in O:
                orb_id[y] = len(orbs)
            orbs.append(sorted(O))
        m = cp_model.CpModel()
        z = [m.NewBoolVar("") for _ in orbs]
        lines = {}
        for c, k in orb_id.items():                      # Richtung (1, .., 1) genuegt (Transitivitaet der Gruppe)
            key = tuple(F.sub[c[i]][c[h - 1]] for i in range(h - 1))
            d = lines.setdefault(key, {})
            d[k] = d.get(k, 0) + 1
        for key, d in lines.items():
            m.Add(sum(mult * z[k] for k, mult in d.items()) == (2 if not any(key) else 1))
        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = tl
        sv.parameters.num_workers = 4
        st = sv.Solve(m)
        name = sv.StatusName(st)
        ok = ""
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            W = [c for k, O in enumerate(orbs) if sv.Value(z[k]) for c in O]
            assert pruefe(F, s, h, W)
            ok = " -> Phantom gefunden, Vollpruefung ok, |W| = %d" % len(W)
            gefunden = True
        print("s=%d h=%d q=%d m=%d neg=%d Bahnen=%d: %s%s" % (s, h, q, mm, use_neg, len(orbs), name, ok), flush=True)
    return gefunden


def frob(s, h, use_neg, tl):
    """W invariant unter sigma: c_i -> c_i^s; sigma bildet die Richtung zu v auf die zu v^s ab."""
    q = s ** h
    F = GF(q)
    fs = [F.pw(x, s) for x in range(q)]
    orb_id, orbs = {}, []
    for c in itertools.product(range(q), repeat=h):
        if c in orb_id or not any(c):
            continue
        O, y = set(), c
        for _ in range(h):
            O.add(y)
            if use_neg:
                O.add(tuple(F.neg[t] for t in y))
            y = tuple(fs[t] for t in y)
        for y in O:
            orb_id[y] = len(orbs)
        orbs.append(sorted(O))
    m = cp_model.CpModel()
    z = [m.NewBoolVar("") for _ in orbs]
    for dn in richtungen(F, s, h):
        lines = {}
        for c, k in orb_id.items():
            key = tuple(F.sub[c[i]][F.mul[c[0]][dn[i]]] for i in range(1, h))
            d = lines.setdefault(key, {})
            d[k] = d.get(k, 0) + 1
        for key, d in lines.items():
            m.Add(sum(mult * z[k] for k, mult in d.items()) == (2 if not any(key) else 1))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = 4
    st = sv.Solve(m)
    ok = ""
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = [c for k, O in enumerate(orbs) if sv.Value(z[k]) for c in O]
        assert pruefe(F, s, h, W)
        ok = " -> Phantom gefunden, Vollpruefung ok, |W| = %d" % len(W)
    print("frob s=%d h=%d q=%d neg=%d Bahnen=%d: %s%s" % (s, h, q, use_neg, len(orbs), sv.StatusName(st), ok), flush=True)


def voll(s, h, tl):
    q = s ** h
    F = GF(q)
    pts = list(itertools.product(range(q), repeat=h))
    idx = {c: i for i, c in enumerate(pts)}
    null = tuple([0] * h)
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in pts]
    m.Add(x[idx[null]] == 0)
    for dn in richtungen(F, s, h):
        lines = {}
        for c in pts:
            key = tuple(F.sub[c[i]][F.mul[c[0]][dn[i]]] for i in range(1, h))
            lines.setdefault(key, []).append(x[idx[c]])
        for key, vs in lines.items():
            m.Add(sum(vs) == (2 if not any(key) else 1))
    seenu = set()
    for u in range(1, q):                                 # Spaltenfamilie (folgt aus der Zeilenfamilie, Lemma 5)
        S = frozenset(tuple(F.mul[u][F.pw(v, s ** i)] for i in range(h)) for v in range(q))
        if S in seenu:
            continue
        seenu.add(S)
        done = set()
        for c in pts:
            if c in done:
                continue
            coset = [tuple(F.add[a][b] for a, b in zip(c, t)) for t in S]
            done.update(coset)
            m.Add(sum(x[idx[y]] for y in coset) == (2 if null in coset else 1))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = 4
    t0 = time.time()
    st = sv.Solve(m)
    ok = ""
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = [c for i, c in enumerate(pts) if sv.Value(x[i])]
        assert pruefe(F, s, h, W)
        ok = " -> Phantom gefunden, Vollpruefung ok, |W| = %d" % len(W)
    print("voll s=%d h=%d q=%d Variablen %d: %s%s" % (s, h, q, len(pts), sv.StatusName(st), ok), flush=True)


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sym":
        sym(int(a[2]), int(a[3]), int(a[4]), float(a[5]) if len(a) > 5 else 120.0)
    elif a[1] == "frob":
        frob(int(a[2]), int(a[3]), int(a[4]), float(a[5]) if len(a) > 5 else 120.0)
    else:
        voll(int(a[2]), int(a[3]), float(a[4]) if len(a) > 4 else 600.0)
