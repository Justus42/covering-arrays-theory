"""Ziel 3: SAT-Proben bei q = 11 (und Kontrollen).

  fenster q ref s t [u ...]  reines 1-Phantom in [q]^5, das ausserhalb der Platte {x_0 in {s, t, u, ...}} mit dem Bezugs-OA
                      uebereinstimmt; Phantomzentrum p (Variable) in der Scheibe x_0 = s. Bezugs-OAs:
                        lin   : linearer Code (geo.lin)
                        cat_x : C(3, theta), theta = 6z + 7z^6 (q = 11) bzw. theta_[2,5] (q = 13); Achse 0 = x
                        cat_z : derselbe Code mit z als Achse 0 (Platte quer zur Sonderachse = parallele Fasern)
  frei q n m typ      freie Suche (lemma_z_st1q_klein/phantom_sat.py, unveraendert importiert)
Zeitgrenze von aussen (timeout); Ausgabe UNSAT / SAT (Zeuge ohne Loeser geprueft) / Abbruch durch timeout.
"""
import sys, os, time
import importlib.util as _ilu
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
import codes as K

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = _ilu.spec_from_file_location('ps_st1q', os.path.join(_HERE, '..', 'lemma_z_st1q_klein', 'phantom_sat.py'))
sys.path.insert(0, os.path.join(_HERE, '..', 'lemma_z_st1q_klein'))
PS = _ilu.module_from_spec(_spec); _spec.loader.exec_module(PS)
geo = K.geo


def ref_code(q, ref):
    if ref == 'lin':
        return geo.lin(q, 5)
    A, B = {11: (2, 10), 13: (2, 5)}[q]
    a = {11: 3, 13: None}[q]
    th = K.theta_AB(A, B, q)
    if a is None:
        a = [b for b in K.mates(th, q) if b not in (0, 1)][0]
    C = K.C_a_theta(a, th, q)
    if ref == 'cat_x':
        return C
    if ref == 'cat_z':
        return [(x[2], x[0], x[1], x[3], x[4]) for x in C]
    raise ValueError(ref)


def fenster(q, ref, s0, t0, solver='cadical195', extra=()):
    n = 5
    C0 = ref_code(q, ref)
    assert K.is_exact_oa(C0, q, n)
    slab = {s0, t0} | set(extra)
    outside = [x for x in C0 if x[0] not in slab]
    pool = IDPool()
    sv, pv = {}, {}
    for w in range(q ** n):
        x = geo.dec(w, q, n)
        if x[0] in slab:
            sv[x] = pool.id(('s', x))
        if x[0] == s0:
            pv[x] = pool.id(('p', x))
    cls = list(CardEnc.equals(lits=list(pv.values()), bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
    for x in pv:
        cls.append([-pv[x], -sv[x]])
    out_cnt = geo.face_counts(outside, n)
    for f in geo.all_faces(q, n):
        mem = geo.face_members(f, q)
        inside = [x for x in mem if x[0] in slab]
        if not inside:
            continue
        k = 1 - out_cnt.get(f, 0)
        ps = [pv[x] for x in mem if x in pv]
        lits = [sv[x] for x in inside]
        if not ps:
            cls += PS.eq(lits, k, pool)
        else:
            pi = pool.id(('pi', f))
            cls.append([-pi] + ps)
            for v in ps:
                cls.append([-v, pi])
            cls += PS.eq(lits, k + 1, pool, sel=pi)
            cls += PS.eq(lits, k, pool, sel=-pi)
    r, dt, model = PS.solve(cls, 10 ** 9, solver)
    tag = f"fenster q={q} n=5 ref={ref} Platte x0 in {{{','.join(map(str, sorted(slab)))}}}, Phantom in x0={s0}"
    if r is True:
        ms = set(v for v in model if v > 0)
        S = set(outside) | {x for x in sv if sv[x] in ms}
        p = [x for x in pv if pv[x] in ms][0]
        sw = lambda v, a: 0 if v == a else (a if v == 0 else v)
        S0 = [tuple(sw(x[i], p[i]) for i in range(n)) for x in S]
        assert geo.is_pure_phantom(S0, q, n, 1)
        fn = f"witness/fenster_q{q}_{ref}_{'_'.join(map(str, sorted(slab)))}.txt"
        os.makedirs('witness', exist_ok=True)
        open(fn, 'w').write('\n'.join(' '.join(map(str, x)) for x in sorted(S)) + '\n')
        print(f"{tag}: FERNE SCHICHT (reines Phantom bei p={p}) -> {fn} [{dt:.0f}s]")
    else:
        print(f"{tag}: {'UNSAT' if r is False else 'offen'} [{dt:.0f}s]")


if __name__ == "__main__":
    m = sys.argv[1]
    R = sys.argv[2:]
    if m == 'fenster':
        fenster(int(R[0]), R[1], int(R[2]), int(R[3]), extra=tuple(int(v) for v in R[4:]))
    elif m == 'frei':
        PS.frei(int(R[0]), int(R[1]), int(R[2]), int(R[3]), 10 ** 9, 'cadical195')
