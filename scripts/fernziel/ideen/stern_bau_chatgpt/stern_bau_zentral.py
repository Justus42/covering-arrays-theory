# Integer consequences of the central-only star proof, independent of a field implementation.
from math import comb
for q in (4,5,7,8,9,11):
    J=comb(q+2,2);T=(q-1)//2
    pure=[];central=[]
    for t in range(T+1):
        for s in range(t+1):
            k=t-s
            if J*t*t+(J-q-1)*s>=q*q*(q-1)+(q*q-2)*t:
                central.append((k,s,2*k+s))
                if s==0:pure.append((k,2*k))
    lhs=J*T*T+(J-q-1)*T;rhs=q*q*(q-1)+(q*q-2)*T
    print('q',q,'T',T,'endpoint upper lhs',lhs,'rhs',rhs,'pure candidates',pure,'central candidates (k,s,delta)',central)
    if q in (4,5,7,8):assert not central
    if q==9:assert not pure and central==[(2,2,6),(1,3,5),(0,4,4)]
print('ALL CENTRAL ARITHMETIC CHECKS PASSED')
