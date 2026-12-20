"""Exact specialization for odd q. No solver required."""
from fractions import Fraction as F
from math import comb as C, isqrt


def witness(q):
    assert q >= 7 and q % 2
    n = q+2
    t = 3+isqrt(q)
    x = (3+F(12,t-3))/q**2
    z = x*(t-3)/((n-t)*q*q)
    served = 6*q*(q-3)
    unserved = q**3-6*q*q+10*q
    single = (q-1)*(q-2)**2
    y = x*single/((q-1)*served-3*unserved)
    excess = x*(1-F(1,q))+y+z*(q-1)
    occupied = (1+excess)/q**2
    # Binomial moments at an outside point, per ambient point.
    m1 = occupied*n*(q-1)
    m2 = C(n,2)*(x*F(2*(q-1)*(q+1),3*q**3)+y*F(2,q*q)+z*F(q-1,q))
    m3 = C(n,3)*(x*F(q-1,q**3)+z*F(q-1,q))
    m4 = C(n,4)*z*F(q-1,q)
    pt = m3/C(t,3)
    assert C(t,4)*pt == m4
    p2 = m2-C(t,2)*pt
    p1 = m1-2*p2-t*pt
    p0 = 1-occupied-p1-p2-pt
    m = n-1
    match = x*single*C(n,3)/(q**3*(m//2)*(m-2))
    clique = y*unserved*C(n,3)/(q**3*C(m,3))
    assert match*(m//2)+clique*C(m,2) == C(n,3)*y*served/q**3
    assert min(x,y,z,1-x-y-z,p0,p1-match-clique,p2,pt,match,clique) >= 0
    assert C(q,2)*y >= F(1,4)
    assert F(q*q-1,3)+2*q*q*excess >= q-1
    print(q, q*q*excess, f'{float(q*q*excess):.6f}', f'{float(q**1.5*p0):.6f}')


if __name__ == '__main__':
    print("q d/Q decimal q^1.5*p0")
    for q in (11, 17, 31, 101, 1001, 10001):
        witness(q)
