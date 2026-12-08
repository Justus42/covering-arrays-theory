"""Dinkelbach iteration for rho_q with certificate bookkeeping (task A3)."""
from fractions import Fraction as Fr

from common import S2, rho_from_counts
from count_ref import counts
from model import solve_cpsat, solve_highs


def rho_of(q, S):
    c = counts(q, S)
    assert c["e"] == 0 and c["k"] >= 1
    return rho_from_counts(q, c["k"], c["Z"], c["T"]), c


def lb_from_bound(q, rho, bound_int):
    """Lower bound for rho_q implied by a proven integer bound on the minimum.

    objective(S) = b*nqk*(rho(S) - rho) with nqk >= nq; for bound < 0:
    rho(S) - rho >= bound/(b n q k) >= bound/(b n q).
    """
    n = q + 2
    b = rho.denominator
    if bound_int >= 0:
        return rho
    return rho + Fr(bound_int, b * n * q)


def dinkelbach(q, solver="cpsat", start=None, time_limit=None, log=print, form="A", kbound=False):
    rho, wit = (start if start else (Fr(1), sorted(S2(q))))
    steps = []
    while True:
        a, b = rho.numerator, rho.denominator
        if solver == "cpsat":
            r = solve_cpsat(q, a, b, form=form, kbound=kbound, time_limit=time_limit, hint=set(wit))
        else:
            r = solve_highs(q, a, b, form=form, kbound=kbound, time_limit=time_limit)
        steps.append(dict(rho=rho, status=r["status"], obj=r.get("obj"), bound=r.get("bound"),
                          time=r["time"]))
        log(f"  q={q} {solver} rho*={rho} status={r['status']} obj={r.get('obj')} "
            f"bound={r.get('bound')} t={r['time']:.1f}s")
        if r.get("obj") is not None and r["obj"] < 0:
            nr, c = rho_of(q, r["S"])
            assert nr < rho, (nr, rho)
            # model value must match the independent count
            f = 1 if form == "A" else 2
            assert r["obj"] == f * b * (q + 2) * q * c["k"] * (nr - rho), "model/count mismatch"
            rho, wit = nr, r["S"]
            continue
        optimal = r["status"].upper().startswith("OPTIMAL")
        return dict(rho=rho, witness=wit, certified=optimal and r.get("obj") is not None and r["obj"] >= 0,
                    last=r, steps=steps)
