from itertools import product
# K=F27, modulus x^3+2x+2
p=3;n=3;k=1;mod=(2,2,0);X=list(product(range(p),repeat=n));z=(0,)*n
add=lambda a,b:tuple((x+y)%p for x,y in zip(a,b))
neg=lambda a:tuple(-x%p for x in a)
def mul(a,b):
    c=[0]*(2*n-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for i in range(2*n-2,n-1,-1):
        for j,y in enumerate(mod):c[i-n+j]-=c[i]*y
    return tuple(x%p for x in c[:n])
def power(a,m):
    r=(1,0,0)
    while m:
        if m&1:r=mul(r,a)
        a=mul(a,a);m//=2
    return r
tr=lambda a:add(add(a,power(a,3)),power(a,9))[0]
L=lambda c:add(power(c,3),power(c,9))
inv=lambda v:neg(add(add(power(v,3),neg(v)),power(v,9))) # (1/2)(F-F^3+F^5)
assert all(L(inv(v))==v for v in X)
Q=lambda x:power(x,4)
for s in X:
    coeff=(power(s,3),s,z)
    M=lambda x:add(mul(coeff[0],x),mul(coeff[1],power(x,3)))
    singleton=neg(Q(s))
    for lam in X[1:]:
        v=z
        for i,a in enumerate(coeff):
            e=(1-3**(-i%3)-3**((1-i)%3))%26
            v=add(v,mul(power(a,3**(-i%3)),power(lam,e)))
        # direct scalar identity of the adjoint, independent of inverse formula
        for x in X:
            assert tr(mul(v,x))==tr(mul(power(lam,22),M(mul(lam,x))))
        assert (tr(mul(v,inv(v)))+2*tr(mul(power(lam,22),singleton)))%3==0
print('F27 inverse and raw phase: all 27 shifts, 26 scalings, 27 scalar evaluations, OK')
