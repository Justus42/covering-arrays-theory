#!/usr/bin/env python3
"""Python big-integer cross-check of F1 (third method): for q<=400 and k=3..8 compute the full window
and test D0 | k*q^q with exact integers (k*q**q % D0). Also: for every survivor report n0/N exactly
(n0>0 strict?) and H1 = k q^q / D0 integrality; and list the k=3 window before divisibility for q<=25."""
from fractions import Fraction
def window(q,k,relax=False):
    J=(q+1)*(q+2)//2
    cap=(q-1)//2 if (k==3 and not relax) else (q+1)//2
    return [m for m in range(2,cap+1) if k*(m-1)>q-1 and k*(m-1)*(J*m-q*q)>=(q-1)*J*m]
res={}
for k in range(3,9):
    res[k]=[]
    for q in range(2,401):
        J=(q+1)*(q+2)//2
        for m in window(q,k):
            D=J*m-k*(m-1)
            if (k*q**q)%D==0: res[k].append((q,m))
    print('k=%d survivors q<=400:'%k,res[k])
print('k=3 window before divisibility, q<=25: (q,m,D0,k*q^q mod D0)')
for q in range(2,26):
    J=(q+1)*(q+2)//2
    for m in window(q,3):
        D=J*m-3*(m-1); print('  ',q,m,D,(3*pow(q,q,D))%D)
print('survivors (full list from f1_scan) with exact n0/N = k(m-1)(1-q^2/(Jm))-(q-1):')
for k,q,m in [(4,30,13),(5,3,2),(5,114,35),(6,6,3),(6,2280,822),(7,140,42),(7,7196,2100),(8,3,2),(8,9,5),(8,15,5)]:
    J=(q+1)*(q+2)//2; D=J*m-k*(m-1)
    assert (k*pow(q,q,D))%D==0
    r=Fraction(k*(m-1)*(J*m-q*q),J*m)-(q-1)
    print('  k=%d q=%d m=%d D0=%d n0/N=%s (%s)'%(k,q,m,D,r,'=0' if r==0 else '>0'))
