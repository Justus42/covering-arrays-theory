from math import comb
from fractions import Fraction

def audit(q):
    assert q >= 24 and q % 4 == 0
    Q = q**(q-2)
    B = q*q*Q
    C = 8
    d = C*Q
    c = 2*Q//q
    labels = 4*q
    assert labels <= q*q and labels*c == d
    A = comb(q,2)
    # q abstract axes, q/2 groups of q/2 labels, q/2 of q/2-1 labels.
    group_sizes = [q//2]*(q//2)+[q//2-1]*(q//2)
    assert sum(group_sizes)==A
    m=q//2
    grids=(3*Q//4)//m**q
    H_l=grids*m**q
    assert grids>0
    L_l=Q+c-H_l
    assert L_l//2>=c and 2*(L_l//2)-1>=A
    # Lines in each abstract orientation group are assigned as evenly as possible.
    heavy_l = 0
    for b in group_sizes:
        s,r=divmod(H_l//m,b)
        assert s*(m-1)<=c and (r==0 or (s+1)*(m-1)<=c)
        fill=r*(c-(s+1)*(m-1))+(b-r)*(c-s*(m-1))
        assert fill+(s*b+r)*(m-1)==b*c
        heavy_l+=s*b+r
    mid=Fraction(q-4,C)
    assert 2<mid<m<=q
    I_h=labels*heavy_l*m
    E_h=labels*heavy_l*(m-1)
    n2=labels*(heavy_l*comb(m,2)+A*c-heavy_l*(m-1))
    M=labels*H_l//2 # explicit matching along any one abstract axis
    h_star=Fraction((q-1)*B-2*q*q*d,q*q-1)
    assert I_h>=Fraction(q-4,2*q)*B
    assert n2>=Fraction((q-4)*(q-1),2*q)*B
    assert 2*n2<=q*A*d
    assert M>=h_star/2
    assert M<=labels*(Q+c)//2
    assert M//labels >= Fraction(q*c,8*C)
    assert E_h>=Fraction(7,10)*A*d
    assert labels*H_l==I_h//q # all the heavy incidences are at degree q.
    return (q, float(Fraction(I_h,B)), float(Fraction(M,q*Q)),
            float(Fraction(E_h,A*d)))
print("(q, I_h/B, explicit matching/(qQ), heavy excess/(binom(q,2)*d))")
for q in (24,32,64):
    print(audit(q))
